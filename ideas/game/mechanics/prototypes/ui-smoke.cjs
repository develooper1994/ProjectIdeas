/* Headless event/state smoke test using an intentionally minimal DOM adapter.
   Does NOT validate browser layout, accessibility tree, rendering, or CSS. */
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm");
const html=fs.readFileSync(__dirname+"/play.html","utf8"),listeners={},els={};function element(id){return els[id]??={innerHTML:"",value:"",addEventListener(name,fn){listeners[id+":"+name]=fn;}}}
const storage=new Map(),ctx={console,localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},document:{getElementById:id=>element(id),addEventListener:(name,fn)=>listeners["doc:"+name]=fn}};
vm.createContext(ctx);
for(const id of ["core","ui"])vm.runInContext(html.match(new RegExp('<script id="'+id+'-script">([\\s\\S]*?)<\\/script>'))[1],ctx);
const C=ctx.MechanicsCore,game=()=>element("game").innerHTML;
function click(action){const tag=game().includes('data-action="'+action+'"')||element("nav").innerHTML.includes('data-action="'+action+'"');assert(tag,"missing action "+action);listeners["doc:click"]({target:{closest:()=>({dataset:{action},disabled:false})}});}
assert(game().includes("Hedef şekil"));for(const i of C.extractionLevel(1,42017).solution)click("remove:"+i);assert(game().includes("Hedef tamamlandı"));
click("stage:8");assert(game().includes("Gizli durum sonucu saklı"));click("scan");assert(game().includes("İnceleme kullanıldı"));for(const i of C.hiddenLevel(42017).solution)click("remove:"+i);assert(game().includes("Hedef tamamlandı"));
click("mode:route");let r=C.routeLevel(1,42017),w=r.worlds;for(let i=0;i<20;i++){let b=C.routeSolver(w,r.qs);if(b.type==="route"){click("commit:"+b.i);break;}click("query:"+b.q.id);let ans=C.answer(b.q,r.actual);w=w.filter(x=>C.answer(b.q,x)===ans);}assert(game().includes("Garantili rota!"));
click("mode:bluff");for(let i=0;i<8;i++){click("claim-view");click("claim:0");assert(!game().includes("Gizli simgen:"));click("audit-view");click(i<6?"verdict:1":"verdict:0");click("advance");}assert(game().includes("8 tur tamamlandı"));
element("graph-kind").value="two";click("mode:graph");for(const [kind,count] of [["three",24],["hex",36],["four",32],["grid",16]]){element("graph-kind").value=kind;listeners["game:change"]({target:{id:"graph-kind"}});assert(game().includes(count+" düğüm"));}
for(let i of [0,4,1,5,2])click("node:"+i);assert(game().includes("yeni hat kurdu"));
for(let i of [6,3,7,8,9])click("node:"+i);
const g=C.graph("grid");
for(let t=0;t<22&&!game().includes("Oyun bitti");t++){
 const player=game().includes("Oyuncu 1 · Hareket")?0:1,board=Array(g.nodes.length).fill(-1);
 for(const m of game().matchAll(/class="node ([^"]*)"[^>]*data-action="node:(\d+)"/g)){board[+m[2]]=m[1].includes("p0")?0:m[1].includes("p1")?1:-1;}
 let chosen=-1,next=-1;for(let i=0;i<board.length&&chosen<0;i++)if(board[i]===player){const j=g.adj[i].find(x=>board[x]===-1);if(j!==undefined){chosen=i;next=j;}}
 if(chosen<0)click("pass");else{click("node:"+chosen);click("node:"+next);}
}
assert(game().includes("Oyun bitti"));
assert(JSON.parse(storage.get("mechanics-lab-v1")).cleared["extract:1:42017"]);console.log("PASS: DOM-adapter event/state smoke — extraction, hidden reveal, route, 8-round bluff, graph switching/scoring and progress persistence");
