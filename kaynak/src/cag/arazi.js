// Arazi: 1 m yükseklik haritası (B-spline), kameraya bağlı iç içe ızgara, ağırlıklı PBR zemin, ıslaklık, tabakalı yamaç
import * as THREE from 'three';import{yama,OU}from'./hatt.js';import{LAVGL,LAVR,lavKur}from'./lav.js';import{al,ac,json,piksel,mix,kis,ss}from'./yukle.js';
const H2F=THREE.DataUtils.toHalfFloat;
function coz16(u8,n){const z=new Int16Array(u8.buffer,u8.byteOffset,n*n),o=new Float32Array(n*n);const s=new Int32Array(n);for(let j=0;j<n;j++){let a=0;for(let i=0;i<n;i++){a=(a+z[j*n+i])<<16>>16;s[i]=(s[i]+a)<<16>>16;o[j*n+i]=s[i]/100}}return o}
export async function araziYukle(ad,katman,boy=1024,lav){const[h,d,s,b]=await Promise.all([al(ad+'/h.gz').then(ac),al(ad+'/dis.gz').then(ac),al(ad+'/su.gz').then(ac),json(ad+'/bilgi.json')]);const A=new Arazi();A.h=coz16(h,1024);A.dis=coz16(d,512);A.su=coz16(s,1024);A.bilgi=b;
 A.p=await Promise.all(['w0','w1','w2','a0','b0','b1'].map(k=>piksel(ad+'/'+k+'.webp')));if(lav)lavKur(A,lav);await A.kur(katman,boy);A.U.lav.value=lav?1:0;return A}
const spl=t=>{const a=1-t,t2=t*t,t3=t2*t;return[a*a*a/6,(3*t3-6*t2+4)/6,(-3*t3+3*t2+3*t+1)/6,t3/6]},spd=t=>[-.5*(1-t)*(1-t),1.5*t*t-2*t,-1.5*t*t+t+.5,.5*t*t];
export class Arazi{
 // B-spline yükseklik; gölgelendiriciyle aynı hesap
 bs(D,n,u,v){u=kis(u,1,n-3);v=kis(v,1,n-3);const i=u|0,j=v|0,a=spl(u-i),b=spl(v-j);let s=0;for(let q=0;q<4;q++){const r=(j+q-1)*n+i-1;s+=b[q]*(a[0]*D[r]+a[1]*D[r+1]+a[2]*D[r+2]+a[3]*D[r+3])}return s}
 ince(x,z){const n=256,u=(x/32-Math.floor(x/32))*n,v=(z/32-Math.floor(z/32))*n,i=u|0,j=v|0,f=u-i,g=v-j,M=this.mik,a=i%n,b=(i+1)%n,c=(j%n)*n,d=((j+1)%n)*n;return(mix(mix(M[c+a],M[c+b],f),mix(M[d+a],M[d+b],f),g))}
 y(x,z){const k=Math.max(Math.abs(x),Math.abs(z));let h=0;if(k<511)h=this.bs(this.h,1024,x+511.5,z+511.5);if(k>462){const o=this.bs(this.dis,512,x/16+255.5,z/16+255.5);h=k>=506?o:mix(h,o,ss(462,506,k))}const s=k<511?this.su[((z+512)|0)*1024+((x+512)|0)]:-50;return h+this.ince(x,z)*.16*(s>h?.4:1)}
 n(x,z,o=new THREE.Vector3(),e=.35){return o.set(this.y(x-e,z)-this.y(x+e,z),2*e,this.y(x,z-e)-this.y(x,z+e)).normalize()}
 // su yüzeyi yüksekliği (yoksa -50)
 suY(x,z){const u=x+511.5,v=z+511.5;if(u<1||v<1||u>1022||v>1022)return-50;const i=u|0,j=v|0,f=u-i,g=v-j,S=this.su,a=S[j*1024+i],b=S[j*1024+i+1],c=S[j*1024+1024+i],d=S[j*1024+1025+i];const m=Math.max(a,b,c,d);if(m<-40)return-50;const q=w=>w<-40?m:w;return mix(mix(q(a),q(b),f),mix(q(c),q(d),f),g)}
 // ağırlık okuma 0..1: 0-8 doku, 'akx','aky','nem','orman','egrelti','kurak','tasma','volkan','oyuk'
 w(k,x,z){const i=kis(Math.round(x+511.5),0,1023),j=kis(Math.round(z+511.5),0,1023),p=this.p[k/3|0];return p.d[(j*p.w+i)*4+k%3]/255}
 bolge(x,z){const s=this.suY(x,z),h=this.y(x,z),g=this.bilgi.gol,gd=Math.hypot((x-g[0])/g[2],(z-g[1])/g[3]),k=this.w(14,x,z),v=this.w(16,x,z),o=this.w(12,x,z),t=this.w(15,x,z);if(gd<1.45&&v<.4)return'gol';if(v>.5)return'volkan';if(k>.5)return'kurak';if(s>h-.9&&s>-40||this.nehU(x,z)<32)return'nehir';if(o>.5)return'orman';if(t>.4)return'ova';return'egrelti'}
 nehU(x,z){let m=1e9;for(const q of this.bilgi.nehir){const d=(q[0]-x)**2+(q[1]-z)**2;if(d<m)m=d}return Math.sqrt(m)}
 async kur(K,boy){const M=this.mik=new Float32Array(65536);{const g=(n,t)=>{let a=t;const r=()=>{a=(a*16807)%2147483647;return a/2147483647};const G=[...Array(n*n)].map(r);return(u,v)=>{u*=n;v*=n;const i=u|0,j=v|0;let f=u-i,g=v-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const q=(a,b)=>G[(b%n)*n+a%n];return mix(mix(q(i,j),q(i+1,j),f),mix(q(i,j+1),q(i+1,j+1),f),g)-.5}},N=[g(9,11),g(23,71),g(51,311),g(110,7)];for(let j=0;j<256;j++)for(let i=0;i<256;i++){const u=i/256,v=j/256;M[j*256+i]=N[0](u,v)*1.2+N[1](u,v)*.7+N[2](u,v)*.34+N[3](u,v)*.14}}
  const f32=(d,n)=>{const t=new THREE.DataTexture(d,n,n,THREE.RedFormat,THREE.FloatType);t.needsUpdate=true;return t},f16=(f,n,k,lin)=>{const d=new Uint16Array(n*n*k);f(d);const t=new THREE.DataTexture(d,n,n,k===1?THREE.RedFormat:THREE.RGFormat,THREE.HalfFloatType);t.minFilter=t.magFilter=THREE.LinearFilter;if(lin)t.wrapS=t.wrapT=THREE.RepeatWrapping;t.needsUpdate=true;return t};
  const nor=(D,n,e)=>f16(d=>{for(let j=0;j<n;j++)for(let i=0;i<n;i++){const a=D[j*n+Math.max(0,i-1)],b=D[j*n+Math.min(n-1,i+1)],c=D[Math.max(0,j-1)*n+i],q=D[Math.min(n-1,j+1)*n+i];d[(j*n+i)*2]=H2F((b-a)/(2*e));d[(j*n+i)*2+1]=H2F((q-c)/(2*e))}},n,2);
  const r8=p=>{const t=new THREE.DataTexture(new Uint8Array(p.d.buffer),p.w,p.h,THREE.RGBAFormat);t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t};
  // su yüksekliği alfa kanalına: kıyıya yakınlık (0..1 → -1..+2 m)
  const a0=this.p[3];for(let i=0;i<1048576;i++)a0.d[i*4+3]=this.su[i]<-40?0:kis((this.su[i]-this.h[i]+1)/3)*255;
  const mk=f16(d=>{for(let i=0;i<65536;i++)d[i]=H2F(M[i])},256,1,1);
  // zemin dokuları: iki dizi (renk+yükseklik, normal+pürüz+örtme)
  const L=K.length,A=new Uint8Array(boy*boy*4*L),B=new Uint8Array(boy*boy*4*L);for(let k=0;k<L;k++){const[a,n,h]=await Promise.all([K[k].a||'_a','_n','_h'].map(e=>piksel('z/'+K[k].d+e+'.webp',boy))),o=k*boy*boy*4;for(let i=0;i<boy*boy*4;i+=4){A[o+i]=a.d[i];A[o+i+1]=a.d[i+1];A[o+i+2]=a.d[i+2];A[o+i+3]=h.d[i];B[o+i]=n.d[i];B[o+i+1]=n.d[i+1];B[o+i+2]=n.d[i+2];B[o+i+3]=h.d[i+1]}}
  const dz=(d,sr)=>{const t=new THREE.DataArrayTexture(d,boy,boy,L);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=6;if(sr)t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true;return t};
  // ortalama renk: uzaktaki zemin ve bitki dibi
  this.ort=K.map((_,k)=>{let r=0,g=0,b=0;const o=k*boy*boy*4;for(let i=0;i<4096;i++){const q=o+(i*((boy*boy/4096)|0))*4;r+=A[q];g+=A[q+1];b+=A[q+2]}return new THREE.Color().setRGB(r/4096/255,g/4096/255,b/4096/255,THREE.SRGBColorSpace)});
  const c3=f=>({value:K.map(f)});
  const U=this.U={hT:{value:f32(this.h,1024)},dT:{value:f32(this.dis,512)},nT:{value:nor(this.h,1024,1)},ndT:{value:nor(this.dis,512,16)},mT:{value:mk},w0:{value:r8(this.p[0])},w1:{value:r8(this.p[1])},w2:{value:r8(this.p[2])},a0:{value:r8(a0)},b0:{value:r8(this.p[4])},b1:{value:r8(this.p[5])},tA:{value:dz(A,1)},tN:{value:dz(B)},olc:c3(k=>k.s),ton:c3(k=>new THREE.Color(k.ton||'#fff').multiplyScalar(k.p||1)),hk:c3(k=>k.h??1),tab:{value:[0,1,2,3,4,5].map(i=>new THREE.Color('#888'))},tabS:{value:3.2},tacR:{value:new THREE.Color('#1d2a14')},tacB:{value:new THREE.Color('#2a3320')},lav:{value:0},merk:{value:new THREE.Vector2()}};this.U.akT=U.a0;
  const GL=`
uniform highp sampler2D hT,dT;uniform sampler2D mT,a0;
vec4 cB(float t){float a=1.-t,t2=t*t,t3=t2*t;return vec4(a*a*a,3.*t3-6.*t2+4.,-3.*t3+3.*t2+3.*t+1.,t3)/6.;}
float bs(highp sampler2D T,vec2 p){float n=float(textureSize(T,0).x);p=clamp(p,1.,n-3.);ivec2 i=ivec2(p);vec2 f=p-vec2(i);vec4 a=cB(f.x),b=cB(f.y);float s=0.;for(int q=0;q<4;q++){s+=b[q]*dot(a,vec4(texelFetch(T,i+ivec2(-1,q-1),0).r,texelFetch(T,i+ivec2(0,q-1),0).r,texelFetch(T,i+ivec2(1,q-1),0).r,texelFetch(T,i+ivec2(2,q-1),0).r));}return s;}
float yuk(vec2 p){float k=max(abs(p.x),abs(p.y)),h=0.;if(k<511.)h=bs(hT,p+511.5);if(k>462.){float o=bs(dT,p/16.+255.5);h=mix(h,o,smoothstep(462.,506.,k));}float s=texture2D(a0,(p+512.)/1024.).a;return h+texture2D(mT,p/32.+.5/256.).r*.16*(s>.34&&k<511.?.4:1.);}`;
  this.GL=GL;
  const m=new THREE.MeshStandardMaterial({roughness:1,metalness:0});yama(m,{ad:'arazi'+K.length,u:U,bas:`attribute float sev;uniform vec2 merk;varying vec2 vP;${GL}`,
   kose:'',dunya:'',
   pbas:`precision highp sampler2DArray;uniform highp sampler2D hT;uniform sampler2D nT,ndT,w0,w1,w2,a0,b0,b1,mT;uniform sampler2DArray tA,tN;uniform float olc[${L}],hk[${L}],tabS;uniform vec3 ton[${L}],tab[6],tacR,tacB;varying vec2 vP;vec3 zN;float zR,zO,zIs;vec3 gEm,lvE;uniform float lav;${K.length>9?LAVGL:''}
vec3 tb(float q){float i=floor(q),f=fract(q);int a=int(mod(i*3.+floor(i*.37)*2.,6.)),b=int(mod((i+1.)*3.+floor((i+1.)*.37)*2.,6.));return mix(tab[a],tab[b],smoothstep(.55,1.,f));}
vec3 tabaka(float y){float q=y/tabS;vec3 a=tb(q),b=tb(q*3.7+1.3),d=tb(q*9.1+4.);float s=h1(vec2(floor(q*9.1),3.));vec3 c=a*.5+b*.33+d*.17;c=mix(c,vec3(dot(c,vec3(.33))),.22);return c*(.84+.30*s);}`,
   mapsiz:1,nmsiz:1,rmsiz:1,
   renk:`{vec2 P=vP;float kk=max(abs(P.x),abs(P.y));vec2 uv=(P+512.)/1024.;float ic=1.-smoothstep(470.,508.,kk),uz=length(vDun-kam);vec2 eg=kk<508.?texture2D(nT,uv).rg:texture2D(ndT,P/8192.+.5).rg;eg=mix(texture2D(ndT,P/8192.+.5).rg,eg,ic);
 {/*ince kabartının eğimi*/float e=.125;float a=texture2D(mT,P/32.).r;eg+=vec2(texture2D(mT,(P+vec2(e,0.))/32.).r-a,texture2D(mT,(P+vec2(0.,e))/32.).r-a)/e*.16*(1.-smoothstep(40.,120.,uz));}
 vec3 N=normalize(vec3(-eg.x,1.,-eg.y));float dik=1.-N.y;
 vec4 A0=texture2D(a0,uv),B0=texture2D(b0,uv),B1=texture2D(b1,uv);float W[9];vec3 q0=texture2D(w0,uv).rgb,q1=texture2D(w1,uv).rgb,q2=texture2D(w2,uv).rgb;W[0]=q0.r;W[1]=q0.g;W[2]=q0.b;W[3]=q1.r;W[4]=q1.g;W[5]=q1.b;W[6]=q2.r;W[7]=q2.g;W[8]=q2.b;
 if(ic<1.){float t=fb(P*.0045),y=vDun.y;for(int i=0;i<9;i++)W[i]*=ic;W[5]+=(1.-ic)*.5;W[3]+=(1.-ic)*smoothstep(.3,.6,t);W[8]+=(1.-ic)*3.*smoothstep(.16,.32,dik+t*.1);}
 W[8]+=2.*smoothstep(.30,.45,dik)*(1.-W[7]);
 /*en ağır dört katman*/int S[4];float w4[4];for(int a=0;a<4;a++){int e=0;float b=-1.;for(int i=0;i<9;i++)if(W[i]>b){b=W[i];e=i;}S[a]=e;w4[a]=b;W[e]=-1.;}
 float tk=smoothstep(.42,.58,fb(P*.17));vec3 c=vec3(0.),nn=vec3(0.);float T=0.,ru=0.,ao=0.,yk=0.;
 /*dik yamaçta yandan izdüşüm: eksen seçimi pikselden piksele serpilir, zamansal yumuşatma birleştirir*/
 float rs=fract(52.9829189*fract(dot(gl_FragCoord.xy+5.588238*mod(kare,64.),vec2(.06711056,.00583715))));vec3 bw=pow(abs(N),vec3(4.));bw/=bw.x+bw.y+bw.z;int ek=rs<bw.x?0:rs<bw.x+bw.z?2:1;vec2 yv=ek==1?P:ek==0?vec2(P.y,-vDun.y):vec2(P.x,-vDun.y);vec2 dx=ek==1?dFdx(P):dFdx(P)*.7+.0,dy=dFdy(P);if(ek!=1){float g=max(length(dFdx(vDun)),length(dFdy(vDun)))*.7;dx=vec2(g,0.);dy=vec2(0.,g);}
 for(int a=0;a<4;a++){if(w4[a]<.02)break;int k=S[a];float s=1./olc[k];vec2 u=yv*s;vec4 x,y;bool dn=fract(tk*.999+float(k)*.37)>.5;
  {float m=smoothstep(.35,.65,fb(P*.13+float(k)*5.));if(rs<m){u=vec2(u.y,-u.x)*.83+.31;vec2 ddx=vec2(dx.y,-dx.x)*s*.83,ddy=vec2(dy.y,-dy.x)*s*.83;x=textureGrad(tA,vec3(u,float(k)),ddx,ddy);y=textureGrad(tN,vec3(u,float(k)),ddx,ddy);vec2 t=y.xy*2.-1.;y.xy=vec2(-t.y,t.x)*.5+.5;}else{x=textureGrad(tA,vec3(u,float(k)),dx*s,dy*s);y=textureGrad(tN,vec3(u,float(k)),dx*s,dy*s);}}
  if(k==8||k==7){vec3 z=textureLod(tA,vec3(yv*s*.137+.2,float(k)),2.).rgb;float l0=dot(z,vec3(.33)),l1=dot(x.rgb,vec3(.33));x.rgb*=mix(1.,clamp(l0/max(l1,.02),.5,1.8),.35);}
  float e=w4[a]*(.25+x.a*hk[k]);e=pow(max(e,1e-4),4.);vec3 r=x.rgb*ton[k];if(k==7){float l=dot(x.rgb,vec3(.3,.5,.2));float yy=vDun.y+(fb(P*.05)-.5)*3.+(fb(P*.6)-.5)*.5;r=tabaka(yy)*(.45+l*1.9);}
  c+=r*e;nn+=vec3(y.xy*2.-1.,0.)*e;ru+=y.b*e;ao+=y.a*e;yk+=x.a*e;T+=e;}
 c/=T;nn/=T;ru/=T;ao/=T;yk/=T;float mak=fb(P*.021+9.);c*=.78+.44*mak;c*=mix(vec3(1.),vec3(1.06,1.,.92),fb(P*.07));
 /*ıslaklık: kıyı, nem, yağmur, su birikintisi*/float su=A0.a*3.-1.;float ky=su>-.99?smoothstep(-.34,-.02,su+(yk-.5)*.16):0.;ky*=ic;float is=clamp(max(ky,islak*(.55+.45*A0.b)*(1.-dik*.8)+A0.b*A0.b*.5*ic),0.,1.);float bi=islak*smoothstep(.55,.72,A0.b*.55+.45*(B1.b*.5+.25)+(fb(P*.55)-.5)*.9-dik*5.)*ic;bi*=smoothstep(.62,.30,yk);bi=max(bi,ky*.0);
 is=max(is,bi);float gz=1.-.55*ru;c*=mix(1.,.52,is*.9);ru=mix(ru,max(.18,ru*.42),is);ru=mix(ru,.06,bi);nn.xy*=1.-.92*bi;c=mix(c,c*vec3(.55,.55,.5)+vec3(.004,.005,.003),bi);
 if(kul>0.){float k=kul*smoothstep(.15,.75,N.y*.6+fb(P*.5)*.5+(yk-.5)*.5)*(1.-ky);c=mix(c,vec3(.19,.18,.175)*(.8+.4*fb(P*7.)),k*.92);ru=mix(ru,.95,k);nn.xy*=1.-.5*k;}
 /*uzak örtü: seyrelen bitkinin yerine toplu renk*/float or=ic*(B0.r*.9+B0.g*.75*(1.-W[6]))+(1.-ic)*smoothstep(.34,.20,dik)*.95;float yam=smoothstep(.38,.62,fb(P*.16)*.6+fb(P*.031+3.)*.5);float ut=mix(smoothstep(26.,80.,uz)*yam*.9,1.,smoothstep(120.,300.,uz)*.8)*or*(1.-step(.33,A0.a)*ic);vec3 tc=mix(tacB,tacR,ic*B0.r+(1.-ic)*smoothstep(.35,.6,fb(P*.0045)))*(.55+.9*fb(P*.09)*fb(P*.31)*2.);c=mix(c,tc,ut*.88);ru=mix(ru,1.,ut);nn.xy*=1.-ut;
 lvE=vec3(0.);${K.length>9?LAVR.replace('LAVK',K.length):''}
 float nk=1.-smoothstep(90.,300.,uz)*.6;vec3 TN;if(ek==1)TN=normalize(N+vec3(nn.x,0.,-nn.y)*1.15*nk);else if(ek==0)TN=normalize(N+vec3(0.,nn.y,nn.x)*1.1*nk);else TN=normalize(N+vec3(nn.x,nn.y,0.)*1.1*nk);
 if(yagmur>0.&&bi>.1&&uz<22.){vec2 g=vec2(0.);for(int i=0;i<2;i++){vec2 p=P*(3.+float(i)*1.7),id=floor(p),f=fract(p)-.5;vec2 h=h2(id+float(i)*17.);float t=fract(zaman*(1.1+h.x*.5)+h.y),r=length(f-(h-.5)*.5),w=sin((r-t*.5)*46.)*smoothstep(.07,0.,abs(r-t*.5))*(1.-t);g+=normalize(f-(h-.5)*.5+1e-4)*w;}TN=normalize(TN+vec3(g.x,0.,g.y)*.35*yagmur*bi);}
 zN=normalize((viewMatrix*vec4(TN,0.)).xyz);zR=clamp(ru,.05,1.);zO=mix(1.,ao,.85)*mix(1.,.55+.45*yk,.5);zO*=mix(1.,.62,B0.r*ic);zIs=max(is*.35*(1.-ru),bi);diffuseColor.rgb=c*mix(1.,zO,.35);gEm=lvE;}`,
   puruz:'roughnessFactor=zR;',normal:'normal=zN;',isik:'totalEmissiveRadiance+=gEm;',son:'reflectedLight.indirectDiffuse*=zO;reflectedLight.indirectSpecular*=zO*mix(.5,1.,zIs);parlak=zIs;'});
  // köşe: dünya konumu ızgaradan
  const on=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{on(s,r);s.fragmentShader=s.fragmentShader.replace('uniform float zaman,islak','uniform float zaman,islak').replace('precision highp sampler2DArray;',`precision highp sampler2DArray;\n#ifndef USE_SHADOWMAP\nuniform float kare;\n#endif\n`);s.vertexShader=s.vertexShader.replace('#include <begin_vertex>',ARK).replace('#include <beginnormal_vertex>','vec3 objectNormal=vec3(0.,1.,0.);')};
  const g=this.izgara();this.ag=new THREE.Mesh(g,m);this.ag.frustumCulled=false;this.ag.receiveShadow=true;this.ag.castShadow=true;this.ag.name='arazi';this.mal=m;
  this.ag.customDepthMaterial=new THREE.ShaderMaterial({uniforms:{...U},vertexShader:`attribute float sev;uniform vec2 merk;varying vec2 vP;${GL}void main(){${ARK} gl_Position=projectionMatrix*viewMatrix*vec4(transformed,1.);}`,fragmentShader:'void main(){gl_FragColor=vec4(1.);}',side:THREE.DoubleSide})}
 izgara(){const P=[],S=[],I=[],n=64;for(let l=0;l<11;l++){const a=.25*2**l,o=P.length/3;for(let j=-n/2;j<=n/2;j++)for(let i=-n/2;i<=n/2;i++){P.push(i*a,0,j*a);S.push(l)}const w=n+1,d=n/4;for(let j=0;j<n;j++)for(let i=0;i<n;i++){if(l&&i>=d+2&&i<n-d-2&&j>=d+2&&j<n-d-2)continue;const q=o+j*w+i;if((i+j)&1)I.push(q,q+w,q+1,q+1,q+w,q+w+1);else I.push(q,q+w,q+w+1,q,q+w+1,q+1)}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(new Float32Array(P.length).map((_,i)=>i%3===1?1:0),3));g.setAttribute('sev',new THREE.Float32BufferAttribute(S,1));g.setIndex(I);g.boundingSphere=new THREE.Sphere(new THREE.Vector3(),1e5);return g}
 guncel(k){this.U.merk.value.set(k.x,k.z)}
}
// her halka kendi adımının iki katına oturur; dış kenarda köşeler kaba ızgaraya kayar
const ARK=`float aS=.25*exp2(sev);vec2 oM=floor(merk/(aS*2.)+.5)*aS*2.;vec2 gP=position.xz;vec2 aR=abs(gP+oM-merk)/(aS*32.);float mO=smoothstep(.72,.94,max(aR.x,aR.y));vec2 kb=fract(gP/(aS*2.))*aS*2.;vec2 dP=gP+oM;vec2 xP=dP-kb*mO;vP=xP;vec3 transformed=vec3(xP.x,yuk(xP),xP.y);if(length(xP-merk)>3800.)transformed.y-=(length(xP-merk)-3800.)*.3;`;
