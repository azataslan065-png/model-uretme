// Hazır hayvanlarda ağız: modellerde çene kemiği yoktu, "kükreme/otlama" sırasında ağız hiç açılmıyordu.
// Her model için ağız çizgisi elle işaretlendi (agiz-tablo.js). Burada çene kemiği eklenir, çizginin altındaki yüz
// köşeleri çeneye bağlanır; ağzı kapalı modellenmiş olanlarda yüzey çizgi boyunca kesilip ağız içi eklenir.
import * as THREE from 'three';import {AGIZ} from './agiz-tablo.js';
const V=THREE.Vector3,ya=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const UST=/^(bas|burun|cene|boyun_2|boyun)$/,USTB=/^(bas|burun|cene|govde)$/;
export function agizKur(g){const s=AGIZ[g.userData.hazir],sk=g.userData.skeleton;if(!s||!sk)return 0;const eski=sk.bones,ix=n=>eski.findIndex(b=>b.name===n),h=ix('bas');if(h<0||ix('cene')>=0)return 0;
 const M=[];g.traverse(m=>{if(m.isSkinnedMesh)M.push(m)});g.updateMatrixWorld(true);
 const kutu=new THREE.Box3().setFromObject(g,true),H=kutu.max.y-kutu.min.y,mz=(kutu.min.z+kutu.max.z)/2,[kz,ky,tz,ty,cy,acik]=s,
  K={z:mz+kz*H,y:kutu.min.y+ky*H},T={z:mz+tz*H,y:kutu.min.y+ty*H},alt=kutu.min.y+cy*H,L=Math.hypot(T.z-K.z,T.y-K.y),dz=(T.z-K.z)/L,dy=(T.y-K.y)/L,
  cx=eski[h].getWorldPosition(new V()).x,ileri=p=>(p.z-K.z)*dz+(p.y-K.y)*dy,ust=p=>(p.y-K.y)*dz-(p.z-K.z)*dy,
  bolge=p=>{const a=ileri(p);return a>-L*.15&&a<L*1.6&&p.y>alt-L*.25&&Math.abs(p.x-cx)<L*1.1&&ust(p)>-(K.y-alt)*2.2-L*.2};
 /*yeni çene kemiği: menteşe ağız köşesinde*/const bas=eski[h],c=new THREE.Bone();c.name='cene';bas.add(c);c.position.copy(bas.worldToLocal(new V(cx,K.y,K.z)));c.userData.rest=c.position.clone();c.userData.restQ=c.quaternion.clone();c.userData.restY=K.y;c.userData.oran=acik?.55:.8;c.updateMatrixWorld(true);
 const B=[...eski,c],ci=B.length-1,ust_=new Set(B.map((b,i)=>(g.userData.rig==='balik'?USTB:UST).test(b.name)?i:-1));let say=0;const ic=[];
 for(const m of M){const geo=m.geometry,ad=Object.keys(geo.attributes),Z=ad.map(k=>geo.attributes[k].itemSize),D=ad.map((k,n)=>{const a=geo.attributes[k],o=[];for(let i=0;i<a.count;i++)for(let j=0;j<Z[n];j++)o.push(a.getComponent(i,j));return o});
  const P=D[ad.indexOf('position')],SI=D[ad.indexOf('skinIndex')],SW=D[ad.indexOf('skinWeight')],mw=m.matrixWorld,say0=P.length/3;
  const dunya=i=>new V(P[i*3],P[i*3+1],P[i*3+2]).applyMatrix4(mw);const W=[];for(let i=0;i<say0;i++)W.push(dunya(i));
  const basli=i=>{let w=0;for(let k=0;k<4;k++)if(ust_.has(SI[i*4+k]))w+=SW[i*4+k];return w>.5};
  const idx=geo.index?Array.from(geo.index.array):[...Array(say0).keys()],yeni=[],taraf=new Int8Array(say0*4);/*-1 alt, 1 üst*/const T2=[];const koyT=(i,t)=>{T2[i]=t};
  const kopya=(i,j,t)=>{/*i-j kenarında t oranında yeni köşe*/const n=P.length/3;for(let a=0;a<ad.length;a++){const z=Z[a];if(ad[a]==='skinIndex'||ad[a]==='skinWeight'){const k=t<.5?i:j;for(let q=0;q<z;q++)D[a].push(D[a][k*z+q])}else for(let q=0;q<z;q++)D[a].push(D[a][i*z+q]*(1-t)+D[a][j*z+q]*t)}W.push(W[i].clone().lerp(W[j],t));return n};
  const ikiz=new Map(),es=i=>{/*aynı köşenin alt taraf kopyası*/let n=ikiz.get(i);if(n===undefined){n=kopya(i,i,0);ikiz.set(i,n)}return n};
  const kesik=[];for(let f=0;f<idx.length;f+=3){const t=[idx[f],idx[f+1],idx[f+2]],o=t.map(i=>W[i]),mer=new V().add(o[0]).add(o[1]).add(o[2]).divideScalar(3);
   if(!bolge(mer)||!t.every(basli)){yeni.push(...t);continue}const hh=t.map(i=>ust(W[i]));
   if(!acik&&ileri(mer)>L*.04&&Math.abs(ust(mer))<L*.6&&hh.some(v=>v>0)&&hh.some(v=>v<=0)){/*ağız çizgisinden kes*/const U=[],A=[];for(let k=0;k<3;k++){const i=t[k],j=t[(k+1)%3],a=hh[k],b=hh[(k+1)%3];(a>0?U:A).push(i);if((a>0)!==(b>0)){const q=kopya(i,j,a/(a-b));U.push(q);A.push(es(q));kesik.push([q,ikiz.get(q),mer.x])}}
    for(const u of U)koyT(u,1);for(const a of A)koyT(a,-1);for(const R of[U,A])for(let k=1;k+1<R.length;k++)yeni.push(R[0],R[k],R[k+1]);continue}
   const alt_=ust(mer)<=0;if(!acik&&ileri(mer)>L*.04&&Math.abs(ust(mer))<L*.6){const u=t.map(i=>{if(alt_){const v=ikiz.has(i)?ikiz.get(i):(ust(W[i])>0?es(i):i);koyT(v,-1);return v}koyT(i,1);return i});yeni.push(...u);continue}yeni.push(...t)}
  /*açık ağızda dişler ayrı küçük parçalardır: parça bütünüyle tek tarafa gider, yoksa diş uzayıp incelir*/const tek=new Map();if(acik){const yer=new Map(),kk=[],kok=i=>{while(kk[i]!==i)i=kk[i]=kk[kk[i]];return i};for(let i=0;i<P.length/3;i++){kk[i]=i;const a=Math.round(W[i].x/H*4000)+','+Math.round(W[i].y/H*4000)+','+Math.round(W[i].z/H*4000),j=yer.get(a);if(j===undefined)yer.set(a,i);else kk[kok(i)]=kok(j)}for(let f=0;f<yeni.length;f+=3){const a=kok(yeni[f]);kk[kok(yeni[f+1])]=a;kk[kok(yeni[f+2])]=a}const ad_=new Map();for(let i=0;i<P.length/3;i++){const r=kok(i);let o=ad_.get(r);if(!o)ad_.set(r,o={k:new THREE.Box3(),i:[]});o.k.expandByPoint(W[i]);o.i.push(i)}for(const o of ad_.values())if(o.k.getSize(new V()).length()<L*.45){const c=o.k.getCenter(new V());for(const i of o.i)tek.set(i,c)}}
  /*ağırlıklar*/const N=P.length/3;for(let i=0;i<N;i++){const p=tek.get(i)||W[i];if(!bolge(p)||!basli(i))continue;const u=ust(p),a=ileri(p),t_=T2[i];if(t_===1)continue;if(!t_&&u>(acik?L*.02:0))continue;
    const w=(acik?ya(-L*.12,L*.22,a)*ya(-L*.02,L*.03,-u+L*.01):ya(0,L*.3,a))*ya(alt-L*.25,alt+L*.05,p.y);if(w<.02)continue;say++;
    const e=[0,1,2,3].map(k=>[SI[i*4+k],SW[i*4+k]]).filter(r=>r[1]>0).map(([j,x])=>[j,x*(1-w)]).sort((x,y)=>y[1]-x[1]).slice(0,3);e.push([ci,w]);const sum=e.reduce((x,r)=>x+r[1],0);for(let k=0;k<4;k++){SI[i*4+k]=e[k]?.[0]||0;SW[i*4+k]=e[k]?e[k][1]/sum:0}}
  for(const[q,alt_,]of kesik)ic.push({m,u:W[q].clone(),a:ileri(W[q]),si:[0,1,2,3].map(k=>SI[alt_*4+k]),sw:[0,1,2,3].map(k=>SW[alt_*4+k])});
  const yg=new THREE.BufferGeometry();ad.forEach((k,n)=>{const eskiA=geo.attributes[k],A=k==='skinIndex'?Uint16Array:Float32Array;yg.setAttribute(k,new THREE.BufferAttribute(A.from(D[n]),Z[n]));if(k!=='skinIndex'&&eskiA.normalized&&!(eskiA.array instanceof Float32Array))yg.attributes[k].normalized=false});yg.setIndex(yeni);m.geometry=yg}
 g.updateMatrixWorld(true);const sk2=new THREE.Skeleton(B);for(const m of M)m.bind(sk2,m.bindMatrix);g.userData.skeleton=sk2;if(g.userData.joints)g.userData.joints={...g.userData.joints,cene:new V(cx,K.y,K.z)};
 /*ağız içi: orta düzlemde perde + damak ve dil yüzeyleri (koyu kırmızı)*/if(!acik&&ic.length>3){const P=[],SI=[],SW=[],ustB=[h,0,0,0],bir=[1,0,0,0],kose=(p,si,sw)=>{P.push(p.x,p.y,p.z);SI.push(...si);SW.push(...sw)};
  const altW=a=>{const w=ya(0,L*.3,a);return[[ci,h,0,0],[w,1-w,0,0]]},uzun=Math.max(...ic.map(o=>o.a)),N=10,nok=a=>new V(cx,K.y+dy*a,K.z+dz*a);
  for(let i=0;i<N;i++){const a=uzun*.93*i/N,b=uzun*.93*(i+1)/N,p=nok(a),q=nok(b),[sa,wa]=altW(a),[sb,wb]=altW(b);kose(p,ustB,bir);kose(q,ustB,bir);kose(q,sb,wb);kose(p,ustB,bir);kose(q,sb,wb);kose(p,sa,wa)}
  const S=[...ic].sort((a,b)=>a.a-b.a);for(const yan of[1,-1]){const R=S.filter(o=>(o.u.x-cx)*yan>=0);for(let i=0;i+1<R.length;i++){const o=R[i],r=R[i+1];if(r.a-o.a>L*.4)continue;const ic_=v=>new V(cx+(v.u.x-cx)*.92,v.u.y,v.u.z),a=ic_(o),b=ic_(r),ac=new V(cx,a.y,a.z),bc=new V(cx,b.y,b.z);
     for(const[p,si,sw]of[[a,ustB,bir],[b,ustB,bir],[bc,ustB,bir],[a,ustB,bir],[bc,ustB,bir],[ac,ustB,bir],[a,o.si,o.sw],[bc,...altW(r.a)],[b,r.si,r.sw],[a,o.si,o.sw],[ac,...altW(o.a)],[bc,...altW(r.a)]])kose(p,si,sw)}}
  const yg=new THREE.BufferGeometry();yg.setAttribute('position',new THREE.BufferAttribute(Float32Array.from(P),3));yg.setAttribute('skinIndex',new THREE.BufferAttribute(Uint16Array.from(SI),4));yg.setAttribute('skinWeight',new THREE.BufferAttribute(Float32Array.from(SW),4));yg.computeVertexNormals();
  const agz=new THREE.SkinnedMesh(yg,new THREE.MeshBasicMaterial({name:'agiz_ici',color:0x3d1216,side:THREE.DoubleSide}));agz.name='Ağız içi';agz.frustumCulled=false;g.add(agz);agz.updateMatrixWorld(true);agz.bind(sk2,new THREE.Matrix4())}
 return say}
