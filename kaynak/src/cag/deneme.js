// geliştirme sayfası: sahneyi kurar, dışarıdan kamera ve kare istenir
import * as THREE from 'three';import{Sahne}from'./sahne.js';import*as C from'./canli.js';import{dinoTur,DINO}from'./dinolar.js';window.dinoTur=dinoTur;window.DINO=DINO;window.THREE=THREE;window.C=C;
const q=new URLSearchParams(location.search);const c=document.createElement('canvas');document.body.append(c);c.style.cssText='position:fixed;inset:0;width:100%;height:100%';
const s=window.S=new Sahne(c,{boy:+q.get('boy')||512,kalite:q.get('k')||'yuksek',sec:q.get('sec')?q.get('sec').split(','):null});await s.yukle(q.get('d')||'g1',q.get('h')||'cisenti');window.hazir=1;
// hareket levhası: bir canlı düz zeminde yürür, yandan kareler
window.yuru=async(ad,o,v,x0,z0,yon,n,ara,kam)=>{const k=await C.kalip(ad),a=new C.Canli(k,s.A,o);s.S.add(a.g);a.koy(x0,z0,yon);a.hv=a.v=v;a.hyon=yon;for(let i=0;i<40;i++)a.guncel(1/30);window.hayvan=a;return a};

// dışa aktarım: düz zeminde her eylemin kemik kareleri (kök hareketsiz)
window.klipler=async(ad,o)=>{const k=await C.kalip(ad);C.uydur(o,k);const A={y:()=>0,suY:()=>-50,n:(x,z,v)=>v.set(0,1,0)},fps=30,out={},kaydet=(a,F)=>{F.push({q:a.b.map(b=>b.quaternion.toArray()),p:a.b[k.ix.Kalca].position.toArray().map((v,i)=>v+(i===1?a.y/a.olc:0))})};
 const yeni=()=>{const a=new C.Canli(k,A,{...o,olcek:1});a.koy(0,0,0);return a},kapa=(F,n)=>{const m=F.length;for(let i=0;i<n;i++){const w=(i+1)/n,s=w*w*(3-2*w),f=F[m-n+i],g=F[0];f.q=f.q.map((q,j)=>new THREE.Quaternion(...q).slerp(new THREE.Quaternion(...g.q[j]),s).toArray());f.p=f.p.map((v,j)=>v+(g.p[j]-v)*s)}};
 {const a=yeni();a.r=()=>.5;const F=[];for(let i=0;i<60;i++)a.guncel(1/fps);const n=Math.round(6.2832/(1.5/Math.sqrt(a.H+.2))*fps);a.T=0;for(let i=0;i<=n;i++){kaydet(a,F);a.guncel(1/fps)}kapa(F,12);out.Bekle=F}
 for(const[ad2,v]of[['Yuru',o.yur],['Kos',o.kos]]){const a=yeni();a.dongu=1;a.T=0;a.v=a.hv=v;for(let i=0;i<30;i++)a.guncel(1/60);const f0=a.faz;a.guncel(1e-4);const f=(a.faz-f0+1)%1/1e-4,per=1/f,n=Math.max(12,Math.round(per*fps)),dt=per/n;for(let i=0;i<n*5;i++)a.guncel(dt);const F=[];for(let i=0;i<=n;i++){kaydet(a,F);a.guncel(dt)}kapa(F,3);F.per=per;out[ad2]=F;out[ad2+'_sn']=per}
 const E={Ye:o.bes==='et'?'ye':'otla',Ic:'ic',Saldir:o.bes==='ot'?(o.iki?'pence':'kuyruk'):'saldir',Tehdit:'tehdit',Savun:'kuyruk',Yaralan:'yara',Ol:'ol',Dinlen:'din'};if(o.bes!=='et'&&o.yaprak)E.YaprakYe='yaprak';if(o.bes==='hep')E.EtYe='ye';if(o.bes==='ot')E.Isir='saldir';
 for(const[ad2,e]of Object.entries(E)){const a=yeni(),d=C.EYLEM[e],K=Math.pow(a.H+.1,.32);a.dongu=1;a.T=0;a.eylem(e);const F=[];if(d.dongu){const n=Math.round(d.dongu*K*fps*(e==='ye'?2:1));for(let i=0;i<n/(e==='ye'?2:1);i++)a.guncel(1/fps);for(let i=0;i<=n;i++){kaydet(a,F);a.guncel(1/fps)}kapa(F,10)}else{const n=Math.round((d.sur+(d.kal?.5:.45))*K*fps);for(let i=0;i<=n;i++){kaydet(a,F);a.guncel(1/fps)}if(!d.kal)kapa(F,8)}out[ad2]=F}
 return{out,kem:k.kem.map(x=>x.ad)}};
