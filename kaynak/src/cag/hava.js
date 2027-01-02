// Gökyüzü ve hava: HDRI ışık (PMREM), güneş, sis; durumlar arası yumuşak geçiş; yağmur, kül, kıvılcım
import * as THREE from 'three';import{OU}from'./hatt.js';import{al,json,resim,mix,kis,ss,sayac}from'./yukle.js';
const V3=THREE.Vector3;
// gz: ışık gücü katları (HDRI'ye göre), sis: yoğunluk, ykS: sisin inceldiği yükseklik
export const HAVA={
 sisli:{g:'kloofendal_28d_misty_puresky',gun:[1.5,1.32,1.08],gk:1.5,gok:.95,sis:.0060,ykS:22,uz:20,islak:.55,yag:0,ruz:.5,doy:1.02,puy:[0,0,0]},
 yagmur:{g:'overcast_soil_puresky',gun:[.62,.64,.68],gk:1,gok:.86,sis:.0030,ykS:48,uz:34,islak:1,yag:1,ruz:1.5,doy:1.1,puy:[0,0,0]},
 cisenti:{g:'kloofendal_overcast_puresky',gun:[1.0,.96,.9],gk:1,gok:.97,sis:.0030,ykS:38,uz:26,islak:.9,yag:.3,ruz:.9,doy:1.1,puy:[0,0,0]},
 sabah:{g:'kloofendal_28d_misty_puresky',gun:[2.15,1.75,1.24],gk:1.5,gok:1.02,sis:.0019,ykS:20,uz:14,islak:.35,yag:0,ruz:.5,doy:1.10,poz:1.08,puy:[0,0,0],ton:[1.03,1.0,.93]},
 acik:{g:'kloofendal_48d_partly_cloudy_puresky',gk:1,gok:1.2,sis:.00050,ykS:45,uz:5,islak:.1,yag:0,ruz:.8,doy:1.06,puy:[0,0,0]},
 ikindi:{g:'qwantani_late_afternoon_puresky',gk:.40,gok:.95,sis:.0022,ykS:32,uz:12,islak:.05,yag:0,ruz:.7,doy:1.06,puy:[0,0,0]},
 aksam:{g:'evening_road_01_puresky',gun:[3.1,2.05,1.1],gk:1,gok:.9,sis:.0045,ykS:24,uz:15,islak:.15,yag:0,ruz:.5,doy:1.06,puy:[0,0,0]},
 puslu:{g:'kloofendal_28d_misty_puresky',gun:[2.2,1.35,.72],gk:1,gok:.62,sis:.0065,ykS:60,uz:60,islak:.1,yag:0,ruz:1.1,doy:.95,puy:[.55,.25,1],kul:.25,ton:[1.0,.80,.62]},
 kul:{g:'overcast_soil_puresky',gun:[1.15,.62,.34],gk:1,gok:.42,sis:.0105,ykS:80,uz:120,islak:.05,yag:0,ruz:1.6,doy:.92,puy:[.95,.7,1],kul:1,kulYag:1,ton:[.98,.78,.64]},
 toz:{g:'wasteland_clouds_puresky',gun:[2.0,1.42,.86],gk:1,gok:.80,sis:.0052,ykS:46,uz:55,islak:0,yag:0,ruz:1.5,doy:.98,puy:[.35,.20,.8],ton:[1.03,.93,.78]},
 kavruk:{g:'kloofendal_48d_partly_cloudy_puresky',gun:[1.35,1.2,.98],gk:1.05,gok:.95,sis:.0016,ykS:40,uz:16,islak:0,yag:0,ruz:.9,doy:1.0,puy:[.10,.05,.9],ton:[1.03,.97,.88]},
 lagun:{g:'kloofendal_48d_partly_cloudy_puresky',gk:1.16,gok:1.16,poz:1.62,sis:.00035,ykS:60,uz:3,islak:0,yag:0,ruz:.8,doy:1.10,puy:[0,0,0]}
};
const GV=new Map();let GJ=null;
async function gok(ad){if(GV.has(ad))return GV.get(ad);GJ||=await json('g/gok.json');const[i,b]=await Promise.all([resim('g/'+ad+'.webp'),al('g/'+ad+'.bin')]);const t=new THREE.Texture(i);t.flipY=false;t.wrapS=THREE.RepeatWrapping;t.minFilter=t.magFilter=THREE.LinearFilter;t.generateMipmaps=false;t.needsUpdate=true;t.matrixAutoUpdate=false;
 // dosyanın ilk satırı tepe noktası; doku flipY'siz: v=0 tepe → gölgelendirici y'yi ters çevirir
 const u=new Uint16Array(b),f=new Float32Array(u.length);for(let k=0;k<u.length;k++)f[k]=THREE.DataUtils.fromHalfFloat(u[k]);const j=GJ[ad],a=(j.gunes[0]-.5)*Math.PI*2,th=j.gunes[1]*Math.PI;const r={t,f,yon:[a,Math.PI/2-th],E:j.gunesE.map(x=>x/j.orta),G:j.gokE.map(x=>x/j.orta)};GV.set(ad,r);return r}
export class Hava{
 constructor(R,S,hatt,gunes){Object.assign(this,{R,S,hatt,gunes,t:1,sure:1,say:0});this.pm=new THREE.PMREMGenerator(R);const n=256*128*4;this.eq=new THREE.DataTexture(new Uint16Array(n),256,128,THREE.RGBAFormat,THREE.HalfFloatType);this.eq.mapping=THREE.EquirectangularReflectionMapping;this.eq.minFilter=this.eq.magFilter=THREE.LinearFilter;this.eq.wrapS=THREE.RepeatWrapping;
  this.sT=new THREE.DataTexture(new Uint16Array(32*16*4),32,16,THREE.RGBAFormat,THREE.HalfFloatType);this.sT.minFilter=this.sT.magFilter=THREE.LinearFilter;this.sT.wrapS=THREE.RepeatWrapping;hatt.ayar.gT=this.sT;this.gor=new V3(0,1,0);this.yer=new THREE.Color(.09,.08,.06);this.simsek=0}
 async hazirla(L){for(const k of L)await gok(HAVA[k].g)}
 async git(ad,sure=0,don){const h=HAVA[ad],g=await gok(h.g);const y={h,g,don:don??this.b?.don??0,ad};this.a=sure?(this.t<1?this.b:this.b)||y:y;this.b=y;this.sure=sure||1;this.t=sure?0:1;this.say=0;this.uygula(true)}
 // karışımı hesaplar; ışık haritasını yeniler
 uygula(tam){const{a,b,hatt:{ayar:A}}=this,k=ss(0,1,this.t),m=(f)=>mix(f(a),f(b),k),h=f=>m(x=>f(x.h));
  const gE=i=>m(x=>(x.h.gun?x.h.gun[i]:x.g.E[i]*x.h.gk*.42)),yn=i=>m(x=>{const aa=x.g.yon[0]-x.don*Math.PI*2,e=Math.max(x.g.yon[1],.10);return[Math.cos(e)*Math.cos(aa),Math.sin(e),Math.cos(e)*Math.sin(aa)][i]});
  this.gor.set(yn(0),yn(1),yn(2)).normalize();OU.gY.value.copy(this.gor);const ton=i=>m(x=>x.h.ton?x.h.ton[i]:1),g=[gE(0),gE(1),gE(2)];this.gR=g;
  for(const[i,l]of this.gunes.entries()){l.color.setRGB(g[0],g[1],g[2],THREE.LinearSRGBColorSpace);l.intensity=i?0:1}
  OU.gR.value.set(g[0]*.32*ton(0),g[1]*.32*ton(1),g[2]*.32*ton(2));const go=h(x=>x.gok);A.tonG.set(go*ton(0),go*ton(1),go*ton(2));A.sis=h(x=>x.sis);A.ykS=h(x=>x.ykS);A.uzS=h(x=>x.uz);A.doy=h(x=>x.doy);A.poz=h(x=>x.poz||1);A.puy.set(h(x=>x.puy[0]),h(x=>x.puy[1]),h(x=>x.puy[2]));
  A.k0=a.g.t;A.k1=b.g.t;A.o0=A.o1=1;A.kar=k;A.don=b.don;A.gd=h(x=>x.gun&&x.yag?.0:1)*(1-A.puy.x*.85);OU.islak.value=h(x=>x.islak);OU.yagmur.value=h(x=>x.yag);OU.kul.value=h(x=>x.kul||0);this.kulYag=h(x=>x.kulYag||0);this.ruz=h(x=>x.ruz);
  if(tam||this.t<1&&this.say++%20===0||this.t>=1&&!this.son){this.son=this.t>=1;this.isik(k)}}
 isik(k){const{a,b}=this,F=this.eq.image.data,S=this.sT.image.data,H=THREE.DataUtils.toHalfFloat,G=new Float32Array(32*16*3),n=this.hatt.ayar.tonG,y=this.yer,A=a.g.f,B=b.g.f;const E=[0,1,2].map(i=>mix(a.g.G[i],b.g.G[i],k)*(i?i>1?n.z:n.y:n.x)),gs=Math.max(.12,this.gor.y),yr=[0,1,2].map(i=>(E[i]*.85+this.gR[i]*gs)*[y.r,y.g,y.b][i]/Math.PI);
  // dokunun satırları aşağıdan yukarı; HDRI'nin alt yarısı yerden yansıyan ışıkla değişir
  for(let j=0;j<128;j++){const sj=127-j,el=(j+.5)/128-.5,w=ss(-.03,.015,el);for(let i=0;i<256;i++){const q=(sj*256+((i+Math.round(b.don*256)+2560)%256))*3,o=(j*256+i)*4;for(let c=0;c<3;c++){const v=mix(A[q+c],B[q+c],k)*(c?c>1?n.z:n.y:n.x),d=mix(yr[c],v,w);F[o+c]=H(Math.min(d,500));G[((j>>3)*32+(i>>3))*3+c]+=Math.min(w>.5?v:v,6)/64}F[o+3]=15360}}
  for(let i=0;i<512;i++){for(let c=0;c<3;c++)S[i*4+c]=H(mix(G[i*3+c],[.085,.062,.052][c]*this.hatt.ayar.puy.z,kis(this.hatt.ayar.puy.x*.75)));S[i*4+3]=15360}
  this.eq.needsUpdate=this.sT.needsUpdate=true;const e=this.pm.fromEquirectangular(this.eq,this.en||null);this.en=e;this.S.environment=e.texture}
 guncel(dt,T){if(this.t<1){this.t=Math.min(1,this.t+dt/this.sure);this.uygula()}const r=this.ruz*(1+.35*Math.sin(T*.23)+.25*Math.sin(T*.61+1.7)),w=OU.ruz.value;w.set(Math.cos(.7+Math.sin(T*.05)*.3),Math.sin(.7+Math.sin(T*.05)*.3),r,0);
  // şimşek: kısa, iki vuruşlu
  if(this.simsek>0){this.simsek-=dt;const q=this.simsek,f=(q>.32?1:q>.24?.1:q>.12?.7:.0)*Math.min(1,q*8);this.R.__=0;for(const l of[this.gunes[0]])l.color.setRGB(this.gR[0]+f*5,this.gR[1]+f*5.6,this.gR[2]+f*7,THREE.LinearSRGBColorSpace);this.S.environmentIntensity=1+f*1.6;this.tonT??=this.hatt.ayar.tonG.clone();this.hatt.ayar.tonG.copy(this.tonT).multiplyScalar(1+f*1.7);this.cak=f||1e-6}else if(this.cak){this.cak=0;if(this.tonT){this.hatt.ayar.tonG.copy(this.tonT);this.tonT=null}this.S.environmentIntensity=1;this.uygula()}}
 // gölge kameraları: bakış kamerasını izleyen, doku adımına oturan üç kutu
 golge(cam,kare,zY){const B=[[16,2],[52,5],[230,22]],d=this.gor,u=Math.abs(d.y)>.99?new V3(1,0,0):new V3(0,1,0),z=d.clone(),x=new V3().crossVectors(u,z).normalize(),y=new V3().crossVectors(z,x),f=new V3();cam.getWorldDirection(f);f.y*=.3;f.normalize();
  for(let i=0;i<3;i++){const l=this.gunes[i],r=B[i][0],s=l.shadow;if(i===1&&kare%2&&s.map&&!this.zorla)continue;if(i===2&&kare%16&&s.map&&!this.zorla)continue;const m=cam.position.clone().addScaledVector(f,r*.72),ad=2*r/s.mapSize.x,a=Math.round(m.dot(x)/ad)*ad,b=Math.round(m.dot(y)/ad)*ad,c=m.dot(z),p=new V3().addScaledVector(x,a).addScaledVector(y,b).addScaledVector(z,Math.round(c/8)*8);l.target.position.copy(p);l.position.copy(p).addScaledVector(d,260);l.target.updateMatrixWorld();l.updateMatrixWorld();const k=s.camera;if(k.right!==r){k.left=k.bottom=-r;k.right=k.top=r;k.near=1;k.far=700;k.updateProjectionMatrix()}s.needsUpdate=true}this.zorla=0}
}
/* ---- yağmur, kül, kıvılcım: kamerayı saran tekrar eden hacim ---- */
export function tanecik(){const n=4200,g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-.5,0,0,.5,0,0,.5,1,0,-.5,1,0],3));g.setIndex([0,1,2,0,2,3]);const r=sayac(5),A=new Float32Array(n*4);for(let i=0;i<n*4;i++)A[i]=r();g.setAttribute('a',new THREE.InstancedBufferAttribute(A,4));g.instanceCount=n;g.boundingSphere=new THREE.Sphere(new V3(),1e6);
 const u={...OU,zT:{value:null},kulY:{value:0},kiv:{value:0},renk:{value:new THREE.Color()},isk:{value:new THREE.Color()},boz:{value:new THREE.Vector2()}};
 const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,depthTest:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:u,vertexShader:`attribute vec4 a;uniform float zaman,yagmur,kulY,kiv;uniform vec4 ruz;uniform vec3 kam;varying vec2 q;varying float al,tp,dr;void main(){q=position.xy;float i=float(gl_InstanceID)/4200.;tp=-1.;vec3 K=vec3(22.,13.,22.),h;float y=0.;
  if(i<yagmur*.92){tp=0.;h=vec3(ruz.x*ruz.z*1.6,-9.5-a.w*2.,ruz.y*ruz.z*1.6);}else if(i<max(yagmur*.92,0.)+kulY*.75){tp=1.;K=vec3(26.,14.,26.);h=vec3(ruz.x*ruz.z*.8,-.55-a.w*.5,ruz.y*ruz.z*.8);}else if(i>1.-kiv*.1){tp=2.;K=vec3(30.,16.,30.);h=vec3(ruz.x*ruz.z*1.1,.9+a.w,ruz.y*ruz.z*1.1);}
  if(tp<0.){gl_Position=vec4(2.,2.,2.,1.);return;}vec3 p=a.xyz*K+h*zaman;if(tp>.5)p+=vec3(sin(zaman*(.7+a.w)+a.x*40.),sin(zaman*1.3+a.y*50.)*.4,cos(zaman*(.6+a.z)+a.y*40.))*.45;p=mod(p-kam,K)-K*.5+kam;vec3 v=normalize(h-vec3(0.)),d=normalize(p-kam);vec3 s;vec4 w;
  if(tp<.5){s=normalize(cross(v,d));float b=.0013*(1.+length(p-kam)*.16),L=.26+.16*a.w;w=vec4(p+s*q.x*b*2.+v*q.y*L,1.);al=.22;}else{vec3 R=normalize(cross(d,vec3(0.,1.,0.))),Y=cross(R,d);float c=cos(a.w*30.+zaman*(a.x-.5)*4.),si=sin(a.w*30.+zaman*(a.x-.5)*4.);vec2 o=(position.xy-vec2(0.,.5));o=mat2(c,si,-si,c)*o;float b=tp>1.5?.012+.018*a.w*a.w:.010+.022*a.w*a.w*a.w;w=vec4(p+(R*o.x+Y*o.y)*b*2.,1.);al=tp>1.5?1.:.85;}
  vec4 e=viewMatrix*w;dr=-e.z;al*=(tp<.5?smoothstep(.7,4.,dr):smoothstep(.25,1.1,dr))*(1.-smoothstep(9.,13.,length(p-kam)));gl_Position=projectionMatrix*e;}`,
  fragmentShader:`uniform sampler2D zT;uniform vec3 renk,isk;uniform vec2 boz;varying vec2 q;varying float al,tp,dr;uniform float zaman;void main(){float z=texture2D(zT,gl_FragCoord.xy*boz).r;if(dr>z)discard;float k=al*clamp((z-dr)*4.,0.,1.);if(tp<.5){k*=(1.-abs(q.x*2.))*smoothstep(0.,.3,q.y)*smoothstep(1.,.5,q.y);gl_FragColor=vec4(renk*1.25*k,k*.55);}else if(tp<1.5){float r=length(q-vec2(0.,.5))*2.;k*=smoothstep(1.,.55,r+.25*sin(atan(q.y-.5,q.x+1e-4)*5.));gl_FragColor=vec4(renk*.42*k,k);}else{float r=length(q-vec2(0.,.5))*2.;k*=smoothstep(1.,.1,r);gl_FragColor=vec4(vec3(14.,3.6,.5)*k*(.5+.5*sin(zaman*9.+dr*40.)),0.);}}`});
 const e=new THREE.Mesh(g,m);e.frustumCulled=false;e.renderOrder=9;e.u=u;return e}
