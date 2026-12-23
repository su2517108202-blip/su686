// Prepare an offline dual-reader candidate. Never changes the live checkout or pushes.
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
import {isDeepStrictEqual as equal} from 'node:util';
import assert from 'node:assert/strict';

const bases=['source.md','assets.md','design.md','video.md'];
const letters=['A','B','C','D'];
const names=[...letters.map(x=>x+'.json'),...bases];
const maxFile=2*1024*1024, maxEager=8*1024*1024;
const sha=/^[0-9a-f]{64}$/u,commit=/^[0-9a-f]{40}$/u;
const shard=/^(?:index|[ABCDF])-\d{4}\.json$/u;
const describe=text=>({bytes:Buffer.byteLength(text),sha256:createHash('sha256').update(text).digest('hex')});
const read=async (dir,name)=>new TextDecoder('utf-8',{fatal:true,ignoreBOM:true}).decode(await readFile(join(dir,name)));
const json=value=>JSON.stringify(value)+'\n';
const check=(ok,msg)=>{if(!ok)throw new Error(msg)};
const sameDescription=(a,b)=>a?.bytes===b?.bytes&&a?.sha256===b?.sha256&&Object.keys(a).length===2;
const legacyCore=m=>Object.fromEntries(['schemaVersion','batch','sourceCommit','files'].map(k=>[k,m[k]]));
function checkMeta(m,version){
 check(m.schemaVersion===version&&Number.isSafeInteger(m.batch)&&m.batch>0&&commit.test(m.sourceCommit)&&m.files&&typeof m.files==='object','invalid manifest');
 for(const [name,v] of Object.entries(m.files))check(Number.isSafeInteger(v.bytes)&&v.bytes>0&&sha.test(v.sha256)&&Object.keys(v).length===2,'invalid descriptor '+name);
}
async function readLegacy(dir,{local=false}={}){
 const manifest=JSON.parse(await read(dir,'manifest.json'));
 checkMeta(manifest,1);
 check(Object.keys(manifest).every(k=>['schemaVersion','batch','sourceCommit','files','shards'].includes(k))&&Object.keys(manifest.files).length===8&&names.every(n=>manifest.files[n]),'invalid v1 names');
 if(local)check(!Object.hasOwn(manifest,'shards'),'raw local source cannot contain a public pointer');
 else check(Object.values(manifest.files).every(v=>v.bytes<=maxFile)&&Object.values(manifest.files).reduce((s,v)=>s+v.bytes,0)<=maxEager,'legacy bound exceeded');
 const files={};
 for(const n of names){
  files[n]=await read(dir,n);
  check(sameDescription(manifest.files[n],describe(files[n])),'legacy source hash/size: '+n);
 }
 files['principles.json']=await read(dir,'principles.json');
 return {manifest,files};
}
function validateV2(m,files){
 checkMeta(m,2);
 check(Object.keys(m).length===4&&Object.keys(m.files).every(n=>bases.includes(n)||shard.test(n))&&bases.every(n=>m.files[n]),'unexpected v2 fields or file');
 const groups={};
 const listed=Object.keys(m.files);
 for(const n of listed){
  check(typeof files[n]==='string'&&sameDescription(m.files[n],describe(files[n]))&&m.files[n].bytes<=maxFile,'v2 file/hash/size: '+n);
  if(shard.test(n))(groups[n.split('-')[0]]??=[]).push(n);
 }
 for(const prefix of ['index',...letters,'F']){
  const group=groups[prefix]??[];
  check((group.length>0||prefix==='F')&&group.sort().every((n,i)=>n===prefix+'-'+String(i+1).padStart(4,'0')+'.json'),'v2 missing/invalid part sequence: '+prefix);
 }
 check([...bases,...groups.index].reduce((s,n)=>s+m.files[n].bytes,0)<=maxEager,'v2 eager budget exceeded');
 const sourceRows={};
 for(const prefix of ['index',...letters,'F']){
  sourceRows[prefix]=[];
  for(const n of groups[prefix]??[]){
   const body=JSON.parse(files[n]);
   check(Object.keys(body).length===2&&body.sourceCommit===m.sourceCommit&&Array.isArray(body.rows)&&body.rows.length>0,'v2 invalid part: '+n);
   sourceRows[prefix].push(...body.rows.map(row=>({file:n,row})));
  }
 }
 const bodyRows=[...letters,'F'].flatMap(k=>sourceRows[k]);
 check(sourceRows.index.length===bodyRows.length,'index/body counts differ');
 const ids=new Set;
 for(const [i,{row}] of sourceRows.index.entries()){
  const b=bodyRows[i];
  check(row.id===b.row.id&&row.bodyFile===b.file&&!ids.has(row.id),'index/body identity/order: '+row.id);
  ids.add(row.id);
 }
 check(sourceRows.F.every(({row},i)=>row.id==='fx-'+String(i+1).padStart(3,'0')),'FX sequence');
 return Object.fromEntries([...letters,'F'].map(k=>[k,sourceRows[k].map(x=>x.row)]));
}
async function readDual(dir){
 const legacy=await readLegacy(dir);
 const pointer=legacy.manifest.shards;
 check(pointer&&Object.keys(pointer).length===1&&pointer['manifest-v2.json'],'missing or invalid v2 pointer');
 const m2text=await read(dir,'manifest-v2.json');
 check(sameDescription(pointer['manifest-v2.json'],describe(m2text))&&Buffer.byteLength(m2text)<=128*1024,'v2 manifest pointer mismatch');
 const m2=JSON.parse(m2text);
 checkMeta(m2,2);
 check(m2.batch>=legacy.manifest.batch,'v2 older than legacy baseline');
 const files={};
 for(const n of Object.keys(m2.files)){
  check(bases.includes(n)||shard.test(n),'unsafe manifest path');
  files[n]=await read(dir,n);
 }
 const rows=validateV2(m2,files);
 for(const n of bases)check(files[n]===legacy.files[n],'shared base changed: '+n);
 return {legacy,m2,m2text,files,rows};
}
function readSourceRows(raw){
 const rows={};
 for(const l of letters){
  const d=JSON.parse(raw.files[l+'.json']);
  check(d.sourceCommit===raw.manifest.sourceCommit&&Array.isArray(d.records),'raw wrong source');
  rows[l]=d.records;
  if(l==='D')rows.F=d.sceneEffectCards??[];
 }
 return rows;
}
async function writeNew(dir,files){
 await mkdir(dir);
 for(const [n,body] of Object.entries(files))await writeFile(join(dir,n),body,{flag:'wx'});
}
export async function prepareDual({source,legacyDir,output,packer}){
 const raw=await readLegacy(source,{local:true}),old=await readLegacy(legacyDir);
 if(old.manifest.shards){
  const prior=await readDual(legacyDir);
  check(raw.manifest.batch===prior.m2.batch||raw.manifest.batch===prior.m2.batch+1,'refuse v2 batch rollback or skipped release');
  if(raw.manifest.batch===prior.m2.batch)check(raw.manifest.sourceCommit===prior.m2.sourceCommit&&equal(readSourceRows(raw),prior.rows),'same v2 batch cannot change content');
 }
 check(raw.manifest.batch>=old.manifest.batch,'v2 batch before legacy');
 if(!old.manifest.shards) {
  check(raw.manifest.batch===old.manifest.batch||raw.manifest.batch===old.manifest.batch+1,'invalid first v2 batch');
  if(raw.manifest.batch===old.manifest.batch) check(raw.manifest.sourceCommit===old.manifest.sourceCommit&&equal(readSourceRows(raw),readSourceRows(old)),'same initial batch cannot change content');
 }
 for(const name of [...bases,'principles.json'])check(raw.files[name]===old.files[name],'shared file incompatible: '+name);
 const {packMethodKnowledge}=await import(pathToFileURL(resolve(packer)));
 const packed=await packMethodKnowledge({...raw.files,'manifest.json':json(raw.manifest)});
 const m2text=packed['manifest.json'],m2=JSON.parse(m2text);
 checkMeta(m2,2);
 check(m2.batch===raw.manifest.batch&&m2.sourceCommit===raw.manifest.sourceCommit&&Buffer.byteLength(m2text)<=128*1024,'new manifest provenance/size');
 const rows=validateV2(m2,packed);
 check(equal(rows,readSourceRows(raw)),'v2 bodies differ from raw');
 check(packed['principles.json']===old.files['principles.json'],'principles changed');
 const pointer={'manifest-v2.json':describe(m2text)};
 const manifest={...legacyCore(old.manifest),shards:pointer};
 const files={...old.files,...Object.fromEntries(Object.entries(packed).filter(([n])=>shard.test(n))),'manifest-v2.json':m2text,'manifest.json':JSON.stringify(manifest,null,2)+'\n'};
 await writeNew(output,files);
 const checked=await readDual(output);
 check(equal(legacyCore(checked.legacy.manifest),legacyCore(old.manifest))&&equal(checked.rows,rows),'candidate readback differs');
 return {legacyBatch:old.manifest.batch,v2Batch:m2.batch,sourceCommit:m2.sourceCommit,counts:Object.fromEntries(Object.entries(rows).map(([k,v])=>[k,v.length])),legacyFrozen:true,manifestPointer:pointer,shardFiles:Object.keys(m2.files).length,eagerBytes:Object.entries(m2.files).filter(([n])=>bases.includes(n)||n.startsWith('index-')).reduce((s,[,v])=>s+v.bytes,0)};
}
export async function unpackDual({input,output}){
 const d=await readDual(input);
 const files={...Object.fromEntries(bases.map(n=>[n,d.files[n]])),'principles.json':d.legacy.files['principles.json']};
 for(const l of letters){
  const data={sourceCommit:d.m2.sourceCommit,records:d.rows[l],...(l==='D'&&d.rows.F.length?{sceneEffectCards:d.rows.F}:{})};
  files[l+'.json']=json(data);
 }
 files['fantasy-moves.json']=JSON.stringify(d.rows.F,null,2)+'\n';
 const manifest={schemaVersion:1,batch:d.m2.batch,sourceCommit:d.m2.sourceCommit,files:Object.fromEntries(names.map(n=>[n,describe(files[n])]))};
 files['manifest.json']=JSON.stringify(manifest,null,2)+'\n';
 await writeNew(output,files);
 const raw=await readLegacy(output,{local:true});
 check(equal(readSourceRows(raw),d.rows),'unpacked raw mismatch');
 return {batch:d.m2.batch,sourceCommit:d.m2.sourceCommit,counts:Object.fromEntries(Object.entries(d.rows).map(([k,v])=>[k,v.length]))};
}
export async function verifyDual(input,source){
 const d=await readDual(input);
 if(source){
  const raw=await readLegacy(source,{local:true});
  check(raw.manifest.sourceCommit===d.m2.sourceCommit&&raw.manifest.batch===d.m2.batch&&equal(readSourceRows(raw),d.rows)&&[...bases,'principles.json'].every(n=>raw.files[n]===d.legacy.files[n]),'dual differs from source');
 }
 return {legacyBatch:d.legacy.manifest.batch,v2Batch:d.m2.batch,sourceCommit:d.m2.sourceCommit,counts:Object.fromEntries(Object.entries(d.rows).map(([k,v])=>[k,v.length])),files:Object.keys(d.m2.files).length};
}
if(import.meta.main){
 const [mode,...args]=process.argv.slice(2);
 let result;
 if(mode==='pack'&&args.length===4)result=await prepareDual({source:args[0],legacyDir:args[1],output:args[2],packer:args[3]});
 else if(mode==='unpack'&&args.length===2)result=await unpackDual({input:args[0],output:args[1]});
 else if(mode==='verify'&&[1,2].includes(args.length))result=await verifyDual(...args);
 else throw Error('Usage: pack-sharded-release.mjs pack <raw-local> <frozen-legacy> <new-dir> <app-packer-path> | unpack <dual> <new-raw-dir> | verify <dual> [raw-local]');
 console.log(JSON.stringify(result,null,2));
}
