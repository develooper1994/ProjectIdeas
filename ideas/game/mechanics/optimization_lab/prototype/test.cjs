const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict'), path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,"play.html"),"utf8");const c={};vm.createContext(c);vm.runInContext(html.match(/<script id="engine">([\s\S]*?)<\/script>/)[1],c);const L=c.Lab;
function patterns(seq){const ps=new Set([""]);for(let i=0;i<seq.length;i++)for(let j=i+2;j<=seq.length;j++)ps.add(seq.slice(i,j));return [...ps]}
let results=[];
for(const l of L.levels){let opts=[];
if(l.type==="compress")opts=patterns(l.seq).map(p=>({p}));
if(l.type==="pattern")opts=l.rules.flatMap((_,rule)=>l.options.map(pred=>({rule,pred})));
if(l.type==="route")for(const a of ["bridge","detour"])for(const b of ["bridge","detour"])for(const order of ["A","B"])opts.push({a,b,order});
if(l.type==="pack")for(let n=0;n<8;n++)opts.push({assign:[n&1,n>>1&1,n>>2&1]});
if(l.type==="transmit")for(const p of patterns(l.seq))for(const link of ["fast","slow"])opts.push({p,link});
if(l.type==="forecast")for(let rule=0;rule<l.rules.length;rule++)for(const pred of l.options)for(const p of patterns(l.seq+pred))for(const link of ["fast","slow"])opts.push({rule,pred,p,link});
const wins=opts.filter(s=>L.check(l,s).ok);
assert(wins.length>0,l.title+" solvable");assert(wins.length<opts.length,l.title+" has failure states");results.push({id:l.id,states:opts.length,solutions:wins.length,example:wins[0]});
if(l.type==="compress"||l.type==="transmit")for(const p of patterns(l.seq)){const a=L.encode(l.seq,p);assert.equal(a.decoded,l.seq);assert.equal(a.cost,a.body.length+a.dict)}
}
assert.equal(Math.min(...patterns(L.levels[1].seq).map(p=>L.encode(L.levels[1].seq,p).cost)),14);
assert.equal(L.encode(L.levels[1].seq,"ABCXYZ").cost,15);
assert.equal(L.encode("ABABABABABAB","AB").cost,9);
console.log(JSON.stringify(results,null,2));
