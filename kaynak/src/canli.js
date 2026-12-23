// Canlı iskeletleri ve modelin kendi eklemlerine göre hesaplanan hareketler
import * as THREE from 'three';
const V=THREE.Vector3,Q=THREE.Quaternion,PI=Math.PI;
// [ad, üst, x, y, z, isteğe bağlı] : kutuya oranlı yer (y: 0 zemin, z: ön +)
const bac=(on,arka)=>[['on_kol_l',on,.3,.58,.24],['on_dirsek_l','on_kol_l',.3,.34,.22],['on_bilek_l','on_dirsek_l',.3,.10,.23],['on_pati_l','on_bilek_l',.3,.01,.28],['arka_but_l',arka,.3,.6,-.28],['arka_diz_l','arka_but_l',.3,.4,-.24],['arka_topuk_l','arka_diz_l',.3,.17,-.33],['arka_pati_l','arka_topuk_l',.3,.01,-.28]];
const kanat=(u,z=.12,o)=>[['kanat_1_l',u,.1,.7,z,o],['kanat_2_l','kanat_1_l',.25,.72,z,o],['kanat_3_l','kanat_2_l',.4,.72,z-.04,o],['kanat_uc_l','kanat_3_l',.5,.7,z-.1,o]];
const kuy=(u,n,y,z0,z1)=>Array.from({length:n},(_,i)=>[i===n-1?'kuyruk_uc':'kuyruk_'+(i+1),i?'kuyruk_'+i:u,0,y-.02*i,z0+(z1-z0)*i/(n-1)]);
const S={
 dort:[['Kok',''],['kalca','Kok',0,.72,-.3],...kuy('kalca',4,.7,-.4,-.5),['bel','kalca',0,.74,-.04],['omuz','bel',0,.74,.2],['boyun','omuz',0,.8,.3],['bas','boyun',0,.88,.4],['burun','bas',0,.83,.5],['cene','bas',0,.82,.42,1],['hortum_1','bas',0,.75,.46,1],['hortum_2','hortum_1',0,.5,.49,1],['hortum_3','hortum_2',0,.3,.49,1],['hortum_uc','hortum_3',0,.12,.5,1],['kulak_l','bas',.2,.9,.38,1],['kulak_uc_l','kulak_l',.4,.85,.33,1],...bac('omuz','kalca'),...kanat('omuz',.12,1)],
 kus:[['Kok',''],['govde','Kok',0,.5,-.03],['boyun','govde',0,.68,.2],['bas','boyun',0,.85,.32],['gaga','bas',0,.83,.5],['kuyruk_1','govde',0,.48,-.25],['kuyruk_uc','kuyruk_1',0,.45,-.5],...kanat('govde',.05),['but_l','govde',.08,.35,-.02],['bilek_l','but_l',.08,.16,-.04],['pence_l','bilek_l',.08,.01,.05]],
 dino:[['Kok',''],['kalca','Kok',0,.6,-.06],...kuy('kalca',5,.58,-.16,-.5),['gogus','kalca',0,.68,.12],['boyun','gogus',0,.78,.24],['bas','boyun',0,.88,.34],['burun','bas',0,.86,.5],['cene','bas',0,.82,.34,1],['kol_l','gogus',.18,.6,.2],['dirsek_l','kol_l',.2,.52,.22],['el_l','dirsek_l',.2,.46,.28],['but_l','kalca',.25,.56,-.04],['diz_l','but_l',.25,.36,.05],['topuk_l','diz_l',.25,.15,-.07],['ayak_l','topuk_l',.25,.01,.06]],
 balik:[['Kok',''],['govde','Kok',0,.5,.12],['bas','govde',0,.5,.3],['burun','bas',0,.5,.5],['cene','bas',0,.4,.32,1],...kuy('govde',5,.5,-.06,-.5).map(a=>(a[3]=.5,a)),['yuzgec_l','govde',.2,.42,.18],['yuzgec_uc_l','yuzgec_l',.5,.35,.08]],
 yilan:[['Kok',''],...Array.from({length:14},(_,i)=>['s'+(i+1),i?'s'+i:'Kok',0,.5,.42-.92*i/13]),['bas','s1',0,.5,.45],['burun','bas',0,.5,.5]],
 orumcek:[['Kok',''],['govde','Kok',0,.5,.08],['karin','govde',0,.55,-.12],['karin_uc','karin',0,.55,-.45],['bas','govde',0,.5,.25],['bas_uc','bas',0,.48,.34],...[1,2,3,4].flatMap(i=>{const z=[.3,.1,-.1,-.3][i-1];return[[`b${i}_1_l`,'govde',.1,.5,.08+z*.3],[`b${i}_2_l`,`b${i}_1_l`,.28,.8,z],[`b${i}_3_l`,`b${i}_2_l`,.42,.45,z*1.35],[`b${i}_uc_l`,`b${i}_3_l`,.5,.0,z*1.6]]})]};
const T_={};
export const CR=Object.keys(S);
export function sablon(r,var_){const k=r+(var_?[...var_].sort().join():'');if(T_[k])return T_[k];const l=[];for(const[n,p,x=0,y=0,z=0,o]of S[r]){if(o&&!(var_?.has(n)))continue;if(p&&!l.some(a=>a[0]===p))continue;l.push([n,p,x,y,z])}for(const a of[...l])if(/_l$/.test(a[0]))l.push([a[0].slice(0,-1)+'r',/_l$/.test(a[1])?a[1].slice(0,-1)+'r':a[1],-a[2],a[3],a[4]]);const names=l.map(a=>a[0]);return T_[k]={names,par:l.map(a=>names.indexOf(a[1])),pos:l.map(a=>new V(a[2],a[3],a[4])),rot:l.map(()=>new Q())}}
// adım: basış boyunca geri gider, kalkışta öne döner. döner: [kalça açısı (+geri), bükülme 0..1]
const adim=(f,d)=>{f=((f%1)+1)%1;if(f<d)return[-1+2*f/d,0];const s=(f-d)/(1-d);return[Math.cos(PI*s),Math.sin(PI*s)]};
const sn=(t,f=0)=>Math.sin(2*PI*(t+f));
const dortB=(K,t,A,F,d,fz)=>{const o={};for(const[on,s,p]of[[1,'l',fz[0]],[1,'r',fz[1]],[0,'l',fz[2]],[0,'r',fz[3]]]){const[h,b]=adim(t+p,d);if(on){o['on_kol_'+s]=[A*h-F*.25*b,0,0];o['on_dirsek_'+s]=[-F*.45*b,0,0];o['on_bilek_'+s]=[F*1.25*b,0,0]}else{o['arka_but_'+s]=[A*h-F*.5*b,0,0];o['arka_diz_'+s]=[F*1.05*b,0,0];o['arka_topuk_'+s]=[-F*.65*b,0,0]}}return o};
const kuyS=(o,t,a,f=1,n=5)=>{for(let i=1;i<=n;i++)o['kuyruk_'+i]=[0,a*sn(t*f,-i*.11),0];return o};
const hort=(o,t,a,b=0)=>{for(let i=1;i<=3;i++)o['hortum_'+i]=[a*sn(t,-i*.12)+b,a*.5*sn(t,.3-i*.1),0];return o};
const cift=(o,n,e)=>{o[n+'_l']=e;o[n+'_r']=[e[0],-e[1],-e[2]];return o};
// klip: [süre, döngü, f(t 0..1, H boy) -> {kemik:[rx,ry,rz]}, kök oynaması]
const C={
 dort:{Bekleme:[4,1,t=>cift(hort(kuyS({bel:[.012*sn(t*2),0,0],boyun:[.04*sn(t),.05*sn(t,.2),0],bas:[.03*sn(t,.3),.06*sn(t,.1),0]},t,.22),t,.10),'kulak',[0,.18*Math.max(0,sn(t*2)),0])],
  Yürüme:[1.6,1,t=>({...cift(hort(kuyS({kalca:[0,.03*sn(t),.025*sn(t)],omuz:[0,-.03*sn(t),0],boyun:[.045*sn(t*2),0,0],bas:[-.03*sn(t*2,.1),0,0]},t,.14),t,.12),'kulak',[0,.12*sn(t),0]),...dortB(0,t,.30,.5,.64,[.75,.25,.5,0])}),t=>.006*sn(t*2)],
  Koşu:[.75,1,t=>({...cift(hort(kuyS({boyun:[.05*sn(t*2),0,0],bas:[-.03*sn(t*2),0,0]},t,.16),t,.16),'kulak',[0,.2,0]),...dortB(0,t,.42,.85,.48,[0,.5,.5,0])}),t=>.018*sn(t*2)],
  Dörtnala:[.6,1,t=>({...hort(kuyS({kalca:[.10*sn(t),0,0],bel:[-.13*sn(t),0,0],omuz:[-.08*sn(t,.1),0,0],boyun:[.12*sn(t,.15),0,0],bas:[-.08*sn(t,.15),0,0]},t,.08),t,.18),...dortB(0,t,.62,1.0,.36,[.52,.62,.0,.1])}),t=>.03*sn(t,.2)],
  Otlama:[4,1,t=>{const k=Math.min(1,Math.max(0,1.25-1.6*Math.abs(t*2-1)));return hort(kuyS({omuz:[.10*k,0,0],boyun:[.55*k,0,0],bas:[.35*k+.06*k*sn(t*6),0,0]},t,.2,2),t,.06,-.12*k)}],
  Kükreme:[2.4,0,t=>{const k=Math.sin(PI*Math.min(1,t*1.15));return{boyun:[-.35*k,0,0],bas:[-.22*k,.03*k*sn(t*9),0],cene:[.5*k,0,0],hortum_1:[-.7*k,0,0],hortum_2:[-.6*k,0,0],hortum_3:[-.45*k,0,0],omuz:[-.06*k,0,0]}}],
  Uçma:[.9,1,t=>({...cift(cift(cift(kuyS({boyun:[.05*sn(t),0,0]},t,.1),'kanat_1',[0,0,.62*sn(t)]),'kanat_2',[0,0,.42*sn(t,-.12)]),'kanat_3',[0,0,.35*sn(t,-.22)]),on_kol_l:[.5,0,0],on_kol_r:[.5,0,0],on_dirsek_l:[-.7,0,0],on_dirsek_r:[-.7,0,0],arka_but_l:[.55,0,0],arka_but_r:[.55,0,0]}),t=>.25-.05*sn(t)]},
 kus:{Bekleme:[3.2,1,t=>({govde:[.02*sn(t*2),0,0],boyun:[.05*sn(t),.12*sn(t,.2),0],bas:[0,.25*Math.sign(sn(t))*Math.min(1,Math.abs(sn(t))*4),0],kuyruk_1:[.08*sn(t*2),0,0]})],
  'Kanat çırpma':[.7,1,t=>cift(cift(cift({govde:[-.05*sn(t),0,0],kuyruk_1:[.12*sn(t,.2),0,0],but_l:[.9,0,0],but_r:[.9,0,0],bilek_l:[-.7,0,0],bilek_r:[-.7,0,0]},'kanat_1',[0,0,.72*sn(t)]),'kanat_2',[0,0,.45*sn(t,-.12)]),'kanat_3',[0,0,.4*sn(t,-.22)]),t=>.35-.06*sn(t)],
  Süzülme:[4,1,t=>cift(cift({govde:[0,0,.10*sn(t)],kuyruk_1:[.05*sn(t),0,.12*sn(t)],but_l:[.9,0,0],but_r:[.9,0,0],bilek_l:[-.7,0,0],bilek_r:[-.7,0,0]},'kanat_1',[0,0,.10+.03*sn(t*2)]),'kanat_3',[0,0,.12+.05*sn(t*2)]),()=>.35],
  Yürüme:[1,1,t=>{const o={boyun:[.12*sn(t*2),0,0],bas:[-.12*sn(t*2),0,0]};for(const[s,p]of[['l',0],['r',.5]]){const[h,b]=adim(t+p,.6);o['but_'+s]=[.35*h-.35*b,0,0];o['bilek_'+s]=[.9*b-.15*h,0,0]}return o}],
  Gagalama:[1.8,1,t=>{const k=Math.pow(Math.max(0,sn(t)),1.5);return{govde:[.35*k,0,0],boyun:[.6*k,0,0],bas:[.35*k,0,0],but_l:[-.35*k,0,0],but_r:[-.35*k,0,0]}}]},
 dino:{Bekleme:[3.6,1,t=>kuyS({gogus:[.02*sn(t*2),0,0],boyun:[.04*sn(t),.08*sn(t,.2),0],bas:[0,.08*sn(t),0],kol_l:[.08*sn(t*2),0,0],kol_r:[.08*sn(t*2),0,0]},t,.10)],
  Yürüme:[1.4,1,t=>{const o=kuyS({kalca:[0,.05*sn(t),.03*sn(t)],gogus:[.03*sn(t*2),-.05*sn(t),0],boyun:[-.03*sn(t*2),0,0]},t,.12);for(const[s,p]of[['l',0],['r',.5]]){const[h,b]=adim(t+p,.6);o['but_'+s]=[.38*h-.42*b,0,0];o['diz_'+s]=[.75*b,0,0];o['topuk_'+s]=[-.35*b-.12*h,0,0]}return o},t=>.008*sn(t*2)],
  Koşu:[.7,1,t=>{const o=kuyS({kalca:[.08,.06*sn(t),0],gogus:[.04*sn(t*2),-.06*sn(t),0],boyun:[-.08+.04*sn(t*2),0,0]},t,.1);for(const[s,p]of[['l',0],['r',.5]]){const[h,b]=adim(t+p,.42);o['but_'+s]=[.62*h-.5*b,0,0];o['diz_'+s]=[1.1*b,0,0];o['topuk_'+s]=[-.5*b-.15*h,0,0]}return o},t=>.02*sn(t*2)],
  Kükreme:[2.6,0,t=>{const k=Math.sin(PI*Math.min(1,t*1.1));return kuyS({gogus:[-.12*k,0,0],boyun:[-.25*k,0,0],bas:[-.1*k,.04*k*sn(t*10),0],cene:[.6*k,0,0]},t,.15*k)}],
  Isırma:[1.1,0,t=>{const a=Math.sin(PI*Math.min(1,t*2)),b=t>.35?Math.sin(PI*Math.min(1,(t-.35)*1.6)):0;return{gogus:[-.12*a+.22*b,0,0],boyun:[-.2*a+.3*b,0,0],cene:[.55*a*(t<.55?1:0),0,0]}}]},
 balik:{Yüzme:[1.4,1,t=>cift(kuyY({bas:[0,.06*sn(t,.2),0],govde:[0,-.05*sn(t),0]},t,.2,1),'yuzgec',[.12*sn(t),0,.12*sn(t,.25)])],
  'Hızlı yüzme':[.6,1,t=>cift(kuyY({bas:[0,.09*sn(t,.2),0],govde:[0,-.08*sn(t),0]},t,.3,1),'yuzgec',[.1,.35,0])],
  'Dalgalı yüzme':[2.2,1,t=>cift(kuyY({bas:[-.05*sn(t,.2),0,0],govde:[.04*sn(t),0,0]},t,.18,0),'yuzgec',[0,0,.22*sn(t,.3)])],
  Isırma:[1,0,t=>{const k=Math.sin(PI*t);return kuyY({bas:[-.22*k,0,0],cene:[.55*k,0,0]},t,.1*k,1)}]},
 yilan:{'Kobra duruşu':[3.6,1,t=>{const o={bas:[.85+.04*sn(t*2),.3*sn(t),0]};for(let i=1;i<=14;i++)o['s'+i]=[i===1?-.95:i===2?-.1:i<=5?.35:0,i<=3?.1*sn(t,-i*.08):.24*Math.sin(i*.9),0];return o}],
  'Kıvrılıp uyuma':[5,1,t=>{const o={bas:[.04*sn(t),.5,0]};for(let i=1;i<=14;i++)o['s'+i]=[.012*sn(t,-i*.05),.5,0];return o}],
  'Avını sarma':[2.6,1,t=>{const k=.5-.5*Math.cos(2*PI*t),o={bas:[-.1*k,.2,0]};for(let i=1;i<=14;i++)o['s'+i]=[0,.3+.26*k,.05*sn(t,-i*.1)];return o}],
  'Akordeon sürünme':[2.4,1,t=>{const o={bas:[0,-.1*sn(t),0]};for(let i=1;i<=14;i++){const k=.5+.5*sn(t,-i*.045);o['s'+i]=[0,(i%4<2?1:-1)*(.12+.5*k),0]}return o}],
  'Geri çekilme':[1.8,0,t=>{const k=Math.sin(PI*Math.min(1,t*1.1)),o={bas:[-.15*k,.1*sn(t*3)*k,0]};for(let i=1;i<=14;i++)o['s'+i]=[i===1?-.3*k:0,(i%2?1:-1)*.42*k*(i<8?1:.4)+.16*Math.sin(i*.9)*(1-k),0];return o}],
  'Hızlı sürünme':[1,1,t=>{const o={bas:[-.05,-.22*sn(t,.1),0]};for(let i=1;i<=14;i++)o['s'+i]=[0,.42*sn(t,-i*.15),0];return o}],
  'Yandan sürünme':[1.8,1,t=>{const o={bas:[0,-.12*sn(t,.1),0]};for(let i=1;i<=14;i++)o['s'+i]=[.05*sn(t,-i*.13+.25),.38*sn(t,-i*.13),0];return o}],
  Dikilme:[3.2,1,t=>{const k=.5-.5*Math.cos(2*PI*t),o={bas:[.72*k,.22*sn(t*2)*k,0]};for(let i=1;i<=14;i++)o['s'+i]=[i===1?-.42*k:i<=4?.14*k:0,.2*Math.sin(i*.9),0];return o}],
  Kıvrılma:[4,0,t=>{const k=Math.sin(PI*Math.min(1,t)),o={bas:[-.1*k,.3*k,0]};for(let i=1;i<=14;i++)o['s'+i]=[0,.2*Math.sin(i*.9)*(1-k)+.46*k,0];return o}],
  'Tıslama':[1.6,0,t=>{const k=Math.sin(PI*t),o={bas:[-.22*k+.04*sn(t*9)*k,.05*sn(t*7)*k,0]};for(let i=1;i<=14;i++)o['s'+i]=[i<3?-.12*k:0,.18*Math.sin(i*.9),0];return o}],
  Sürünme:[2,1,t=>{const o={bas:[0,-.18*sn(t,.1),0]};for(let i=1;i<=14;i++)o['s'+i]=[0,.34*sn(t,-i*.13),0];return o}],
  Bekleme:[4,1,t=>{const o={bas:[.05*sn(t),.15*sn(t,.2),0]};for(let i=1;i<=14;i++)o['s'+i]=[0,.20*Math.sin(i*.9)+.03*sn(t,-i*.08),0];return o}],
  Saldırı:[1.4,0,t=>{const k=Math.sin(PI*Math.min(1,t*1.4)),o={bas:[.3*k,0,0]};for(let i=1;i<=14;i++)o['s'+i]=[i===1?-.75*k:i<5?.25*k:0,.16*Math.sin(i*.9)*(1+.8*k),0];return o}]},
 orumcek:{Bekleme:[3,1,t=>{const o={karin:[.05*sn(t*2),0,0]};for(let i=1;i<=4;i++)cift(o,`b${i}_2`,[0,0,.03*sn(t*2,i*.1)]);return o}],
  Yürüme:[.8,1,t=>{const o={karin:[.04*sn(t*2),0,0]};for(let i=1;i<=4;i++)for(const[s,g]of[['l',1],['r',-1]]){const f=t+((i+(g>0?0:1))%2)*.5,h=sn(f),k=Math.max(0,Math.cos(2*PI*f));o[`b${i}_1_${s}`]=[0,g*.32*-h,g*.30*k];o[`b${i}_3_${s}`]=[0,0,g*-.12*k]}return o}],
  Saldırı:[1.2,0,t=>{const k=Math.sin(PI*t),o={govde:[-.35*k,0,0]};for(const i of[1,2])cift(o,`b${i}_1`,[0,.25*k,.65*k]);return o}]}};
function kuyY(o,t,a,yan){for(let i=1;i<=4;i++){const v=a*(.55+i*.18)*sn(t,-i*.13);o['kuyruk_'+i]=yan?[0,v,0]:[v,0,0]}return o}
export const klipAdlari=(r,ad)=>{const s=new Set(ad||[]);return Object.keys(C[r]).filter(k=>k!=='Uçma'||s.has('kanat_1_l'))};
// fotoğraftaki duruş adımın ortasında olabilir: yürüyüş, bacakların doğal duruşu çevresinde salınır
const NTR={dort:{on_kol:['on_dirsek',0,-1,-.12],on_dirsek:['on_bilek',0,-1,.06],on_bilek:['on_pati',0,-1,.55],arka_but:['arka_diz',0,-1,.28],arka_diz:['arka_topuk',0,-1,-.5],arka_topuk:['arka_pati',0,-1,.3]},dino:{but:['diz',0,-1,.35],diz:['topuk',0,-1,-.62],topuk:['ayak',0,-1,.75]},kus:{but:['bilek',0,-1,-.1],bilek:['pence',0,-1,.35]}};
const YURU=/^(Yürüme|Koşu|Dörtnala|Kanat çırpma|Süzülme|Uçma|Gagalama)$/,YER={dort:['on_pati_l','on_pati_r','arka_pati_l','arka_pati_r'],dino:['ayak_l','ayak_r'],kus:['pence_l','pence_r']};
function notr(r,by){const N=new Map(),t=NTR[r];if(!t)return N;const w=b=>b.userData.rp||=b.getWorldPosition(new V());for(const s of'lr')for(const n in t){const a=by.get(n+'_'+s),b=by.get(t[n][0]+'_'+s);if(!a||!b)continue;const d=w(b).clone().sub(w(a));if(d.length()<1e-5)continue;d.normalize();const h=new V(d.x*.4,t[n][2],t[n][3]).normalize(),q=new Q().setFromUnitVectors(d,d.clone().lerp(h,.82).normalize());N.set(a.name,q)}return N}
export function canliKlip(r,ad,bones){const[D,dg,f,kf]=C[r][ad],n=dg?33:33,by=new Map(bones.map(b=>[b.name,b])),kok=bones[0],E=new THREE.Euler();bones.forEach(b=>{b.userData.rq||=b.getWorldQuaternion(new Q())});const H=Math.max(...bones.map(b=>b.userData.restY||0));const NT=YURU.test(ad)?notr(r,by):new Map();const tm=[],K=new Map(),kp=[];for(let i=0;i<n;i++){const t=i/(n-1);tm.push(t*D);const o=f(t);for(const b in o)if(by.has(b)){if(!K.has(b))K.set(b,new Float32Array(n*4).fill(NaN));K.get(b).set(new Q().setFromEuler(E.set(...o[b],'YXZ')).toArray(),i*4)}if(kf)kp.push(0,H*kf(t),0)}
  const tr=[];for(const[b,v]of K){const x=by.get(b),pw=x.parent?.isBone?x.parent.userData.rq:new Q(),ip=pw.clone().invert(),q=new Q(),q0=x.userData.restQ||x.quaternion;for(let i=0;i<n;i++){if(Number.isNaN(v[i*4]))q.identity();else q.fromArray(v,i*4);const nq=NT.get(b);if(nq){q.multiply(nq);const u=NT.get(x.parent.name);if(u)q.premultiply(u.clone().invert())}ip.clone().multiply(q).multiply(pw).multiply(q0).toArray(v,i*4)}tr.push(new THREE.QuaternionKeyframeTrack(b+'.quaternion',tm,v))}
  if(NT.size)for(const b of NT.keys())if(!K.has(b)){const x=by.get(b),pw=x.parent.userData.rq,q=NT.get(b).clone(),u=NT.get(x.parent.name);if(u)q.premultiply(u.clone().invert());const d=pw.clone().invert().multiply(q).multiply(pw).multiply(x.userData.restQ||x.quaternion).toArray();tr.push(new THREE.QuaternionKeyframeTrack(b+'.quaternion',[0,D],[...d,...d]))}
  // ayak yere değsin: her karede en alçak ayağı zemine indir
  if(YER[r]&&/^(Yürüme|Koşu|Dörtnala)$/.test(ad)){const uc=YER[r].map(n=>by.get(n)).filter(Boolean),z0=Math.min(...uc.map(b=>(b.userData.rp||=b.getWorldPosition(new V())).y)),w=new V(),sak=bones.map(b=>b.quaternion.clone());const e=[];for(let i=0;i<n;i++){for(const t of tr){const b=by.get(t.name.slice(0,-11)),k=t.times.length>2?i:0;b.quaternion.fromArray(t.values,k*4)}kok.updateMatrixWorld(true);e.push(z0-Math.min(...uc.map(b=>b.getWorldPosition(w).y)))}bones.forEach((b,i)=>b.quaternion.copy(sak[i]));kok.updateMatrixWorld(true);if(!kp.length)for(let i=0;i<n;i++)kp.push(0,0,0);const hv=ad==='Yürüme'?.15:.5;for(let i=0;i<n;i++)kp[i*3+1]=Math.max(0,kp[i*3+1])*hv+(e[(i+n-2)%(n-1)]+2*e[i]+e[(i+1)%(n-1)])/4;kp[(n-1)*3+1]=kp[1]}
  if(kp.length){const r0=kok.userData.rest||kok.position;for(let i=0;i<kp.length;i+=3){kp[i]+=r0.x;kp[i+1]+=r0.y;kp[i+2]+=r0.z}tr.push(new THREE.VectorKeyframeTrack(kok.name+'.position',tm,kp))}
  const c=new THREE.AnimationClip(ad,D,tr);c.userData={tr:ad,tek:!dg};return c}
