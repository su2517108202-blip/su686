// Offline release-contract regression. Run with SU686_APP_PACKER pointing to the
// approved app-side packer. The fixtures never leave temporary directories.
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFile,writeFile,mkdtemp,rm,cp,readdir} from 'node:fs/promises';
import {join,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {tmpdir} from 'node:os';
import {createHash} from 'node:crypto';
import {prepareDual,unpackDual,verifyDual} from '../scripts/pack-sharded-release.mjs';
const base=join(dirname(fileURLToPath(import.meta.url)),'../knowledge-runtime');
const packer=process.env.SU686_APP_PACKER;
const parse=async (dir,n)=>JSON.parse(await readFile(join(dir,n),'utf8'));
const bytes=b=>({bytes:b.length,sha256:createHash('sha256').update(b).digest('hex')});
async function writeJson(dir,n,v){const b=Buffer.from(JSON.stringify(v)+'\n');await writeFile(join(dir,n),b);return bytes(b)}
const legacyFiles=['source.md','assets.md','design.md','video.md','A.json','B.json','C.json','D.json','principles.json'];
test('B89 frozen runtime, true sharded full rows, next large source, pointer and corruption negatives',{skip:!packer},async t=>{
 const d=await mkdtemp(join(tmpdir(),'su686-pack-test-'));t.after(()=>rm(d,{recursive:true,force:true}));
 const input=join(d,'raw'),dual=join(d,'dual'),unpacked=join(d,'unpacked');
 await cp(base,input,{recursive:true});
 const originalManifest=await parse(input,'manifest.json');delete originalManifest.shards;
 await writeJson(input,'manifest.json',originalManifest);
 const first=await prepareDual({source:input,legacyDir:input,output:dual,packer});
 assert.equal(first.legacyBatch,originalManifest.batch);assert.equal(first.v2Batch,originalManifest.batch);
 for(const n of legacyFiles)assert.deepEqual(await readFile(join(input,n)),await readFile(join(dual,n)),n);
 const ptr=await parse(dual,'manifest.json');assert.deepEqual({...ptr,shards:undefined},{...originalManifest,shards:undefined});
 assert.deepEqual(ptr.shards['manifest-v2.json'],bytes(await readFile(join(dual,'manifest-v2.json'))));
 await unpackDual({input:dual,output:unpacked});assert.deepEqual((await verifyDual(dual,unpacked)).counts,first.counts);
 // Only synthetic test fixtures: add enough unique, schema-valid specialty
 // records to make the editable raw D exceed the old network budget.
 const next=join(d,'next'),nextDual=join(d,'next-dual');
 await cp(unpacked,next,{recursive:true});
 const m=await parse(next,'manifest.json'),curr=await parse(next,'D.json');
 for(let i=0;i<250;i++){
  const n=curr.sceneEffectCards.length+1;
  curr.sceneEffectCards.push({id:'fx-'+String(n).padStart(3,'0'),name:'fixture-'+n,family:'纯特效｜测试',aliases:['test-alias-'+n],use:'测试'.repeat(100),staging:'测试'.repeat(100),writing:'测试'.repeat(100),boundary:'测试'.repeat(100),mediumClues:['test-medium-'+n],processClues:['test-process-'+n],resultClues:['test-result-'+n]});
 }
 m.batch+=1;m.files['D.json']=await writeJson(next,'D.json',curr);await writeJson(next,'manifest.json',m);
 assert.ok(m.files['D.json'].bytes>2*1024*1024);
 const second=await prepareDual({source:next,legacyDir:dual,output:nextDual,packer});
 assert.equal(second.legacyBatch,first.legacyBatch);assert.equal(second.v2Batch,first.v2Batch+1);assert.equal(second.counts.F,first.counts.F+250);
 for(const n of legacyFiles)assert.deepEqual(await readFile(join(input,n)),await readFile(join(nextDual,n)),n);
 assert.deepEqual((await verifyDual(nextDual,next)).counts,second.counts);
 const manifest2=await parse(nextDual,'manifest-v2.json');assert.ok(Object.values(manifest2.files).every(x=>x.bytes<=2*1024*1024));
 // Rollback is explicit: reading the earlier immutable artifact still works,
 // never silently repointing the live sequence backwards.
 assert.deepEqual((await verifyDual(dual,input)).counts,first.counts);
 await assert.rejects(prepareDual({source:input,legacyDir:nextDual,output:join(d,'rollback'),packer}),/rollback/);
 // Tamper a body then the pointer; corrupted version must not be accepted.
 const broken=join(d,'broken');await cp(nextDual,broken,{recursive:true});
 const body=(await readdir(broken)).filter(n=>/^F-/.test(n)).sort().at(-1);
 await writeFile(join(broken,body),'{}');
 await assert.rejects(verifyDual(broken),/hash\/size/);
 const brokenPtr=join(d,'bad-pointer');await cp(nextDual,brokenPtr,{recursive:true});const p=await parse(brokenPtr,'manifest.json');p.shards['manifest-v2.json'].bytes++;await writeJson(brokenPtr,'manifest.json',p);
 await assert.rejects(verifyDual(brokenPtr),/pointer mismatch/);
});
