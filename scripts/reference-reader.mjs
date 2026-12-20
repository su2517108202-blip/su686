import {readFileSync} from 'node:fs';
const groups={A:['a1','a2','a3','a4'],B:['b1','b2','b3','b4','b5'],C:['c1','c2','c3','c4','c5','c6'],D:['d1','d2','d3','d4','d5']};
const matchId=/^[a-z0-9][a-z0-9-]*$/u;
const cardLine=/^[-*] \*\*(?:适用场景|触发)\*\*[:：]\s*(.*?)\s*→\s*\[([^\]\n]+)\]\(#([a-z0-9-]+)\)\s*$/u;
const anchorLine=id=>'<a id="'+id+'"></a>';
function handbook(stage){
 const file=stage==='A'?'screen-adaptation-reference.md':'design-reference-library.md';
 return readFileSync(new URL('../references/'+file,import.meta.url),'utf8').replaceAll('\r\n','\n').split('\n');
}
function unique(lines,value){
 const first=lines.indexOf(value);
 if(first<0||lines.lastIndexOf(value)!==first)throw Error('目录或章节标记缺失、重复。');
 return first;
}
function catalogue(lines,route){
 const from=unique(lines,anchorLine('route-'+route))+1;
 const next=lines.findIndex((l,i)=>i>=from&&(/^<a id=|^## /u.test(l)));
 const menu=lines.slice(from,next<0?undefined:next);
 const title=menu.find(l=>l.startsWith('### '))?.slice(4);
 const entries=menu.flatMap(line=>{const m=line.match(cardLine);return m?[{id:m[3],title:m[2],when:m[1]}]:[];});
 if(!title||!entries.length||new Set(entries.map(e=>e.id)).size!==entries.length)throw Error('目录不完整。');
 return {route,title,entries};
}
function main([operation,id,anchor,...extra]){
 if(extra.length)throw Error('只接受一个目录和一个案例编号。');
 if(operation==='routes'&&Object.hasOwn(groups,id)&&anchor===undefined){
  const lines=handbook(id);
  console.log(JSON.stringify({stage:id,routes:groups[id].map(key=>{const x=catalogue(lines,key);return {id:key,title:x.title,count:x.entries.length};})}));
  return;
 }
 const stage=id?.[0]?.toUpperCase();
 if(!groups[stage]?.includes(id))throw Error('请输入有效的分组，比如 c4。');
 const lines=handbook(stage),menu=catalogue(lines,id);
 if(operation==='list'&&anchor===undefined){console.log(JSON.stringify(menu));return;}
 if(operation!=='read'||!anchor||!matchId.test(anchor))throw Error('格式：routes C；list c4；read c4 案例编号。');
 const record=menu.entries.find(x=>x.id===anchor);
 if(!record)throw Error('这个案例不在已选分组。');
 const start=unique(lines,anchorLine(anchor)),end=unique(lines,'<!-- end:'+anchor+' -->');
 if(end<=start+2||lines[start+1]!=='### '+record.title||lines.slice(start+1,end).some(l=>/^<a id=|^<!-- end:/u.test(l)))
  throw Error('章节不完整，未返回局部内容。');
 console.log(lines.slice(start,end+1).join('\n'));
}
try{main(process.argv.slice(2));}catch(e){process.stderr.write(e.message+'\n');process.exitCode=1;}
