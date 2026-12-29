/* Independent mechanic experiments. No external assets or dependencies. */
(function(root){
"use strict";
const bit=i=>1<<i, indices=(m,n)=>Array.from({length:n},(_,i)=>i).filter(i=>m&bit(i));
function rng(seed){let s=(Number(seed)>>>0)||1;return()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return(s>>>0)/4294967296;}}
const pick=(a,r)=>a[Math.floor(r()*a.length)];
function topology(level){
 const configs=[{w:3,h:3,k:3,name:"Pocket"},{w:3,h:3,k:4,name:"Square"},{w:4,h:3,k:4,name:"Wide"},{w:5,h:5,k:5,name:"Cross",keep:(x,y)=>x===2||y===2||Math.abs(x-2)+Math.abs(y-2)<=2},{w:4,h:4,k:5,name:"Hollow ring",keep:(x,y)=>x===0||y===0||x===3||y===3},{w:5,h:5,k:6,name:"Open square"},{w:5,h:5,k:6,name:"Diamond",keep:(x,y)=>Math.abs(x-2)+Math.abs(y-2)<=2}];
 const c=configs[Math.max(0,Math.min(configs.length-1,level-1))],cells=[];
 for(let y=0;y<c.h;y++)for(let x=0;x<c.w;x++)if(!c.keep||c.keep(x,y))cells.push({x,y});
 const n=cells.length,adj=cells.map(a=>cells.reduce((m,b,j)=>m|(Math.abs(a.x-b.x)+Math.abs(a.y-b.y)===1?bit(j):0),0));
 let boundary=0;adj.forEach((m,i)=>{if(indices(m,n).length<4)boundary|=bit(i);});
 return {w:c.w,h:c.h,k:c.k,name:c.name,cells,n,adj,boundary,full:(1<<n)-1};
}
function exposed(t,occ,i){return !!(occ&bit(i))&&!!((t.boundary&bit(i))||(t.adj[i]&(t.full^occ)));}
function extract(t,occ,dark,i){if(!exposed(t,occ,i))throw Error("Not exposed");if(dark&bit(i))dark^=t.adj[i]&occ;return{occ:occ&~bit(i),dark:dark&~bit(i)}}
function outcomes(t,initial,removal){
 const results=new Map();
 function walk(occ,dark,path){if(!(occ&removal)){let k=dark&occ;const item=results.get(k)||{count:0,path:path.slice()};item.count++;results.set(k,item);return;}
 for(const i of indices(occ&removal,t.n))if(exposed(t,occ,i)){let next=extract(t,occ,dark,i);walk(next.occ,next.dark,[...path,i]);}}
 walk(t.full,initial,[]);return results;
}
function extractionLevel(level,seed){
 const t=topology(level),r=rng((seed+Math.imul(level,57643))>>>0);let fallback;
 for(let tries=0;tries<80;tries++){
  let initial=0;for(let i=0;i<t.n;i++)if(r()<.47)initial|=bit(i);
  let occ=t.full,dark=initial,removed=0;
  for(let k=0;k<t.k;k++){let i=pick(indices(occ,t.n).filter(i=>exposed(t,occ,i)),r);removed|=bit(i);({occ,dark}=extract(t,occ,dark,i));}
  const result=outcomes(t,initial,removed),total=[...result.values()].reduce((n,v)=>n+v.count,0);
  const options=[...result.entries()].filter(([,v])=>v.count<total&&v.count<=Math.max(2,total*.55));
  const [target,item]=options.length?pick(options,r):[...result.entries()][0];
  const lvl={t,initial,removed,target,solution:item.path,orders:total,wins:item.count,patterns:result.size,hidden:-1};
  if(options.length&&result.size>=2)return lvl;
  fallback=lvl;
 }return fallback;
}
function hiddenLevel(seed){const t=topology(2),initial=(rng(seed)()<.5)?1:3,removed=15,target=0;return {t,initial,removed,target,solution:outcomes(t,initial,removed).get(target).path,hidden:1,orders:24,wins:initial===1?8:4,patterns:outcomes(t,initial,removed).size};}
function hintExtraction(l,occ,dark){
 if((occ|l.removed)!==l.t.full)return null;
 const find=(o,c)=>{if(!(o&l.removed))return c===l.target?[]:null;for(const i of indices(o&l.removed,l.t.n))if(exposed(l.t,o,i)){const n=extract(l.t,o,c,i),p=find(n.occ,n.dark);if(p!==null)return[i,...p]}return null;};return find(occ,dark);
}
function permutations(xs){if(!xs.length)return[[]];return xs.flatMap((x,i)=>permutations(xs.filter((_,j)=>i!==j)).map(p=>[x,...p]));}
function queries(n,revealCost,compareCost){const q=[];for(let i=0;i<n;i++){q.push({type:"reveal",i,cost:revealCost,id:"r"+i});for(let j=i+1;j<n;j++)q.push({type:"compare",i,j,cost:compareCost,id:"c"+i+j});}return q;}
const answer=(q,w)=>q.type==="reveal"?w[q.i]:w[q.i]<w[q.j];
function routeSolver(worlds,qs){
 const memo=new Map(),n=worlds[0].length;
 function rec(ws){const key=ws.map(w=>w.join(",")).join(";");if(memo.has(key))return memo.get(key);
 let best={cost:Infinity,type:"route",i:0};for(let i=0;i<n;i++){let cost=Math.max(...ws.map(w=>w[i]));if(cost<best.cost)best={cost,type:"route",i};}
 for(const q of qs){const groups=new Map();for(const w of ws){const k=answer(q,w);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(w);}if(groups.size<2)continue;
  let cost=q.cost+Math.max(...[...groups.values()].map(x=>rec(x).cost));if(cost<best.cost)best={cost,type:"query",q};}
 memo.set(key,best);return best;}return rec(worlds);
}
function routeLevel(level,seed){
 const r=rng((seed+Math.imul(level,15733))>>>0),n=level<5?3:4,values=n===3?[3,5,7]:[2,4,6,8],all=permutations(values),rc=level%3===0?2:1,cc=level%3===1?2:1,qs=queries(n,rc,cc);
 for(let tries=0;tries<60;tries++){let k=Math.min(all.length,(level<=2?2+level:level<=4?5:6+level%3));let chosen=all.slice();
  for(let i=chosen.length-1;i>0;i--){let j=Math.floor(r()*(i+1));[chosen[i],chosen[j]]=[chosen[j],chosen[i]];}
  const worlds=chosen.slice(0,k),optimal=routeSolver(worlds,qs),direct=Math.min(...Array.from({length:n},(_,i)=>Math.max(...worlds.map(w=>w[i]))));
  if(optimal.cost<direct)return {n,worlds,qs,rc,cc,budget:optimal.cost,actual:pick(worlds,r),optimal:optimal.cost,direct};
 }
 const worlds=[[3,5,7],[5,3,7]],q=queries(3,1,1);return{n:3,worlds,qs:q,rc:1,cc:1,budget:4,actual:pick(worlds,r),optimal:4,direct:5};
}
function resolveClaim(actual,claim,demand,inspected){const truth=actual===claim,value=claim===demand?3:1;return truth?(inspected?[value+1,-1]:[value,1]):(inspected?[-1,2]:[value,-2]);}
function graph(kind){const nodes=[],edges=[],lines=[];const edge=(a,b)=>edges.push([a,b]);const add=(x,y)=>{nodes.push({x,y});return nodes.length-1;};
 if(kind==="grid"){for(let y=0;y<4;y++)for(let x=0;x<4;x++)add(18+x*21.33,18+y*21.33);for(let y=0;y<4;y++)for(let x=0;x<4;x++){let i=y*4+x;if(x<3)edge(i,i+1);if(y<3)edge(i,i+4);if(x<2)lines.push([i,i+1,i+2]);if(y<2)lines.push([i,i+4,i+8]);}}
 else {const hex=kind==="hex",rings=kind==="two"?2:kind==="four"?4:3,sides=hex?6:4,per=sides*2;
  for(let r=0;r<rings;r++){const radius=44-r*((hex?24:34)/(rings-1)),v=[];for(let j=0;j<sides;j++){let angle=-Math.PI/2+(hex?0:-Math.PI/4)+2*Math.PI*j/sides;let rr=hex?radius:radius*Math.SQRT2;v.push([50+rr*Math.cos(angle),50+rr*Math.sin(angle)]);}
  // square coordinates use radius<=44; hex vertices use circumradius.
  for(let j=0;j<sides;j++){let k=(j+1)%sides;add(...v[j]);add((v[j][0]+v[k][0])/2,(v[j][1]+v[k][1])/2);}
  for(let i=0;i<per;i++)edge(r*per+i,r*per+(i+1)%per);
  for(let j=0;j<sides;j++)lines.push([r*per+2*j,r*per+2*j+1,r*per+(2*j+2)%per]);
  if(r>0)for(let j=1;j<per;j+=2)edge((r-1)*per+j,r*per+j);
  if(r>=2)for(let j=1;j<per;j+=2)lines.push([(r-2)*per+j,(r-1)*per+j,r*per+j]);}}
 const n=nodes.length,adj=Array.from({length:n},()=>[]);for(const[a,b]of edges){adj[a].push(b);adj[b].push(a);}
 return {nodes,edges,lines,adj,pieces:Math.max(3,Math.floor(n/3)),name:({two:"2 square rings",three:"3 square rings",four:"4 square rings",hex:"3 hexagonal rings",grid:"4 × 4 lattice"})[kind]};
}
function newLineClaims(g,board,p,claimed){return g.lines.map((l,i)=>l.every(j=>board[j]===p)&&!claimed.has(i)?i:-1).filter(i=>i>=0);}
root.MechanicsCore={rng,topology,exposed,extract,outcomes,extractionLevel,hiddenLevel,hintExtraction,routeSolver,routeLevel,answer,resolveClaim,graph,newLineClaims,indices,bit};
})(globalThis);
