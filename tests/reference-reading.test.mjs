import assert from 'node:assert/strict';
import test from 'node:test';
import {execFileSync} from 'node:child_process';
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
test('short lists return only titles and triggers, in handbook order',()=>{
 const out=parse('list','c4'); assert.equal(out.route,'c4');
 assert.ok(out.entries.length>2);
 assert.ok(out.entries.every(x=>Object.keys(x).sort().join(',')==='id,title,when'));
 const id='darken-distractor-keep-evidence'; assert.ok(out.entries.some(x=>x.id===id));
 const body=cli('read','c4',id);assert.ok(body.includes('铜销'));assert.ok(body.includes('不能压到认不出'));assert.ok(body.endsWith('<!-- end:'+id+' -->\n'));assert.ok(!body.includes('<a id="route-'));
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
 assert.equal(totals.A,200);
 assert.equal(totals.B+totals.C+totals.D,261);
});
