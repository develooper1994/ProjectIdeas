(function(){
"use strict";
const C=globalThis.MechanicsCore,$=id=>document.getElementById(id),app=$("game"),meta=$("meta");
let mode="extract",seed=42017,stage=1,state=null;
let saved={wins:{},clean:{},cleared:{},cleanCleared:{},shapes:{},matches:{}};try{saved={...saved,...JSON.parse(localStorage.getItem("mechanics-lab-v1")||"{}")};}catch{}
function save(){try{localStorage.setItem("mechanics-lab-v1",JSON.stringify(saved));}catch{}}
function win(key,clean=true){const id=key+":"+stage+":"+seed;saved.cleared[id]=true;saved.wins[key]=(saved.wins[key]||0)+1;if(clean){saved.cleanCleared[id]=true;saved.clean[key]=(saved.clean[key]||0)+1;}if(key==="extract")saved.shapes[state.level.t.name]=true;save();stats();}
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
const btn=(label,action,cls="",disabled=false)=>`<button class="${cls}" data-action="${action}" ${disabled?"disabled":""}>${label}</button>`;
const seedControl=()=>`<label>Tohum <input id="seed" type="number" min="1" max="4294967295" value="${seed}"></label><div class="actions">${btn("Uygula","apply")}${btn("Yeni meydan okuma","shuffle","primary")}</div>`;
function stats(){const w=Object.keys(saved.cleared).length,cl=Object.keys(saved.cleanCleared).length,sh=Object.keys(saved.shapes).length;$("record").innerHTML=`<span title="Benzersiz seviye/tohum"><strong>${w}</strong> farklı hedef</span><span><strong>${cl}</strong> yardımsız</span><span title="3 farklı biçim hedefi"><strong>${Math.min(sh,3)}/3</strong> biçim</span>`;}
const modes={extract:["Reaktif çıkarma","1 oyuncu","Şekli koru, renkleri dönüştür"],route:["Bilginin bedeli","1 oyuncu","Bilgi ve hareket aynı bütçeden"],bluff:["İddia pazarı","2 oyuncu","Güven, denetle, blöf yap"],graph:["Bağlantı düellosu","2 oyuncu","Değişken tahtada hatlar kur"]};
function renderNav(){ $("nav").innerHTML=Object.entries(modes).map(([k,v])=>`<button class="mode ${mode===k?"selected":""}" data-action="mode:${k}" aria-pressed="${mode===k}"><span class="mode-name">${v[0]}</span><span class="mode-sub">${v[1]} · ${v[2]}</span></button>`).join("");}
function finish(key,clean){if(!state.reported){state.reported=true;win(key,clean);}}
function reset(){
 if(mode==="extract"){const level=stage===8?C.hiddenLevel(seed):C.extractionLevel(stage,seed);state={level,occ:level.t.full,dark:level.initial,removed:0,scan:false,moves:0,hint:-1,assist:false,done:false,reported:false,msg:"Çıkarmak için dışarıya veya boş hücreye komşu bir taşı seç."};}
 if(mode==="route"){const l=C.routeLevel(stage,seed);state={l,worlds:l.worlds.slice(),money:l.budget,done:false,answerLog:[],used:new Set(),assist:false,msg:"Olası maliyetleri incele. Her durumda bütçeye sığan bir yol seç.",reported:false};}
 if(mode==="bluff"){state={round:0,scores:[0,0],audits:[3,3],history:[],phase:"pass-claim",actual:0,demand:0,claim:null,done:false,reported:false};newClaim();}
 if(mode==="graph"){const kind=$("graph-kind")?.value||state?.kind||"two",g=C.graph(kind);state={kind,g,board:Array(g.nodes.length).fill(-1),claimed:new Set(),owner:{},points:[0,0],placed:[0,0],turn:0,moves:0,selected:-1,passes:0,done:false,reported:false,msg:"Oyuncu 1: boş bir düğüme taş yerleştir."};}
 render();
}
function switchMode(m){mode=m;stage=1;state=null;reset();}
function ui(){
 renderNav();stats();const v=modes[mode];meta.innerHTML=`<div class="eyebrow">${v[1]} · Deney prototipi</div><h1>${v[0]}</h1><p>${v[2]}</p>`; 
}
function stageControl(max,labels){return `<div class="levels" role="group" aria-label="Seviye">${Array.from({length:max},(_,i)=>btn(labels?.[i]||i+1,"stage:"+(i+1),stage===i+1?"active":"")).join("")}</div>`;}
function render(){ui();if(mode==="extract")renderExtract();if(mode==="route")renderRoute();if(mode==="bluff")renderBluff();if(mode==="graph")renderGraph();}
function boardHTML(t,occ,dark,{target=false,hidden=-1,scan=false,hint=-1,done=false,removedMask=0}={}){
 let slots="";for(let y=0;y<t.h;y++)for(let x=0;x<t.w;x++){const i=t.cells.findIndex(a=>a.x===x&&a.y===y);if(i<0){slots+='<span class="void"></span>';continue;}
 const filled=!!(occ&C.bit(i)),isDark=!!(dark&C.bit(i)),masked=i===hidden&&!scan&&filled,label=masked?"?":filled?(isDark?"◆":"●"):"·",classes=["tile",!filled?"empty":masked?"masked":isDark?"dark":"light",i===hint?"hint":"",!target&&filled&&C.exposed(t,occ,i)?"exposed":""].join(" ");
 if(target)slots+=`<span class="${classes}" aria-label="${filled?(isDark?"Koyu hedef":"Açık hedef"):"Boş hedef"}">${label}</span>`;
 else slots+=`<button class="${classes}" aria-label="Hücre ${i+1}: ${masked?"gizli":filled?(isDark?"koyu":"açık"):"boş"}" data-action="remove:${i}" ${!filled||done||!C.exposed(t,occ,i)?"disabled":""}>${label}</button>`;}
 return `<div class="board" style="--cols:${t.w}">${slots}</div>`;
}
function renderExtract(){
 const s=state,l=s.level,t=l.t,remain=t.k-s.moves,goalOcc=t.full&~l.removed;
 app.innerHTML=`<section class="panel controls"><div><label>Seviye ve biçim</label>${stageControl(8,["1","2","3","4","5","6","7","Gizli"])}</div><div class="seed">${seedControl()}</div></section>
 <section class="panel"><div class="statusline"><div><span class="pill">${t.name} · ${t.n} hücre</span><span class="pill">${remain} kaldırma kaldı</span>${l.hidden>=0?`<span class="pill">${s.scan?"İnceleme kullanıldı":"1 inceleme hakkı"}</span>`:""}</div><strong>${s.done?(s.success?"Başardın!":"Hedef tutmadı"):"Hedef: kalan şekil + renk"}</strong></div>
 <div class="boards"><div><h2>Oyun alanı</h2>${boardHTML(t,s.occ,s.dark,{hidden:l.hidden,scan:s.scan,hint:s.hint,done:s.done})}</div><div><h2>Hedef şekil</h2>${boardHTML(t,goalOcc,l.target,{target:true})}</div></div>
 <div class="legend"><span><i class="chip dark">◆</i> Koyu taşı çıkarınca komşular renk değiştirir.</span><span><i class="chip light">●</i> Açık taş renk değiştirmez.</span></div>
 <div class="notice ${s.done?(s.success?"success":"warning"):""}" role="status">${esc(s.msg)}</div>
 <div class="actions">${btn("Baştan başla","reset")}${l.hidden>=0?btn(s.scan?"İncelendi":"Gizli taşı incele","scan","",s.scan||s.done||!(s.occ&C.bit(l.hidden))):btn("İpucu","hint","",s.done)}${btn("Sonraki seviye","next","primary",!s.success||stage>=8)}</div></section>
 <section class="panel compact"><h2>Meydan okuma</h2><p>Hedef şekli ve renkleri tam olarak tuttur. Yardımsız kazan, sonra farklı tohumla aynı biçimde yeni bir bulmaca dene. Koyu/gizli taşların etkisi yalnızca oyun kurallarına bağlıdır.</p><p class="small">Doğrulanan örnek: ${l.orders} yasal çıkarma sırası${l.hidden>=0&&!s.done?" · Gizli durum sonucu saklı":` · ${l.wins} kazanan sıralama`}. Hedef: üç farklı biçimde başarı ve yardımsız çözümler.</p></section>`;
}
function remove(i){
 const s=state,l=s.level;if(s.done||!C.exposed(l.t,s.occ,i))return;
 const wasDark=!!(s.dark&C.bit(i)),isHidden=i===l.hidden;({occ:s.occ,dark:s.dark}=C.extract(l.t,s.occ,s.dark,i));s.moves++;s.hint=-1;s.msg=isHidden?`Gizli taş ${wasDark?"koyu":"açık"} çıktı.`:wasDark?"Koyu taş komşularının rengini çevirdi.":"Açık taş kaldırıldı.";
 if(!(l.removed&C.bit(i))){s.done=true;s.success=false;s.msg="Hedefte kalması gereken bir taşı çıkardın. Tekrar deneyebilirsin.";}
 else if(s.moves===l.t.k){s.done=true;s.success=s.occ===(l.t.full&~l.removed)&&s.dark===l.target;s.msg=s.success?"Hedef tamamlandı! Farklı biçim veya yeni tohum deneyebilirsin.":"Şekil doğru olsa da renk dizilimi tutmadı. Sırayı değiştir.";if(s.success)finish("extract",!s.assist);}
 render();
}
function renderRoute(){
 const s=state,l=s.l,n=l.n,qs=l.qs,L=i=>String.fromCharCode(65+i);
 app.innerHTML=`<section class="panel controls"><div><label>Seviye</label>${stageControl(7)}</div><div class="seed">${seedControl()}</div></section>
 <section class="panel"><div class="statusline"><span class="pill">Bütçe ${s.money} / ${l.budget}</span><span class="pill">${s.worlds.length} olası durum</span><strong>${s.done?(s.success?"Rota güvenli":"Meydan okuma bitti"):"Garantili rota seç"}</strong></div>
 <div class="routecards">${Array.from({length:n},(_,i)=>{const v=s.worlds.map(w=>w[i]),max=Math.max(...v),min=Math.min(...v);return `<div class="routecard"><h2>Rota ${L(i)}</h2><div class="cost">${min===max?min:min+"–"+max}</div><p>En kötü: ${max}</p>${btn("Rotayı seç","commit:"+i,max<=s.money?"primary":"",s.done)}</div>`;}).join("")}</div>
 <h2>Bilgi edin</h2><div class="query-list">${qs.map(q=>{const possible=new Set(s.worlds.map(w=>C.answer(q,w))).size>1;return btn(q.type==="reveal"?`${L(q.i)} maliyeti · ${q.cost}`:`${L(q.i)} &lt; ${L(q.j)}? · ${q.cost}`,"query:"+q.id,"",s.done||!possible||s.used.has(q.id)||q.cost>s.money)}).join("")}</div>
 <details open><summary>Mevcut olasılıklar (${s.worlds.length})</summary><table><thead><tr>${Array.from({length:n},(_,i)=>"<th>"+L(i)+"</th>").join("")}</tr></thead><tbody>${s.worlds.map(w=>"<tr>"+w.map(v=>"<td>"+v+"</td>").join("")+"</tr>").join("")}</tbody></table></details>
 <div class="notice ${s.done?(s.success?"success":"warning"):""}" role="status">${esc(s.msg)}</div><p class="small">${s.answerLog.map(esc).join(" · ")}</p>
 <div class="actions">${btn("Tekrar","reset")}${btn("İpucu","routehint","",s.done)}${btn("Sonraki seviye","next","primary",!s.success||stage>=7)}</div></section>
 <section class="panel compact"><h2>Amaç</h2><p>Her olasılıkta rota bütçeye sığmalı. Bilgiye harcadığın her puan yolculuk bütçesini azaltır. Seviye çözülebilirliği minimax ile kontrol edilir. Yeni tohum farklı olasılıklar verir.</p></section>`;
}
function query(id){const s=state,q=s.l.qs.find(q=>q.id===id);if(!q||s.done||s.money<q.cost||s.used.has(id)||new Set(s.worlds.map(w=>C.answer(q,w))).size<2)return;
 const ans=C.answer(q,s.l.actual),L=i=>String.fromCharCode(65+i);s.money-=q.cost;s.used.add(id);s.worlds=s.worlds.filter(w=>C.answer(q,w)===ans);
 s.answerLog.push(q.type==="reveal"?`${L(q.i)}=${ans}`:`${L(q.i)}<${L(q.j)}: ${ans?"evet":"hayır"}`);s.msg="Bilgi olasılıkları daralttı; kalan bütçeni kontrol et.";
 if(C.routeSolver(s.worlds,s.l.qs).cost>s.money){s.done=true;s.success=false;s.msg="Kalan bütçeyle garantili rota yok. Daha az veya farklı bilgi edinmeyi dene.";}render();
}
function commitRoute(i){const s=state;if(s.done)return;const max=Math.max(...s.worlds.map(w=>w[i]));s.done=true;s.success=max<=s.money;s.msg=s.success?`Garantili rota! Gerçek maliyet ${s.l.actual[i]}, en kötü maliyet ${max}, kalan ${s.money-max}.`:"Bir olasılıkta bütçe aşılıyor; şansa dayanmak yeterli değil.";if(s.success)finish("route",!s.assist);render();}
function newClaim(){const s=state,r=C.rng((seed+Math.imul(s.round+1,92821))>>>0);s.actual=r()<.5?0:1;s.demand=r()<.5?0:1;s.claim=null;s.phase="pass-claim";}
const sym=i=>i===0?"Çember ●":"Üçgen ▲",pname=i=>"Oyuncu "+(i+1);
function renderBluff(){
 const s=state,claimant=s.round%2,auditor=1-claimant;
 let body="";
 if(s.done)body=`<div class="pass"><h2>${s.scores[0]===s.scores[1]?"Berabere":pname(s.scores[0]>s.scores[1]?0:1)+" kazandı"}</h2><p>8 tur tamamlandı. Yeni tohumla farklı iddialar dene.</p>${btn("Yeni karşılaşma","shuffle","primary")}</div>`;
 else if(s.phase==="pass-claim")body=`<div class="pass"><h2>Cihazı ${pname(claimant)} alsın</h2><p>Diğer oyuncu ekrana bakmasın.</p>${btn("Gizli simgeyi aç","claim-view","primary")}</div>`;
 else if(s.phase==="claim")body=`<h2>Gizli simgen: ${sym(s.actual)}</h2><p>Talep edilen simge ${sym(s.demand)}: 3 puan. Diğer simge: 1 puan. Doğru söyleyebilir veya oyundaki iddianı değiştirebilirsin.</p><div class="actions">${btn("Çember olduğunu iddia et","claim:0","primary")}${btn("Üçgen olduğunu iddia et","claim:1","primary")}</div>`;
 else if(s.phase==="pass-audit")body=`<div class="pass"><h2>Cihazı ${pname(auditor)} alsın</h2><p>Gizli simge saklandı.</p>${btn("İddiayı göster","audit-view","primary")}</div>`;
 else if(s.phase==="audit")body=`<h2>İddia: ${sym(s.claim)}</h2><p>Talep: ${sym(s.demand)}. Kalan denetim hakkın: ${s.audits[auditor]}.</p><div class="actions">${btn("Kabul et","verdict:0","primary")}${btn("Denetle","verdict:1","",s.audits[auditor]===0)}</div>`;
 else{const h=s.history.at(-1);body=`<h2>${h.truth?"Doğru iddia":"Blöf"} · ${h.inspected?"Denetlendi":"Kabul edildi"}</h2><p>Gerçek: ${sym(h.actual)}. İddia: ${sym(h.claim)}. İddia sahibi ${h.delta[0]>=0?"+":""}${h.delta[0]}, denetçi ${h.delta[1]>=0?"+":""}${h.delta[1]} puan.</p>${btn(s.round===7?"Sonucu gör":"Sonraki tur","advance","primary")}`;}
 app.innerHTML=`<section class="panel controls"><div><label>Karşılaşma</label><strong>8 tur · Roller dönüşümlü</strong></div><div class="seed">${seedControl()}</div></section><section class="panel"><div class="scoreboard">${s.scores.map((v,i)=>`<div><span>${pname(i)}</span><strong>${v}</strong><small>${s.audits[i]} denetim</small></div>`).join("")}</div><div class="statusline"><span class="pill">Tur ${Math.min(s.round+1,8)} / 8</span></div>${body}</section><section class="panel compact"><h2>Oyun kuralları</h2><table><thead><tr><th></th><th>Kabul</th><th>Denetim</th></tr></thead><tbody><tr><th>Doğru</th><td>Değer / +1</td><td>Değer+1 / −1</td></tr><tr><th>Blöf</th><td>Değer / −2</td><td>−1 / +2</td></tr></tbody></table><p class="small">Puanlar iddia sahibi / denetçi sırasındadır. Gerçek para veya bahis yok. İddia sonuçları her tur açılır; önceki turlara göre karar verebilirsin.</p><details><summary>Geçmiş turlar (${s.history.length})</summary>${s.history.map((h,i)=>`<p>${i+1}. ${pname(i%2)} · ${sym(h.claim)} · ${h.truth?"doğru":"blöf"} · ${h.inspected?"denetim":"kabul"}</p>`).join("")}</details></section>`;
}
function verdict(inspected){const s=state;if(s.phase!=="audit")return;let a=s.round%2,b=1-a;if(inspected&&s.audits[b]<=0)return;if(inspected)s.audits[b]--;let delta=C.resolveClaim(s.actual,s.claim,s.demand,inspected);s.scores[a]+=delta[0];s.scores[b]+=delta[1];s.history.push({truth:s.actual===s.claim,actual:s.actual,claim:s.claim,inspected,delta});s.phase="result";render();}
function renderGraph(){const s=state,g=s.g,phase=s.placed.every(x=>x===g.pieces)?"move":"place",p=s.turn;
 const lines=g.edges.map(([i,j])=>`<line x1="${g.nodes[i].x}" y1="${g.nodes[i].y}" x2="${g.nodes[j].x}" y2="${g.nodes[j].y}" stroke="#719795" stroke-width=".6"/>`).join("");
 const claims=g.lines.map((l,i)=>s.claimed.has(i)?`<polyline points="${l.map(j=>g.nodes[j].x+","+g.nodes[j].y).join(" ")}" stroke="${s.owner[i]===0?"#56e0bf":"#f3b764"}" stroke-width="1.2" fill="none" opacity=".8"/>`:"").join("");
 app.innerHTML=`<section class="panel controls"><div><label>Tahta topolojisi</label><select id="graph-kind">${[["two","2 kare halka"],["three","3 kare halka"],["four","4 kare halka"],["hex","3 altıgen halka"],["grid","4×4 kafes"]].map(([k,v])=>`<option value="${k}" ${k===s.kind?"selected":""}>${v}</option>`).join("")}</select></div><div class="actions">${btn("Yeni karşılaşma","reset","primary")}</div></section><section class="panel"><div class="scoreboard">${s.points.map((v,i)=>`<div><span><i class="chip ${i?"light":"dark"}">${i?"●":"◆"}</i> ${pname(i)}</span><strong>${v}</strong><small>${s.placed[i]} / ${g.pieces} taş</small></div>`).join("")}</div><div class="statusline"><span class="pill">${g.nodes.length} düğüm · ${g.lines.length} hat</span><strong>${s.done?"Oyun bitti":pname(p)+" · "+(phase==="place"?"Yerleştir":"Hareket")}</strong></div>
 <div class="graph" role="group" aria-label="Bağlantı tahtası"><svg viewBox="0 0 100 100" aria-hidden="true">${lines}${claims}</svg>${g.nodes.map((n,i)=>{let owner=s.board[i],allowed=!s.done&&(phase==="place"?owner<0:(owner===p||s.selected>=0&&owner<0&&g.adj[s.selected].includes(i)));return `<button class="node ${owner===0?"p0":owner===1?"p1":""} ${s.selected===i?"marked":""}" style="--x:${n.x}%;--y:${n.y}%" data-action="node:${i}" aria-label="Düğüm ${i+1} ${owner<0?"boş":pname(owner)}" ${allowed?"":"disabled"}>${owner===0?"◆":owner===1?"●":"·"}</button>`}).join("")}</div><div class="notice ${s.done?"success":""}" role="status">${esc(s.msg)}</div><p class="small">Hareket aşaması: ${s.moves} / 20 tur · Kullanılmamış hat: ${g.lines.length-s.claimed.size}</p><div class="actions">${btn("Pas","pass","",s.done||phase!=="move"||hasMove(s))}</div></section><section class="panel compact"><h2>Hedef</h2><p>Önce taşları yerleştir; sonra bağlı boş düğüme taşı. Üç taş düz bir hat oluşturursa o hat bir defa puan verir. Taş alınmaz; aynı hat tekrar puan vermez. 20 hareket turu, tüm hatlar veya iki ardışık zorunlu pas sonunda en yüksek puan kazanır. Bu yeni kural modeli, geleneksel dokuz taşın kopyası değildir.</p></section>`;
}
function hasMove(s){return s.board.some((v,i)=>v===s.turn&&s.g.adj[i].some(j=>s.board[j]<0));}
function graphEnd(s){s.done=true;saved.matches.graph=(saved.matches.graph||0)+1;save();s.msg=s.points[0]===s.points[1]?"Berabere!":pname(s.points[0]>s.points[1]?0:1)+" kazandı.";}
function afterNode(s,moving){const p=s.turn,got=C.newLineClaims(s.g,s.board,p,s.claimed);for(const k of got){s.claimed.add(k);s.owner[k]=p;s.points[p]++;}s.passes=0;s.selected=-1;if(moving)s.moves++;s.turn=1-p;s.msg=got.length?pname(p)+" "+got.length+" yeni hat kurdu!":pname(s.turn)+" sırası.";
 if(s.moves>=20||s.claimed.size===s.g.lines.length)graphEnd(s);else if(s.placed.every(x=>x===s.g.pieces)&&!hasMove(s))s.msg=pname(s.turn)+" için yasal hareket yok: pas geç.";render();}
function node(i){const s=state,p=s.turn;if(s.done)return;const moving=s.placed.every(x=>x===s.g.pieces);if(!moving){if(s.board[i]!==-1||s.placed[p]>=s.g.pieces)return;s.board[i]=p;s.placed[p]++;afterNode(s,false);return;}
 if(s.board[i]===p){s.selected=i;s.msg="Bağlı boş düğümlerden birini seç.";render();return;}if(s.selected<0||s.board[i]!==-1||!s.g.adj[s.selected].includes(i))return;s.board[s.selected]=-1;s.board[i]=p;afterNode(s,true);}
app.addEventListener("change",e=>{if(e.target.id==="graph-kind"){reset();}});
document.addEventListener("click",e=>{const b=e.target.closest("button[data-action]");if(!b||b.disabled)return;const [a,v]=b.dataset.action.split(":");if(a==="mode")return switchMode(v);if(a==="stage"){stage=+v;return reset();}if(a==="reset")return reset();if(a==="next"){stage++;return reset();}if(a==="apply"){let val=Number($("seed")?.value);if(Number.isFinite(val)&&val>=1){seed=(Math.floor(val)>>>0)||1;reset();}return;}if(a==="shuffle"){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return reset();}
 if(mode==="extract"){if(a==="remove")return remove(+v);if(a==="scan"){state.scan=true;state.msg="Gizli taşın mevcut rengi açıldı. Dört çıkarma için sıranı planla.";render();}if(a==="hint"){state.assist=true;let h=C.hintExtraction(state.level,state.occ,state.dark);state.hint=h?.[0]??-1;state.msg=h?.length?"Bir sonraki güvenli taş işaretlendi.":"Bu durumdan hedefe ulaşılamıyor; tekrar başla.";render();}}
 if(mode==="route"){if(a==="query")return query(v);if(a==="commit")return commitRoute(+v);if(a==="routehint"){state.assist=true;const best=C.routeSolver(state.worlds,state.l.qs),L=i=>String.fromCharCode(65+i);state.msg=best.type==="route"?`Rota ${L(best.i)} garantili olabilir.`:best.q.type==="reveal"?`${L(best.q.i)} maliyetini öğrenmeyi dene.`:`${L(best.q.i)} ile ${L(best.q.j)} maliyetini karşılaştır.`;render();}}
 if(mode==="bluff"){if(a==="claim-view"&&state.phase==="pass-claim"){state.phase="claim";render();}if(a==="claim"&&state.phase==="claim"){state.claim=+v;state.phase="pass-audit";render();}if(a==="audit-view"&&state.phase==="pass-audit"){state.phase="audit";render();}if(a==="verdict")verdict(v==="1");if(a==="advance"&&state.phase==="result"){if(state.round===7){state.done=true;saved.matches.bluff=(saved.matches.bluff||0)+1;save();render();}else{state.round++;newClaim();render();}}}
 if(mode==="graph"){if(a==="node")return node(+v);if(a==="pass"&&!hasMove(state)&&!state.done){state.selected=-1;state.passes++;state.moves++;state.turn=1-state.turn;state.msg=pname(state.turn)+" sırası.";if(state.passes>=2||state.moves>=20)graphEnd(state);render();}}
});
reset();
})();
