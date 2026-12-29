const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm");
const html=fs.readFileSync(__dirname+"/play.html","utf8");
vm.runInThisContext(html.match(/<script id="core-script">([\s\S]*?)<\/script>/)[1]);
const C=globalThis.MechanicsCore;
let counts={extraction:0,route:0,hidden:0,graphs:0,claim:0};
for(let seed=1;seed<=30;seed++)for(let stage=1;stage<=7;stage++){
 const l=C.extractionLevel(stage,seed);let occ=l.t.full,dark=l.initial;
 for(const i of l.solution){assert(C.exposed(l.t,occ,i));({occ,dark}=C.extract(l.t,occ,dark,i));}
 assert.equal(occ,l.t.full&~l.removed);assert.equal(dark,l.target);assert(l.wins>=1);assert(l.patterns>=2);
 const h=C.hintExtraction(l,l.t.full,l.initial);assert(h&&h.length===l.t.k);counts.extraction++;
 let r=C.routeLevel(stage,seed),s=C.routeSolver(r.worlds,r.qs);assert(s.cost<=r.budget&&r.budget<r.direct);assert(r.worlds.includes(r.actual));
 // Verify an adaptive optimal policy succeeds for every possible hidden assignment.
 for(const actual of r.worlds){let w=r.worlds.slice(),budget=r.budget;for(let i=0;i<30;i++){let b=C.routeSolver(w,r.qs);assert(b.cost<=budget);if(b.type==="route"){assert(Math.max(...w.map(x=>x[b.i]))<=budget);break;}const q=b.q,ans=C.answer(q,actual);budget-=q.cost;w=w.filter(x=>C.answer(q,x)===ans);assert(w.length&&w.length<r.worlds.length);if(i===29)assert.fail("no termination");}}
 counts.route++;
}
for(let seed of [1,12345,123456789,4294967295]){const l=C.hiddenLevel(seed);let occ=l.t.full,dark=l.initial;for(const i of l.solution)({occ,dark}=C.extract(l.t,occ,dark,i));assert.equal(occ,l.t.full&~l.removed);assert.equal(dark,0);counts.hidden++;}
for(let k of ["two","three","four","hex","grid"]){const g=C.graph(k),seen=new Set([0]),q=[0];for(let i=0;i<q.length;i++)for(const j of g.adj[q[i]])if(!seen.has(j)){seen.add(j);q.push(j);}
 assert.equal(seen.size,g.nodes.length);assert(g.pieces*2<g.nodes.length);for(const l of g.lines){assert.equal(new Set(l).size,3);assert(g.adj[l[0]].includes(l[1])&&g.adj[l[1]].includes(l[2]));}
 const board=Array(g.nodes.length).fill(-1);g.lines[0].forEach(i=>board[i]=0);assert(C.newLineClaims(g,board,0,new Set()).includes(0));assert(!C.newLineClaims(g,board,0,new Set([0])).includes(0));counts.graphs++;
}
for(let a of [0,1])for(let c of [0,1])for(let d of [0,1])for(let ins of [false,true]){const [x,y]=C.resolveClaim(a,c,d,ins);const v=c===d?3:1;assert.deepEqual([x,y],a===c?(ins?[v+1,-1]:[v,1]):(ins?[-1,2]:[v,-2]));counts.claim++;}
console.log(JSON.stringify(counts));
