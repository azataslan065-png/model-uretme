// Oyunda kullanılabilir sahneler: şehir, şelale, deniz/okyanus, ırmak. Ölçüler metre; zemin y=0.
import * as THREE from 'three';import {V,mix,cl,kutu,rng} from './kit.js';import {sy} from './g_arac.js';import {kayaGeo} from './g_doga.js';
const PI=Math.PI,M=(x,y,z,rx=0,ry=0,rz=0,s=[1,1,1])=>new THREE.Matrix4().compose(V(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz)),V(...s));
const renk=(c,k)=>'#'+new THREE.Color(c).multiplyScalar(k).getHexString();
function tuval(w,h,ciz){const c=document.createElement('canvas');c.width=w;c.height=h;ciz(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.SRGBColorSpace;return t}
// duvar dokusu: 3x3 m karede bir pencere
const duvar=(c,sd)=>tuval(128,128,x=>{const r=rng(sd);x.fillStyle=c;x.fillRect(0,0,128,128);for(let i=0;i<500;i++){x.fillStyle=`rgba(${r()<.5?'0,0,0':'255,255,255'},.05)`;x.fillRect(r()*128,r()*128,3,3)}x.fillStyle=renk(c,.6);x.fillRect(32,30,64,74);x.fillStyle='#2b4258';x.fillRect(37,35,54,64);x.fillStyle='rgba(190,220,255,.35)';x.beginPath();x.moveTo(37,35);x.lineTo(75,35);x.lineTo(37,80);x.fill();x.fillStyle=renk(c,.6);x.fillRect(62,35,4,64);x.fillStyle=renk(c,1.25);x.fillRect(28,104,72,6)});
const suDoku=(c,k,sd,dik)=>tuval(256,256,x=>{const r=rng(sd);x.fillStyle=c;x.fillRect(0,0,256,256);for(let i=0;i<260;i++){const a=r(),L=r.r(12,60);x.strokeStyle=a<k?'rgba(255,255,255,.5)':a<.6?'rgba(255,255,255,.12)':'rgba(0,20,40,.12)';x.lineWidth=r.r(1,3);const px=r()*256,py=r()*256;x.beginPath();x.moveTo(px,py);x.quadraticCurveTo(px+(dik?3:L/2),py+(dik?L/2:-4),px+(dik?0:L),py+(dik?L:0));x.stroke()}});
function kemik(k,ad,p){const i=k.E.length;k.E.push({ad,p:V(...p),ust:0});return i}
function klip(k,ad,sure){return k.K[ad]||={ad,sure,dongu:true,kanal:[]}}
function izgara(nx,nz,f){const g=new THREE.PlaneGeometry(1,1,nx,nz),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++){const a=p.getX(i)+.5,b=.5-p.getY(i);const q=f(a,b);p.setXYZ(i,...q)}g.computeVertexNormals();return g}
// iki yönde yürüyen dalga: x ve z boyunca kemik sıraları
function dalgaKemik(k,K,ad,x0,x1,z0,z1,y,gx,boyx,boyz){const nx=13,nz=13,X=[],Z=[];for(let i=0;i<nx;i++){const x=mix(x0,x1,i/(nx-1)),b=kemik(k,ad+'x'+i,[x,y,(z0+z1)/2]);X.push(b);K.kanal.push({k:b,tip:'kay',yol:[0,gx,0],tur:1,faz:-(x-x0)/boyx*2*PI,eksen:[0,1,0]})}for(let i=0;i<nz;i++){const z=mix(z0,z1,i/(nz-1)),b=kemik(k,ad+'z'+i,[(x0+x1)/2,y,z]);Z.push(b);K.kanal.push({k:b,tip:'kay',yol:[0,gx*.8,0],tur:1,faz:-(z-z0)/boyz*2*PI,eksen:[0,1,0]})}
 const ara=(B,t)=>{const f=cl(t,0,.9999)*(B.length-1),i=Math.floor(f),a=f-i;return[B[i],(1-a)*.5,B[i+1],a*.5]};return(x,_,z)=>[...ara(X,(x-x0)/(x1-x0)),...ara(Z,(z-z0)/(z1-z0))]}
// aşağı/ileri akan köpük parçaları: doğrusal döngü
function akit(k,K,ad,n,sure,yol){for(let i=0;i<n;i++){const faz=i/n,b=kemik(k,ad+i,yol(i,faz));const t=[],v=[],N=24,don=1-faz;const nok=u=>yol(i,(faz+u)%1);const ss=[];for(let j=0;j<=N;j++)ss.push(j/N);ss.push(cl(don-.001,0,1),cl(don,0,1));ss.sort((a,c)=>a-c);for(const u of ss){t.push(u*sure);v.push(...(Math.abs(u-don)<1e-6?yol(i,0):Math.abs(u-don+.001)<1e-6?yol(i,.999):nok(u)))}K.kanal.push({k:b,tip:'iz',z:'position',t,v});yol.ekle(b,i,yol(i,faz))}}
function agac(k,x,y,z,s,tip,yaprak='Yaprak'){k.add('Govde',new THREE.CylinderGeometry(.12*s,.2*s,1.6*s,7),M(x,y+.8*s,z));if(tip==='cam')for(let i=0;i<3;i++)k.add(yaprak,new THREE.ConeGeometry((1.3-i*.3)*s,1.6*s,9),M(x,y+(1.9+i*.8)*s,z),{s:1.5});else for(const[a,b,c,r]of[[0,2.3,0,1.1],[.6,1.9,.2,.7],[-.5,2,-.3,.75],[.1,3,.1,.7]])k.add(yaprak,new THREE.IcosahedronGeometry(r*s,1),M(x+a*s,y+b*s,z+c*s),{s:1.5})}
function kaya(k,x,y,z,b,sd,ad='Kaya'){k.add(ad,kayaGeo(b,.9,sd,.07),M(x,y,z),{s:3})}
const doku=(map,r=.85,x={})=>['doku','#ffffff','#000000',{map,r,...x}];

/* ---------- şehir ---------- */
function sehir(k,p){const r=rng(p.tohum*31+7),n=Math.round(p.blok),B=18,Y=7,A=n*B+(n+1)*Y,h=A/2;
 const def={Asfalt:['mat','#34373c'],Kaldirim:['mat','#a9a7a0'],Cizgi:['mat','#e8e6da'],Cim:['mat',p.yesil],Govde:['mat','#5b4332'],Yaprak:['mat',p.yesil],Direk:['celik','#4a4f55'],Lamba:['isik','#ffe9a8','',{e:.9}],Cati:['mat','#4b4a4d'],Kapi:['mat','#3a2a20'],ArabaCam:['koyucam','#1b2a38'],Lastik:['mat','#141414'],Far:['isik','#fff3c4']};
 k.add('Asfalt',kutu(A,.2,A,0),M(0,.1,0));
 Object.assign(def,{Toprak:['mat','#6e5a44'],Kiremit:['mat','#a8472f'],Vitrin:['koyucam','#24465c'],Tente:['mat','#c2352f'],Tente2:['mat','#1f6f54'],Tente3:['mat','#d99a1f']});
 for(const s of[-1,1]){for(const[w,d,x,z]of[[A+12,3,0,s*(h+1.5)],[3,A+6,s*(h+1.5),0]])k.add('Kaldirim',kutu(w,.28,d,0),M(x,.14,z));for(const[w,d,x,z]of[[A+12,3,0,s*(h+4.5)],[3,A+6,s*(h+4.5),0]])k.add('Cim',kutu(w,.3,d,0),M(x,.15,z));for(let t=-h-3;t<=h+3;t+=4.6){agac(k,t,.3,s*(h+4.5),r.r(.8,1.25),r()<.5?'cam':'genis');agac(k,s*(h+4.5),.3,t,r.r(.8,1.25),r()<.5?'cam':'genis')}}
 k.add('Toprak',kutu(A+12,1.6,A+12,0),M(0,-.8,0),{s:4});
 const duvarlar=[p.duvar,p.duvar2,'#c9b79a','#8f9aa8','#b5654a'].map((c,i)=>duvar(c,i+3));
 let bn=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++){const cx=-h+Y+B/2+i*(B+Y),cz=-h+Y+B/2+j*(B+Y),park=(i*3+j*5+p.tohum)%7===3;
  k.add('Kaldirim',kutu(B+.4,.18,B+.4,0),M(cx,.29,cz));
  if(park){k.add('Cim',kutu(B-3,.06,B-3,0),M(cx,.41,cz));k.add('Kaldirim',kutu(2,.07,B-3,0),M(cx,.42,cz));for(let a=0;a<8;a++)agac(k,cx+(a%2?1:-1)*r.r(2.5,6),.4,cz-6+Math.floor(a/2)*4,r.r(.8,1.15),'genis');continue}
  for(const[dx,dz]of[[-1,-1],[1,-1],[-1,1],[1,1]]){const w=r.r(6,7.4),d=r.r(6,7.4),kat=r()<.22?2:Math.max(2,Math.round(r.r(.45,1)*p.kat*(Math.hypot(cx,cz)<B?1.5:1))),yk=kat*3,x=cx+dx*4.1,z=cz+dz*4.1,ad='Bina_'+(++bn),W=Math.round(w/3)*3,D=Math.round(d/3)*3;
   def[ad]=doku(duvarlar[(bn*3+i)%duvarlar.length]);const g=kutu(W,yk,D,0),gp=g.attributes.position,uv=g.attributes.uv;for(let q=0;q<gp.count;q++){const f=Math.floor(q/4),gen=f<2?D:W;uv.setXY(q,uv.getX(q)*gen/3,uv.getY(q)*kat)}
   k.add(ad,g,M(x,.38+yk/2,z),{uv:true});
   if(kat<=2){const cg=new THREE.ConeGeometry(.74,1,4);cg.rotateY(PI/4);k.add('Kiremit',cg.toNonIndexed(),M(x,.38+yk+1.1,z,0,0,0,[W+.5,2.2,D+.5]),{s:2})}
   else{k.add('Cati',kutu(W+.4,.4,D+.4,0),M(x,.38+yk+.2,z));if(bn%3===0)k.add('Cati',new THREE.CylinderGeometry(.9,.9,1.5,10),M(x+r.r(-1,1),.38+yk+1.15,z+r.r(-1,1)));else if(bn%3===1){k.add(ad,kutu(W*.6,3,D*.6,0),M(x,.38+yk+1.9,z),{s:3});k.add('Cati',kutu(W*.6+.3,.3,D*.6+.3,0),M(x,.38+yk+3.55,z))}else{k.add('Direk',new THREE.CylinderGeometry(.05,.08,3,5),M(x,.38+yk+1.9,z));k.add('Cati',kutu(1.6,1,1.6,0),M(x+1.5,.38+yk+.9,z))}}
   const on=z+dz*(D/2+.04),tn=['Tente','Tente2','Tente3'][bn%3];if(bn%4!==3){k.add('Vitrin',kutu(W*.8,1.9,.1,0),M(x,1.45,on));k.add(tn,kutu(W*.9,.1,1,0),M(x,2.65,on+dz*.45,dz*.35));k.add('Kapi',kutu(1.1,2.2,.16,0),M(x+W*.22,1.48,on))}else{k.add('Kapi',kutu(1.3,2.3,.15,0),M(x,1.53,on));k.add('Kaldirim',kutu(2.2,.2,.9,0),M(x,2.9,on+dz*.35))}}}
 // yol çizgileri, lambalar, ağaçlar
 for(let i=0;i<=n;i++){const c=-h+Y/2+i*(B+Y);for(let s=-h+1.5;s<h-1;s+=3){if(Array.from({length:n+1},(_,q)=>-h+Y/2+q*(B+Y)).some(o=>Math.abs(s-o)<Y/2+.5))continue;k.add('Cizgi',kutu(.16,.02,1.6,0),M(c,.215,s));k.add('Cizgi',kutu(1.6,.02,.16,0),M(s,.215,c))}
  for(let j=0;j<n;j++){const z=-h+Y+B/2+j*(B+Y);for(const d of[-1,1]){const x=c+d*(Y/2+.5);if(Math.abs(x)>h)continue;k.add('Direk',new THREE.CylinderGeometry(.07,.1,4.6,6),M(x,2.6,z));k.add('Direk',kutu(.9,.1,.1,0),M(x-d*.45,4.9,z));k.add('Lamba',kutu(.45,.18,.3,.05),M(x-d*.85,4.8,z));agac(k,x,.38,z+d*5.5,.75,'genis')}
    for(let s=-2;s<=2;s++)k.add('Cizgi',kutu(.45,.02,1.8,0),M(c+s*1.1,.217,z-B/2-1.2))}}
 // yollarda dolaşan arabalar (dikdörtgen tur)
 const K=klip(k,'Trafik akar',16),boyalar=['#c8262c','#1f5fbf','#e8b21e','#2e8f57','#e9e9ea','#5b4a8a'],araclar=Math.min(6,Math.round(p.araba));
 for(let i=0;i<araclar;i++){const R=-h+Y/2,kisa=Y*.22,dis=i%2===0,o=dis?-R+kisa:-R-kisa-((i%4===3)?(B+Y):0),yon=dis?1:-1,o2=cl(o,2,h-1),faz=i/araclar;
  const nok=u=>{const t=((yon>0?u:1-u)%1)*4,s=Math.floor(t),f=t-s,a=-o2+2*o2*f;return s===0?[a,o2]:s===1?[o2,-a]:s===2?[-a,-o2]:[-o2,a]};
  const b0=nok(faz),b1=nok((faz+.002)%1),ry0=Math.atan2(b1[0]-b0[0],b1[1]-b0[1]),bi=kemik(k,'Araba'+(i+1),[b0[0],.2,b0[1]]),ad='Araba'+(i+1);def[ad]=['boya',boyalar[i%boyalar.length]];
  const at=(m,g,x,y,z,rx=0,rz=0)=>k.add(m,g,M(b0[0],.2,b0[1],0,ry0).multiply(M(x,y,z,rx,0,rz)),{bone:bi});
  at(ad,kutu(1.8,.6,4,.2),0,.65,0);at(ad,kutu(1.65,.16,1.8,.06),0,1.55,-.25);at('ArabaCam',kutu(1.6,.6,2,.18),0,1.2,-.2);for(const x of[-.9,.9])for(const z of[-1.3,1.3])at('Lastik',new THREE.CylinderGeometry(.36,.36,.28,14),x,.36,z,0,PI/2);for(const x of[-.55,.55])at('Far',kutu(.35,.16,.06,0),x,.72,2.01);
  // konum ve dönüş kareleri
  const T=[],P=[],Q=[],N=192,q=new THREE.Quaternion();let ony=ry0;for(let j=0;j<=N;j++){const u=j/N,a=nok((faz+u)%1),c=nok((faz+u+.012)%1),ry=Math.atan2(c[0]-a[0],c[1]-a[1]);T.push(u*16);P.push(a[0],.2,a[1]);q.setFromAxisAngle(V(0,1,0),ry-ry0);Q.push(q.x,q.y,q.z,q.w)}
  K.kanal.push({k:bi,tip:'iz',z:'position',t:T,v:P},{k:bi,tip:'iz',z:'quaternion',t:T,v:Q})}
 return def}

/* ---------- su: şelale ---------- */
function selale(k,p){const r=rng(p.tohum*17+3),H=p.yuk,W=p.gen;
 const def={Su:['doku','#ffffff','',{map:suDoku(p.su,.25,5,1),r:.12}],Havuz:['doku','#ffffff','',{map:suDoku(renk(p.su,.8),.08,9),r:.08}],Kopuk:['mat','#f4fbff'],Kaya:['mat',p.kaya],Kaya2:['mat',renk(p.kaya,.75)],Toprak:['mat',p.yesil],Govde:['mat','#5b4332'],Yaprak:['mat',renk(p.yesil,.8)]};
 // zemin: havuz çukuru çevresi halka
 const R=W*1.25+4,zm=new THREE.RingGeometry(R-.6,R+9,48,3);zm.rotateX(-PI/2);k.add('Toprak',zm,M(0,.45,3),{s:4});def.Kesit=['mat','#6e5a44'];def.Kesit2=['mat','#54463a'];k.add('Kesit',new THREE.CylinderGeometry(R+9,R+7.8,1.8,48,1,true),M(0,-.45,3),{s:4});k.add('Kesit2',new THREE.CylinderGeometry(R+7.8,R+5,1.4,48,1,false),M(0,-2.05,3),{s:4});const dip=new THREE.CircleGeometry(R,48);dip.rotateX(-PI/2);k.add('Kaya2',dip,M(0,.02,3),{s:4});
 // uçurum: kaya yığını
 for(let y=0;y<H;y+=2.1)for(let x=-W/2-7;x<=W/2+7;x+=2.6){const orta=Math.abs(x)<W/2+.6,uz=Math.max(0,Math.abs(x)-W/2-2.2);if(y>H-uz*H*.11-(uz?r.r(0,1.8):0))continue;kaya(k,x+r.r(-.5,.5),y+1,-4.2-(orta?.9:r.r(-.9,.7))-y*.06,[r.r(3,3.8),r.r(2.6,3.2),r.r(2.6,3.6)],Math.floor(r()*999),r()<.5?'Kaya':'Kaya2')}
 k.add('Toprak',kutu(W+5,.5,6,0),M(0,H+.2,-8.6),{s:4});k.add('Kaya2',kutu(W+4.6,H,4.6,0),M(0,H/2,-8.4),{s:3});for(const s of[-1,1])for(let y=1;y<H-1;y+=2.4)kaya(k,s*(W/2+2.2),y,-7.6,[3,3,3.4],y*7+s*3,'Kaya2');for(const s of[-1,1]){for(let i=0;i<5;i++)agac(k,s*(W/2+r.r(.6,1.9)),H+.45,r.r(-10.5,-6.5),r.r(.8,1.3),'cam');for(let i=0;i<5;i++){const a=r.r(.15,1.35);agac(k,s*Math.sin(a+.5)*(R+3),.45,3+Math.cos(a+.5)*(R+3),r.r(.9,1.4),i%2?'cam':'genis')}for(let i=0;i<7;i++)kaya(k,s*r.r(W/2+.8,W/2+4),.35,r.r(-2.5,1),[r.r(1,2.4),r.r(.7,1.5),r.r(1,2)],i*13+s)}
 for(let i=0;i<34;i++){const a=i/34*PI*2;if(Math.cos(a)<-.75)continue;kaya(k,Math.sin(a)*R,.3,3+Math.cos(a)*R,[r.r(1,1.9),r.r(.6,1.1),r.r(1,1.8)],i*7+1)}
 // üst ırmak ve perde; kaynağı kayalarla çevrili çanak
 for(const s of[-1,1])for(let z=-11.4;z<-4.6;z+=1.25)kaya(k,s*(W/2+.55+r.r(0,.3)),H+.75,z,[r.r(1,1.6),r.r(1,1.7),r.r(1.2,1.8)],Math.floor(r()*999),r()<.5?'Kaya':'Kaya2');for(let x=-W/2-.4;x<=W/2+.5;x+=1.1)kaya(k,x,H+1,-11.7,[r.r(1.4,1.9),r.r(1.6,2.8),1.6],Math.floor(r()*999),'Kaya2');
 const ust=izgara(6,4,(a,b)=>[(a-.5)*W,H+.55,-11.5+b*7.2]);k.add('Su',ust,null,{uv:true});
 const K=klip(k,'Su akar',2.4),nb=12,B=[];for(let i=0;i<nb;i++){const y=H+.55-i/(nb-1)*(H+.15),b=kemik(k,'Perde'+i,[0,y,-3]);B.push(b);if(i)K.kanal.push({k:b,tip:'kay',yol:[0,0,.28*Math.min(1,i/3)],tur:2,faz:-i*1.15,eksen:[0,0,1]})}
 const egri=t=>{const y=H+.55-t*(H+.15);return[y,-4.35+Math.sin(Math.min(1,t*4)*PI/2)*1.5+t*.7]};
 const ag=(x,y)=>{const f=cl((H+.55-y)/(H+.15),0,.9999)*(nb-1),i=Math.floor(f),a=f-i;return[B[i],1-a,B[i+1],a]};
 for(const[dz,w,o]of[[0,1,0],[-.3,.92,.31]]){const g=izgara(12,30,(a,b)=>{const[y,z]=egri(b);return[(a-.5)*W*w*(1+b*.18),y,z+dz+Math.sin(a*19+b*7)*.12]}),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*W/5+o,u.getY(i)*H/6);k.add('Su',g,null,{uv:true,agirlik:ag})}
 const yol=(i,u)=>{const t=u*u*.55+u*.45,[y,z]=egri(t),s=((i*7919)%97)/97-.5;return[s*W*.94*(1+t*.18),y,z+.22]};yol.ekle=(b,i,q)=>k.add('Kopuk',new THREE.IcosahedronGeometry(1,0),M(q[0],q[1],q[2],0,0,0,[.07,.42,.05]),{bone:b});akit(k,K,'Damla',22,1.2,yol);
 // havuz dalgası ve dipteki köpük
 const ag2=dalgaKemik(k,K,'Havuz',-R,R,3-R,3+R,.36,.07,4.2,3.4);const hv=new THREE.CircleGeometry(R-.3,56,0,PI*2);const hg=izgara(30,30,(a,b)=>{let x=(a-.5)*2,z=(b-.5)*2;const d=Math.hypot(x,z)||1,m=Math.max(Math.abs(x),Math.abs(z));x*=m/d;z*=m/d;return[x*(R-.35),.36,3+z*(R-.35)]}),hu=hg.attributes.uv;for(let i=0;i<hu.count;i++)hu.setXY(i,hu.getX(i)*R/3,hu.getY(i)*R/3);k.add('Havuz',hg,null,{uv:true,agirlik:ag2});
 for(let i=0;i<26;i++){const x=(i/25-.5)*W*1.3,z=-2+r.r(-.3,1.1),b=kemik(k,'Kopurme'+i,[x,.4,z]);k.add('Kopuk',new THREE.IcosahedronGeometry(r.r(.25,.6),1),M(x,.36,z,0,0,0,[1,.55,1]),{bone:b});K.kanal.push({k:b,tip:'kay',yol:[0,r.r(.15,.45),r.r(.1,.4)],tur:2,faz:r.r(0,6.3),eksen:[0,1,0]})}
 return def}

/* ---------- su: deniz / okyanus ---------- */
function deniz(k,p){const r=rng(p.tohum*13+5),ok=p.tip==='okyanus',S=ok?34:28,G=p.dalga*(ok?1.8:.9);
 const def={Su:['doku','#ffffff','',{map:suDoku(p.su,.1,11),r:.62}],Dip:['mat',renk(p.su,.45)],Kopuk:['mat','#f4fbff'],Kum:['mat','#d9c28e'],Kaya:['mat',p.kaya],Govde:['mat','#7a5a3a'],Yaprak:['mat',p.yesil],Tahta:['mat','#8a5a34'],Yelken:['mat','#f1ead8'],Tekne:['boya','#b5332a']};
 k.add('Dip',kutu(S*2,.2,ok?S*2:S*1.5,0),M(0,.1,ok?0:S*.25));
 const K=klip(k,'Dalgalanır',ok?4:3.2),z0=ok?-S:-S*.5,ag=dalgaKemik(k,K,'Dalga',-S,S,z0,S,1.2,G,ok?20:13,ok?15:11);
 const g=izgara(64,ok?64:48,(a,b)=>[(a-.5)*2*S,1.2,z0+b*(S-z0)]),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*S/5,u.getY(i)*(S-z0)/10);k.add('Su',g,null,{uv:true,agirlik:ag});
 const etek=(N,f)=>{const e=izgara(N,1,(a,b)=>{const[x,z]=f(a);return[x,b?.02:1.2,z]});k.add('Dip',e,null,{s:5,agirlik:(x,y,z)=>y>.6?ag(x,y,z):[0,1]})};
 etek(64,a=>[mix(-S,S,a),S]);etek(64,a=>[S,mix(S,z0,a)]);etek(64,a=>[-S,mix(z0,S,a)]);if(ok)etek(64,a=>[mix(S,-S,a),-S]);
 if(!ok){ // kıyı: yürünebilir kumsal, kayalar, palmiyeler, iskele
  // kumsal tek parça kesit: üstte kum, altta toprak, yan yüzleri kapalı
  const kesit=N=>{const sh=new THREE.Shape(N.map(q=>new THREE.Vector2(...q))),g=new THREE.ExtrudeGeometry(sh,{depth:S*2,bevelEnabled:false});g.rotateY(-PI/2);g.translate(S,0,0);return g};
  def.Toprakx=['mat','#8a6f4e'];k.add('Kum',kesit([[z0-12,.6],[z0+1.5,.6],[z0-4.6,1.95],[z0-12,1.95]]),null,{s:4});k.add('Toprakx',kesit([[z0-12,0],[z0+1.5,0],[z0+1.5,.6],[z0-12,.6]]),null,{s:4});
  for(let i=0;i<9;i++){const x=r.r(-S+2,S-2);if(Math.abs(x-6)<4)continue;const z=z0-r.r(5,10.5);k.add('Govde',new THREE.CylinderGeometry(.14,.24,4.2,7),M(x,4,z,0,0,r.r(-.1,.1)));for(let j=0;j<7;j++){const a=j/7*PI*2;k.add('Yaprak',new THREE.ConeGeometry(.45,2.6,4),M(x+Math.cos(a)*1.1,5.95,z+Math.sin(a)*1.1,Math.sin(a)*1.85,0,-Math.cos(a)*1.85,[1,1,.15]),{s:2})}}
  for(let i=0;i<14;i++){const x=(i<7?-1:1)*r.r(S*.55,S*.95);kaya(k,x,1.1,z0+r.r(-2,3),[r.r(1.2,3),r.r(1,2.4),r.r(1.2,2.6)],i*11+2)}
  for(let z=z0-3;z<z0+11;z+=.62)k.add('Tahta',kutu(2.4,.14,.55,.02),M(6,2.05,z));for(let z=z0;z<=z0+10.5;z+=2.6)for(const x of[4.65,7.35]){k.add('Tahta',new THREE.CylinderGeometry(.19,.22,3.2,8),M(x,1.4,z));k.add('Govde',new THREE.CylinderGeometry(.24,.24,.16,8),M(x,3.05,z))}for(const x of[5,7])k.add('Govde',kutu(.18,.3,11.5,0),M(x,1.85,z0+4))}
 else{const ax=-11,az=-9;Object.assign(def,{Fener:['mat','#ece8df'],Kirmizi:['mat','#b8342b'],Isik:['isik','#ffe9a8','',{e:1.3}],Batik:['mat','#4f3a2a'],Mercan:['mat','#d9705a']});
  k.add('Kum',new THREE.CylinderGeometry(7.5,9.5,2.6,28),M(ax,1,az),{s:4});k.add('Yaprak',new THREE.CylinderGeometry(4.2,5.2,.5,22),M(ax-.6,2.45,az-.4),{s:3});
  for(let i=0;i<11;i++){const a=i/11*PI*2+.3;kaya(k,ax+Math.cos(a)*7.6,1.5,az+Math.sin(a)*7.6,[r.r(1.6,3),r.r(1.2,2.6),r.r(1.6,3)],i*29+4)}
  const fx=ax-1.5,fz=az-1.5;for(let i=0;i<5;i++)k.add(i%2?'Kirmizi':'Fener',new THREE.CylinderGeometry(1.5-(i+1)*.13,1.5-i*.13,1.8,18),M(fx,3.6+i*1.8,fz));k.add('Kirmizi',new THREE.CylinderGeometry(1.25,1.25,.25,18),M(fx,11.95,fz));k.add('Kirmizi',new THREE.ConeGeometry(1.05,1.1,14),M(fx,13.75,fz));
  const fb=kemik(k,'FenerIsigi',[fx,12.6,fz]);k.add('Isik',new THREE.CylinderGeometry(.55,.55,1.1,12),M(fx,12.65,fz),{bone:fb});k.add('Isik',kutu(2.6,.25,.25,0),M(fx+1.5,12.65,fz),{bone:fb});K.kanal.push({k:fb,tip:'don',eksen:[0,1,0],aci:360,tur:1});
  for(const[px,pz]of[[2.6,1.5],[1,3.6],[-3.8,3]]){k.add('Govde',new THREE.CylinderGeometry(.14,.24,3.6,7),M(ax+px,4.4,az+pz,0,0,.08));for(let j=0;j<7;j++){const a=j/7*PI*2,x=ax+px-.15,z=az+pz;k.add('Yaprak',new THREE.ConeGeometry(.45,2.4,4),M(x+Math.cos(a),6.05,z+Math.sin(a),Math.sin(a)*1.85,0,-Math.cos(a)*1.85,[1,1,.15]),{s:2})}}
  for(let z=0;z<6;z+=.62)k.add('Tahta',kutu(2.2,.14,.55,.02),M(ax+5,2.35,az+6.6+z));for(let z=0;z<=5.6;z+=2.8)for(const x of[-1.25,1.25])k.add('Tahta',new THREE.CylinderGeometry(.17,.2,3.4,8),M(ax+5+x,1.5,az+6.6+z));
  // batık gemi güvertesi ve resif
  const bx=13,bz=10;k.add('Batik',kutu(9,1.4,3.2,.5),M(bx,1.05,bz,.22,.6,-.16));for(let i=-4;i<=4;i+=1.3)k.add('Batik',kutu(.25,1.2,3.3,0),M(bx+i*.82,1.8+i*.13,bz-i*.57,.22,.6,-.16));k.add('Batik',new THREE.CylinderGeometry(.18,.24,6,8),M(bx-.5,3.6,bz+.4,.1,0,.5));
  for(let i=0;i<10;i++){const x=9+r.r(-4,4),z=-12+r.r(-4,4);kaya(k,x,1,z,[r.r(.8,2),r.r(.6,1.6),r.r(.8,2)],i*53+1);if(i%2)k.add('Mercan',new THREE.ConeGeometry(.35,1.1,6),M(x,1.9,z,r.r(-.3,.3),0,r.r(-.3,.3)))}}
 // tekne: dalgayla iner çıkar
 const tx=ok?3:-4,tz=ok?2:S*.3,b=kemik(k,'Tekne',[tx,1.2,tz]),at=(m,geo,x,y,z,rx=0,ry=0,rz=0)=>k.add(m,geo,M(tx+x*1.7,1.2+y*1.7,tz+z*1.7,rx,ry,rz,[1.7,1.7,1.7]),{bone:b});
 const gv=izgara(16,8,(a,c)=>{const t=a*2-1,en=1.15*Math.pow(1-Math.abs(t)**2.6,.6)+.02,ac=(c-.5)*PI;return[t*3,.75-Math.cos(ac)*.95,Math.sin(ac)*en]});def.Tekne=['ozel','#b5332a','',{cift:1,r:.4}];at('Tekne',gv,0,0,0);at('Tahta',kutu(4.6,.12,1.6,.03),0,.55,0);at('Tahta',new THREE.CylinderGeometry(.08,.1,4.4,8),0,2.7,0);const yel=new THREE.BufferGeometry();yel.setAttribute('position',new THREE.Float32BufferAttribute([.12,1.3,0,2.4,1.3,0,.12,4.7,0,.12,4.7,0,2.4,1.3,0,.12,1.3,0,-.12,1.5,0,-.12,4.4,0,-1.9,1.5,0,-1.9,1.5,0,-.12,4.4,0,-.12,1.5,0],3));yel.setAttribute('uv',new THREE.Float32BufferAttribute(new Float32Array(24),2));yel.computeVertexNormals();at('Yelken',yel,0,0,0);
 K.kanal.push({k:b,tip:'kay',yol:[0,G*1.3,0],tur:1,faz:-(tx+S)/(ok?20:13)*2*PI,eksen:[0,1,0]});
 // köpük tepeleri
 const yol=(i,u)=>{const x=((i*5381)%101/101-.5)*S*1.8,z=z0+((i*7919)%89/89)*(S-z0-6);return[x,1.2+G*.5+Math.sin(u*2*PI)*G*.35+(u<.08||u>.92?-G:0),z+u*(ok?6:3)]};yol.ekle=(bi,i,q)=>k.add('Kopuk',new THREE.IcosahedronGeometry(1,0),M(q[0],q[1],q[2],0,0,0,[ok?1.1:.6,.09,.18]),{bone:bi});akit(k,K,'Kopuk',ok?26:16,ok?4:3.2,yol);
 return def}

/* ---------- su: ırmak ---------- */
function irmak(k,p){const r=rng(p.tohum*19+9),L=44,W=p.gen,E=18,kiv=z=>Math.sin(z*.14)*p.kivrim*4;
 const def={Su:['doku','#ffffff','',{map:suDoku(p.su,.14,21,1),r:.1}],Yatak:['mat','#5d5244'],Cim:['mat',p.yesil],Kopuk:['mat','#eef8ff'],Kaya:['mat',p.kaya],Govde:['mat','#5b4332'],Yaprak:['mat',renk(p.yesil,.75)],Tahta:['mat','#8a5a34']};
 k.add('Yatak',kutu(E*2,.2,L,0),M(0,.1,0),{s:4});
 for(const s of[-1,1]){const g=izgara(8,60,(a,b)=>{const z=(b-.5)*L,ic=kiv(z)+s*(W/2-.4),dis=s*E,aa=s>0?a:1-a,x=mix(ic,dis,aa);return[x,aa<.12?mix(.3,1.5,aa/.12):1.5+Math.sin(x*.5+z*.3)*.18*aa,z]});k.add('Cim',g,null,{s:4});
  for(let z=-L/2+.6;z<L/2;z+=1.5){if(r()<.25)continue;kaya(k,kiv(z)+s*(W/2+r.r(-.1,.4)),.7,z+r.r(-.4,.4),[r.r(.7,1.5),r.r(.5,1),r.r(.7,1.6)],Math.floor(r()*999))}
  for(let i=0;i<12;i++){const z=r.r(-L/2+1,L/2-1),x=kiv(z)+s*r.r(W/2+2.2,E-W/2);if(Math.abs(x)<E-1&&Math.abs(z-2)>2.6)agac(k,x,1.5,z,r.r(.8,1.3),i%3?'genis':'cam')}}
 const K=klip(k,'Irmak akar',3),nb=23,B=[];for(let i=0;i<nb;i++){const z=-L/2+i/(nb-1)*L,b=kemik(k,'Akinti'+i,[kiv(z),.85,z]);B.push(b);K.kanal.push({k:b,tip:'kay',yol:[0,.13,0],tur:2,faz:-z/4.4*2*PI,eksen:[0,1,0]})}
 const ag=(x,y,z)=>{const f=cl((z+L/2)/L,0,.9999)*(nb-1),i=Math.floor(f),a=f-i;return[B[i],1-a,B[i+1],a]};
 const g=izgara(8,120,(a,b)=>{const z=(b-.5)*L;return[kiv(z)+(a-.5)*W,.82+Math.sin(a*9+z*2.1)*.035,z]}),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*W/6,u.getY(i)*L/8);k.add('Su',g,null,{uv:true,agirlik:ag});
 for(const u of[-1,1]){const z=u*L/2,e=izgara(8,1,(a,b)=>[kiv(z)+(u>0?a-.5:.5-a)*W,b?.15:.82+Math.sin(a*9+z*2.1)*.035,z]);k.add('Su',e,null,{agirlik:(x,y)=>y>.5?ag(x,y,z):[0,1]})}
 for(let i=0;i<5;i++){const z=r.r(-L/2+4,L/2-4);if(Math.abs(z-2)<3)continue;kaya(k,kiv(z)+r.r(-.3,.3)*W,.8,z,[r.r(.8,1.4),r.r(.8,1.2),r.r(.8,1.4)],i*41)}
 const yol=(i,uu)=>{const z=-L/2+.3+uu*(L-.6);return[kiv(z)+(((i*7919)%97)/97-.5)*W*.8,.93,z]};yol.ekle=(b,i,q)=>k.add('Kopuk',new THREE.IcosahedronGeometry(1,0),M(q[0],q[1],q[2],0,0,0,[.09,.035,.5]),{bone:b});akit(k,K,'Yaprakci',28,9,yol);
 // yürünebilir ahşap köprü
 const zk=2,cx=kiv(zk),YK=x=>1.55+Math.max(0,Math.cos(cl((x-cx)/(W/2+2),-1,1)*PI/2))*.9;for(let x=cx-W/2-2;x<=cx+W/2+2.01;x+=.42){const e=Math.atan((YK(x+.1)-YK(x-.1))/.2);k.add('Tahta',kutu(.46,.14,2.6,.02),M(x,YK(x),zk,0,0,e))}
 for(const s of[-1,1])for(let x=cx-W/2-1.8;x<=cx+W/2+1.8;x+=1.3){k.add('Tahta',kutu(.14,1,.14,.02),M(x,YK(x)+.5,zk+s*1.25));const e=Math.atan((YK(x+.65)-YK(x))/.65);if(x+1.3<=cx+W/2+1.8)k.add('Tahta',kutu(1.45,.11,.11,.02),M(x+.65,YK(x+.65)+.98,zk+s*1.25,0,0,Math.atan((YK(x+1.3)-YK(x))/1.3)))}
 return def}

const c=(a,b)=>[a,b];
export const SAHNE={
 sehir:{ad:'Şehir sahnesi',f:sehir,s:{blok:sy('Ada sayısı',1,3,1,3),kat:sy('En çok kat',2,10,1,6),araba:sy('Araba',0,6,1,5),tohum:sy('Düzen',1,20,1,4)},c:{duvar:['Bina rengi','#d8c7a6'],duvar2:['İkinci bina rengi','#8ea6b8'],yesil:['Yeşillik','#4f8a3a']}},
 selale:{ad:'Şelale sahnesi',f:selale,s:{yuk:sy('Yükseklik (m)',6,20,1,11),gen:sy('Su genişliği (m)',2,9,.5,4.5),tohum:sy('Düzen',1,20,1,3)},c:{su:['Su rengi','#3f9fc4'],kaya:['Kaya rengi','#6f6a62'],yesil:['Yeşillik','#4c7f35']}},
 deniz:{ad:'Deniz sahnesi',f:deniz,tip:['Tür',{deniz:'Deniz kıyısı',okyanus:'Açık okyanus'},'deniz'],s:{dalga:sy('Dalga yüksekliği',.3,2,.1,1),tohum:sy('Düzen',1,20,1,2)},c:{su:['Su rengi','#14658c'],kaya:['Kaya rengi','#77716a'],yesil:['Yeşillik','#3f8a3a']}},
 irmak:{ad:'Irmak sahnesi',f:irmak,s:{gen:sy('Irmak genişliği (m)',3,9,.5,5.5),kivrim:sy('Kıvrım',0,1.5,.1,1),tohum:sy('Düzen',1,20,1,5)},c:{su:['Su rengi','#3a93ae'],kaya:['Kaya rengi','#7a746a'],yesil:['Yeşillik','#57913a']}}};

// metinden sahne: ad bütünüyle bir manzaraya karşılık geliyorsa
export function sahneTur(t){const h=String(t||'').toLocaleLowerCase('tr').split(/[,.;\n]/)[0].trim().replace(/\s+/g,' '),son='(\\s(manzarası|sahnesi|merkezi|kıyısı|kenarı))?$';const B=x=>new RegExp('(^|\\s)('+x+')'+son).test(h);
 if(B('şehir|şehri|kent|kasaba'))return['sehir'];if(B('şelale|şelalesi|çağlayan'))return['selale'];if(B('okyanus|okyanusu'))return['deniz','okyanus'];if(B('deniz|denizi|sahil|sahili|kumsal|plaj'))return['deniz','deniz'];if(B('ırmak|ırmağı|nehir|nehri|dere|deresi|akarsu'))return['irmak'];return null}
