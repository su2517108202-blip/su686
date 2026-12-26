import assert from 'node:assert/strict';
import test from 'node:test';
import {execFileSync} from 'node:child_process';
import {readFileSync,copyFileSync,mkdtempSync,mkdirSync,rmSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
const cli=(...args)=>execFileSync(process.execPath,['scripts/reference-reader.mjs',...args],{encoding:'utf8',stdio:['ignore','pipe','pipe']});
const parse=(...args)=>JSON.parse(cli(...args));
test('four stage directories list subcategories without preselection',()=>{
 const expected={A:4,B:5,C:6,D:5};
 for(const [s,n] of Object.entries(expected)){
  const out=parse('routes',s);
  assert.equal(out.stage,s);assert.equal(out.routes.length,n);
  assert.ok(out.routes.every(x=>x.id.startsWith(s.toLowerCase())&&x.count>0));
  assert.ok(!JSON.stringify(out).includes('案例正文'));
 }
});
test('short lists return only titles and applicability conditions, in handbook order',()=>{
 const out=parse('list','c4'); assert.equal(out.route,'c4');
 assert.ok(out.entries.length>2);
 assert.ok(out.entries.every(x=>Object.keys(x).sort().join(',')==='id,title,when'));
 const id='darken-distractor-keep-evidence'; assert.ok(out.entries.some(x=>x.id===id));
 const body=cli('read','c4',id);assert.ok(body.includes('铜销'));assert.ok(body.includes('仍见箱形'));assert.ok(body.includes('不吞贴箱边的铜销'));assert.ok(body.includes('下拍必要物仍须可认'));assert.ok(body.endsWith('<!-- end:'+id+' -->\n'));assert.ok(!body.includes('<a id="route-'));
});
test('same reader produces identical routing and card bodies for public and frozen old labels',()=>{
 const root=mkdtempSync(join(tmpdir(),'su686-reference-label-'));
 try{
  mkdirSync(join(root,'scripts'));mkdirSync(join(root,'references'));
  copyFileSync('scripts/reference-reader.mjs',join(root,'scripts/reference-reader.mjs'));
  for(const book of ['design-reference-library.md','screen-adaptation-reference.md']){
   const latest=readFileSync('references/'+book,'utf8');
   assert.match(latest,/^[-*] \*\*适用场景\*\*[：:]/m);
   assert.doesNotMatch(latest,/^[-*] \*\*触发\*\*[：:]/m);
   writeFileSync(join(root,'references',book),latest.replace(/^([-*] \*\*)适用场景(?=\*\*[：:])/gm,'$1触发'));
  }
  for(const args of [['list','a3'],['list','c4'],['read','c1','contact-before-visible-spread']]){
   const frozen=execFileSync(process.execPath,['scripts/reference-reader.mjs',...args],{cwd:root,encoding:'utf8'});
   assert.equal(cli(...args),frozen);
  }
 }finally{rmSync(root,{recursive:true,force:true});}
});
test('label-free staged materials can be read precisely across A/B/C/D',()=>{
 const ids=[['a1','adapt-child-recording-enters-story-as-family-problem'],['b2','face-surface-state-on-stable-identity'],['c1','settled-effect-before-character-reentry'],['d4','aleph2-background-behind-near-lens-foreground']];
 for(const [g,id] of ids){const body=cli('read',g,id);assert.ok(body.endsWith('<!-- end:'+id+' -->\n'));assert.equal((body.match(/^<a id=/gm)||[]).length,1)}
});
test('refuses route/anchor mismatch, invalid input, and unknown case without any partial body',()=>{
 for(const args of [['read','b2','darken-distractor-keep-evidence'],['read','c4','unknown-nothing'],['list','A'],['routes','Q'],['read','c4','https://example.com']]){
  assert.throws(()=>cli(...args),e=>e.status!==0&&e.stdout==='');
 }
});

test('each visible stage row has a unique, complete readable chapter',()=>{
 const stages=['A','B','C','D'], totals={};const global=new Set();
 for(const stage of stages){
  const {routes}=parse('routes',stage);
  totals[stage]=0;
  for(const {id:group,count} of routes){
   const {entries}=parse('list',group);assert.equal(entries.length,count);
   for(const {id} of entries){assert.ok(!global.has(id),id);global.add(id);
     const body=cli('read',group,id);
     assert.ok(body.startsWith('<a id="'+id+'"></a>\n### '),id);
     assert.ok(body.endsWith('<!-- end:'+id+' -->\n'),id);
   }
   totals[stage]+=count;
  }
 }
 assert.ok(totals.A>=197);
 assert.ok(totals.B+totals.C+totals.D>=261);
});

test('production adaptation entries do not include the research appendix or retired cards',()=>{
 const ids=new Set(['adapt-use-common-institution-to-weave-standalones','adapt-ask-source-for-offpage-circumstance','adapt-pilot-ends-at-later-story-launch']);
 for(const {id} of parse('routes','A').routes){
  for(const row of parse('list',id).entries){
   assert.ok(!ids.has(row.id),row.id);
   const body=cli('read',id,row.id);
   assert.match(body,/\*\*(?:写法|取舍与用法)。\*\*/);
   assert.match(body,/\*\*原创(?:练习|例|粗稿)。\*\*/);
   assert.ok(!/https?:\/\//u.test(body),row.id);
   assert.match(body,new RegExp('#source-'+row.id+'\\)'));
  }
 }
});
test('production reference for orbit, facial state, settled effect and ordinary emotion is actionable before source research',()=>{
 const fixtures=[
  ['b2','face-surface-state-on-stable-identity',['同一脸部身份母图','露回仍在同一身体侧','不搬迁或扩散污痕']],
  ['c1','settled-effect-before-character-reentry',['同一柱脚和地面关系','由原位主动顶开','剩余堆积']],
  ['c4','slow-orbit-reveal-one-new-side',['机位自正前沿右小弧','原半月锁扣','停在能读锁扣的位置']],
  ['d5','seedance25-emotion-not-glow',['Seedance-2.5','自然微小反光']]
 ];
 const appendix=readFileSync('references/design-reference-library.md','utf8').split('## 出处与证据边界（核查附录，不在制作目录）')[1];
 for(const [g,id,keys] of fixtures){
  const body=cli('read',g,id);
  for(const key of keys)assert.ok(body.includes(key),id+': '+key);
  assert.ok(!/https?:\/\//u.test(body),id);
  assert.ok(appendix.includes('<a id="source-'+id+'"></a>'),id);
 }
});
