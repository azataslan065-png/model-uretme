// Çağ görüntü hattı: (renk + hız + parlaklık, derinlik) → GTAO ve temas gölgesi → yansıma → ışık hüzmesi ve sis → su ve tanecikler → TAA → hareket bulanıklığı → ışıma → pozlama → AgX → keskinlik
import * as THREE from 'three';
const HF=THREE.HalfFloatType,V2=THREE.Vector2,V3=THREE.Vector3,M4=THREE.Matrix4;
/* ---- ortak uniformlar: bütün malzemeler bunları paylaşır ---- */
export const OU={zaman:{value:0},zamanO:{value:0},vp:{value:new M4()},vpO:{value:new M4()},kare:{value:0},ruz:{value:new THREE.Vector4(1,.3,.4,0)},islak:{value:0},yagmur:{value:0},kul:{value:0},kam:{value:new V3()},gY:{value:new V3(0,1,0)},gR:{value:new V3()},golN:{value:new THREE.Vector4(18,60,220,0)},/*sudaki halkalar: x, z, başlangıç anı, güç*/halkaS:{value:Array.from({length:10},()=>new THREE.Vector4(0,0,-99,0))}};
let hkN=0;export function suHalka(x,z,g){const k=OU.kam.value;if(Math.hypot(x-k.x,z-k.z)>45)return;OU.halkaS.value[hkN=(hkN+1)%10].set(x,z,OU.zaman.value,g)}
/* ---- gölge basamakları: tek güneş, üç harita ---- */
const C=THREE.ShaderChunk;
C.lights_fragment_begin=C.lights_fragment_begin.replace(/\t?#if \( NUM_DIR_LIGHTS > 0 \) && defined\( RE_Direct \)[\s\S]*?#pragma unroll_loop_end\s*#endif/,`#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
 DirectionalLight directionalLight=directionalLights[0];getDirectionalLightInfo(directionalLight,directLight);
 #if defined(USE_SHADOWMAP)&&NUM_DIR_LIGHT_SHADOWS>2
 directLight.color*=receiveShadow?basamak():1.;
 #endif
 RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`);
C.shadowmap_pars_fragment+=`
#if defined(USE_SHADOWMAP)&&NUM_DIR_LIGHT_SHADOWS>2

#ifndef KARE_VAR
#define KARE_VAR
uniform float kare;
#endif
uniform vec4 golN;
float ign(vec2 p){return fract(52.9829189*fract(dot(p+5.588238*mod(kare,64.),vec2(.06711056,.00583715))));}
float gl1(sampler2DShadow t,vec3 c,float r,float fi,int n){float s=0.;for(int i=0;i<n;i++){float q=sqrt((float(i)+.5)/float(n)),a=float(i)*2.39996+fi;s+=texture(t,vec3(c.xy+vec2(cos(a),sin(a))*q*r,c.z));}return s/float(n);}
float basamak(){float z=-(-vViewPosition.z);z=abs(vViewPosition.z);float g=ign(gl_FragCoord.xy),fi=g*6.28318;float d=ign(gl_FragCoord.yx+37.);
 vec3 a=vDirectionalShadowCoord[0].xyz;a.z+=directionalLightShadows[0].shadowBias;if(all(greaterThan(a.xy,vec2(.02)))&&all(lessThan(a.xy,vec2(.98)))&&z<golN.x*(.86+.14*d)&&a.z<1.)return gl1(directionalShadowMap[0],a,directionalLightShadows[0].shadowRadius/directionalLightShadows[0].shadowMapSize.x,fi,6);
 a=vDirectionalShadowCoord[1].xyz;a.z+=directionalLightShadows[1].shadowBias;if(all(greaterThan(a.xy,vec2(.02)))&&all(lessThan(a.xy,vec2(.98)))&&z<golN.y*(.86+.14*d)&&a.z<1.)return gl1(directionalShadowMap[1],a,directionalLightShadows[1].shadowRadius/directionalLightShadows[1].shadowMapSize.x,fi,5);
 a=vDirectionalShadowCoord[2].xyz;a.z+=directionalLightShadows[2].shadowBias;if(all(greaterThan(a.xy,vec2(0.)))&&all(lessThan(a.xy,vec2(1.)))&&a.z<1.)return mix(gl1(directionalShadowMap[2],a,directionalLightShadows[2].shadowRadius/directionalLightShadows[2].shadowMapSize.x,fi,4),1.,smoothstep(golN.z*.8,golN.z,z));
 return 1.;}
#endif`;
C.shadowmap_pars_fragment=C.shadowmap_pars_fragment.replace('float z=-(-vViewPosition.z);z=','float z=');
/* ---- malzeme yaması: ikinci hedefe hız ve parlaklık; rüzgâr; iskeletin önceki karesi ---- */
// o: {kose: GLSL (transformed üstünde), koseO: aynı şeyin önceki zamanı, bas: köşe tanımları, pbas: parça tanımları, renk, puruz, normal, isik: parça ekleri, u: uniformlar, parlak: glsl ifade}
export function yama(m,o={}){const u=o.u||{};m.onBeforeCompile=(s,R)=>{Object.assign(s.uniforms,OU,u);
 s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>
uniform mat4 vp,vpO;uniform float zaman,zamanO;uniform vec4 ruz;uniform vec3 kam;varying vec4 hSim,hOn;varying vec3 vDun;
#ifdef USE_SKINNING
uniform highp sampler2D kemO;uniform mat4 mO;mat4 kO(float i){int s=textureSize(kemO,0).x,j=int(i)*4,x=j%s,y=j/s;return mat4(texelFetch(kemO,ivec2(x,y),0),texelFetch(kemO,ivec2(x+1,y),0),texelFetch(kemO,ivec2(x+2,y),0),texelFetch(kemO,ivec2(x+3,y),0));}
#endif
${o.bas||''}`).replace('#include <project_vertex>',`vec3 tO=transformed;
#ifdef USE_SKINNING
 {vec4 b=bindMatrix*vec4(position,1.);vec4 q=kO(skinIndex.x)*b*skinWeight.x+kO(skinIndex.y)*b*skinWeight.y+kO(skinIndex.z)*b*skinWeight.z+kO(skinIndex.w)*b*skinWeight.w;tO=(bindMatrixInverse*q).xyz;}
#endif
 {float ZM=zaman;${o.kose||''}}
#ifndef USE_SKINNING
 {vec3 sak=transformed;transformed=tO;float ZM=zamanO;${o.kose||''} tO=transformed;transformed=sak;}
#endif
 #include <project_vertex>
 {vec4 w=vec4(transformed,1.),q=vec4(tO,1.);
#ifdef USE_INSTANCING
 w=instanceMatrix*w;q=instanceMatrix*q;
#endif
 w=modelMatrix*w;
#ifdef USE_SKINNING
 q=mO*q;
#else
 q=modelMatrix*q;
#endif
 ${o.dunya||''}
 vDun=w.xyz;hSim=vp*w;hOn=vpO*q;}`);
 s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
layout(location=1) out highp vec4 gHiz;uniform float zaman,islak,yagmur,kul;uniform vec3 kam,gY,gR;varying vec4 hSim,hOn;varying vec3 vDun;float parlak=0.;
${GLN}${o.pbas||''}`).replace('#include <map_fragment>',(o.mapsiz?'':'#include <map_fragment>\n')+(o.renk||'')).replace('#include <normal_fragment_maps>',(o.nmsiz?'':'#include <normal_fragment_maps>\n')+(o.normal||'')).replace('#include <roughnessmap_fragment>',(o.rmsiz?'float roughnessFactor=roughness;':'#include <roughnessmap_fragment>\n')+(o.puruz||'')).replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n'+(o.isik||'')).replace('#include <lights_fragment_end>','#include <lights_fragment_end>\n'+(o.son||'')).replace('#include <opaque_fragment>',`#include <opaque_fragment>
 gHiz=vec4(hSim.xy/hSim.w*.5-hOn.xy/hOn.w*.5,parlak,1.);`);
 m.userData.sh=s};m.customProgramCacheKey=()=>(o.ad||'')+JSON.stringify(Object.keys(u))+(o.anahtar||'');return m}
export const GLN=`
float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec2 h2(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.xx+q.yz)*q.zy);}
float gn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;p=mat2(.819,.574,-.574,.819)*p;p+=.42*sin(p.yx*1.31+vec2(.7,2.1))+.21*sin(p.yx*2.9+vec2(4.,1.3));for(int i=0;i<4;i++){s+=a*gn(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.1;a*=.5;}return s;}
`;
// gökyüzü ve sis: birleştirme ve su ortak kullanır
export const GOKGL=`vec3 coz(vec3 c){c=pow(c,vec3(2.2));return c/max(1.-c,vec3(.012));}
vec3 gok(vec3 v){float th=acos(clamp(v.y,-1.,1.))/3.14159265,a=fract(atan(v.z,v.x)*.15915494+.5+don);float y=clamp(th/.515625,.002,.996);vec2 u=vec2(a,y);vec2 gx=dFdx(v.xz)*.1;vec3 A=coz(textureLod(k0,u,0.).rgb)*o0,B=coz(textureLod(k1,u,0.).rgb)*o1;return mix(A,B,kar)*tonG;}
vec3 sisRenk(vec3 v){vec2 e=vec2(fract(atan(v.z,v.x)*.15915494+.5),.5+max(v.y,.02)*.3+.03);vec3 S=texture2D(gT,e).rgb*sisR;float m=max(dot(v,gy),0.);return S+gr*(.10*pow(m,5.)+.28*pow(m,40.));}
float sisK(vec3 kp_,vec3 v,float l){float hy=kp_.y-taban,vy=v.y,ic=abs(vy*l)<.01?exp(-max(hy,0.)/ykS):exp(-max(hy,0.)/ykS)*(1.-exp(-clamp(l*vy/ykS,-20.,20.)))/(l*vy/ykS);float f=1.-exp(-sis*l*ic);return min(max(f,1.-exp(-l*l*uzS*1e-8)),sisM);}`;
/* ---- tam ekran geçişleri ---- */
const VS='varying vec2 U;void main(){U=uv;gl_Position=vec4(position.xy,0.,1.);}';
const ORT=`precision highp float;precision highp sampler2D;precision highp sampler2DShadow;varying vec2 U;
uniform mat4 Pi,P;uniform vec2 px;uniform float yk,uz;
float hx(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
vec3 gz(vec2 u,float z){vec4 v=Pi*vec4(u*2.-1.,1.,1.);vec3 d=v.xyz/v.w;return d/-d.z*z;}
`;
const F={
// doğrusal derinlik (metre), gökyüzü = uz
lin:`uniform sampler2D dT;void main(){float d=texelFetch(dT,ivec2(gl_FragCoord.xy*vec2(textureSize(dT,0))*px),0).r;gl_FragColor=vec4(d>=1.?uz:(yk*uz)/(uz-d*(uz-yk)),0.,0.,1.);}`,
// yarı çözünürlük ufuk örtmesi + güneşe doğru kısa temas gölgesi (b kanalı)
ao:`uniform sampler2D zT;uniform float kare,yr,olc;uniform vec3 gV;float Z(vec2 u){return texture2D(zT,u).r;}vec3 G(vec2 u){return gz(u,Z(u));}
void main(){float z=Z(U);if(z>240.){gl_FragColor=vec4(1.,z,1.,1.);return;}vec3 c=gz(U,z),v=normalize(-c);vec3 r=G(U+vec2(px.x,0.))-c,l=c-G(U-vec2(px.x,0.)),t=G(U+vec2(0.,px.y))-c,b=c-G(U-vec2(0.,px.y));vec3 dx=abs(r.z)<abs(l.z)?r:l,dy=abs(t.z)<abs(b.z)?t:b;vec3 n=normalize(cross(dx,dy));
 float nz=hx(gl_FragCoord.xy+5.588238*kare),n2=fract(nz*7.13+kare*.618);float R=yr*mix(1.,4.,smoothstep(8.,80.,z)),rp=clamp(R*olc/z,3.*px.y,.2),T=0.;
 for(int i=0;i<2;i++){float a=(float(i)+nz)*1.5707963;vec2 y=vec2(cos(a),sin(a));vec3 dn=vec3(y,0.),pl=normalize(cross(dn,v)),pn=n-pl*dot(n,pl);float ln=max(length(pn),1e-4);vec3 tn=cross(v,pl);float g=atan(dot(pn,tn),dot(pn,v));vec2 h=vec2(-1.);
  for(int s=0;s<2;s++){float yo=s==0?-1.:1.,hc=-1.;for(int k=0;k<4;k++){float q=(float(k)+n2)/4.;q=q*q*rp+1.3*px.y;vec2 u=U+yo*y*vec2(px.x/px.y,1.)*q;vec3 e=G(u)-c;float L=length(e),w=1.-smoothstep(R*.4,R,L);hc=max(hc,mix(-1.,dot(e/L,v),w));}if(s==0)h.x=hc;else h.y=hc;}
  float h1=-acos(clamp(h.x,-1.,1.)),h2=acos(clamp(h.y,-1.,1.));h1=g+max(h1-g,-1.5708);h2=g+min(h2-g,1.5708);T+=ln*.25*((-cos(2.*h1-g)+cos(g)+2.*h1*sin(g))+(-cos(2.*h2-g)+cos(g)+2.*h2*sin(g)));}
 float te=1.;if(z<30.){float ad=.018*z+.02;float s=ad*(.3+nz);for(int i=0;i<9;i++){vec3 q=c+n*.004*z+gV*s;vec4 p=P*vec4(q,1.);vec2 u=p.xy/p.w*.5+.5;if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)break;float f=-q.z-Z(u);if(f>.004*z&&f<.05*z+.04){te=clamp(s/(ad*9.),0.,1.);te=te*te*.6;break;}s+=ad*.75;}te=mix(te,1.,smoothstep(16.,30.,z));}
 gl_FragColor=vec4(clamp(T*.5,0.,1.),z,te,1.);}`,
aob:`uniform sampler2D aT;void main(){vec4 c=texture2D(aT,U);vec2 s=vec2(0.);float w=0.;for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){vec4 q=texture2D(aT,U+vec2(i,j)*px);float k=exp(-abs(q.y-c.y)/(.03*c.y+.02))*exp(-float(i*i+j*j)*.16);s+=q.xz*k;w+=k;}gl_FragColor=vec4(s.x/w,c.y,s.y/w,1.);}`,
// ıslak ve parlak yüzeylerde ekran uzayı yansıması
ssr:`uniform sampler2D zT,cT,vT;uniform float kare;float Z(vec2 u){return texture2D(zT,u).r;}vec3 G(vec2 u){return gz(u,Z(u));}
void main(){gl_FragColor=vec4(0.);float a=texture2D(vT,U).b,z=Z(U);if(a<.05||z>90.)return;vec3 c=gz(U,z),r=G(U+vec2(px.x,0.))-c,l=c-G(U-vec2(px.x,0.)),t=G(U+vec2(0.,px.y))-c,b=c-G(U-vec2(0.,px.y));vec3 n=normalize(cross(abs(r.z)<abs(l.z)?r:l,abs(t.z)<abs(b.z)?t:b)),v=normalize(c);float z1=hx(gl_FragCoord.xy+5.588238*kare),z2=hx(gl_FragCoord.yx+3.1*kare+17.);vec3 R=reflect(v,normalize(n+(1.-a)*.2*vec3(z1-.5,(z2-.5)*1.5,z1*z2-.25)));if(R.z>.3)return;
 float ad=.10+.03*z,s=ad*(.3+z1),vur=0.;vec2 hu;for(int i=0;i<18;i++){vec3 q=c+R*s;vec4 h=P*vec4(q,1.);vec2 u=h.xy/h.w*.5+.5;if(h.w<=0.||u.x<0.||u.x>1.||u.y<0.||u.y>1.)break;float f=-q.z-Z(u);if(f>0.&&f<ad*2.+.1){float lo=s-ad,hi=s;for(int k=0;k<4;k++){float m=(lo+hi)*.5;q=c+R*m;h=P*vec4(q,1.);u=h.xy/h.w*.5+.5;if(-q.z-Z(u)>0.)hi=m;else lo=m;}hu=u;vur=1.;break;}ad*=1.22;s+=ad;}
 if(vur<.5)return;vec2 e=smoothstep(vec2(0.),vec2(.08),hu)*smoothstep(vec2(0.),vec2(.08),1.-hu);float fr=.03+.97*pow(1.-max(dot(n,-v),0.),5.),al=e.x*e.y*fr*a*(1.-smoothstep(60.,90.,z));gl_FragColor=vec4(min(texture2D(cT,hu).rgb,vec3(4.))*al,al);}`,
// ışık hüzmesi: gölge basamaklarında yürür, saçılan güneşi toplar
hac:`uniform sampler2D zT;uniform sampler2DShadow g0,g1,g2;uniform mat4 m0,m1,m2,Vi;uniform vec3 kp;uniform float kare,sis,ykS,menz,taban;
float yo(vec3 w){vec3 a=(m0*vec4(w,1.)).xyz;if(all(greaterThan(a.xy,vec2(.01)))&&all(lessThan(a.xy,vec2(.99))))return texture(g0,vec3(a.xy,a.z-.0006));a=(m1*vec4(w,1.)).xyz;if(all(greaterThan(a.xy,vec2(.01)))&&all(lessThan(a.xy,vec2(.99))))return texture(g1,vec3(a.xy,a.z-.0006));a=(m2*vec4(w,1.)).xyz;if(all(greaterThan(a.xy,vec2(.01)))&&all(lessThan(a.xy,vec2(.99)))&&a.z<1.)return texture(g2,vec3(a.xy,a.z-.0006));return 1.;}
void main(){float z=texture2D(zT,U).r;vec3 p=gz(U,1.);float ol=length(p),L=min(z*ol,menz);vec3 d=mat3(Vi)*(p/ol);float n=hx(gl_FragCoord.xy+5.588238*kare),s=0.,T=0.;for(int i=0;i<14;i++){float a=(float(i)+n)/14.;a=a*a;float t=a*L,dt=L*2.*sqrt(a)/14.;vec3 w=kp+d*t;float y=sis*exp(-max(w.y-taban,0.)/ykS);s+=yo(w)*y*dt*exp(-T);T+=y*dt;}gl_FragColor=vec4(s,T,z,1.);}`,
hab:`uniform sampler2D aT;void main(){vec4 c=texture2D(aT,U);vec2 s=vec2(0.);float w=0.;for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){vec4 q=texture2D(aT,U+vec2(i,j)*px*1.5);float k=exp(-abs(q.z-c.z)/(.08*c.z+.2))*exp(-float(i*i+j*j)*.12);s+=q.xy*k;w+=k;}gl_FragColor=vec4(s/w,c.z,1.);}`,
// birleştirme: gökyüzü, örtme, yansıma, sis
bir:`uniform sampler2D cT,zT,aT,sT,hT,gT,k0,k1;uniform mat4 Vi;uniform vec3 kp,gy,gr,tonG,sisR,puy;uniform float sis,ykS,aoG,ssG,sisM,kar,don,o0,o1,taban,uzS,gd;
${GLN}
${GOKGL}
float ao4(float z,out float te){vec2 q=1./vec2(textureSize(aT,0));float s=0.,w=0.,t=0.;for(int j=0;j<2;j++)for(int i=0;i<2;i++){vec4 a=texture2D(aT,U+(vec2(i,j)-.5)*q);float k=1./(.02+abs(a.y-z)/z*8.);s+=a.x*k;t+=a.z*k;w+=k;}te=t/w;return s/w;}
void main(){vec3 c=texture2D(cT,U).rgb;float z=texture2D(zT,U).r;vec3 p0=gz(U,1.);float ol=length(p0);vec3 v=mat3(Vi)*(p0/ol);vec4 h=texture2D(hT,U);
 if(z>=uz*.999){vec3 G=gok(vec3(v.x,max(v.y,-.03),v.z));float sd=dot(v,gy);G+=gr*gd*(smoothstep(.99993,.99998,sd)*900.+.9*pow(max(sd,0.),900.)+.06*pow(max(sd,0.),60.));
  if(puy.x>0.){/*duman ve kül örtüsü*/vec2 q=v.xz/(max(v.y,0.)+.22);float n=fb(q*1.3+zmn*vec2(.011,.006)),n2=fb(q*3.1-zmn*vec2(.02,.004)+n);float k=smoothstep(.62-puy.x*.5,.95-puy.x*.35,n*.7+n2*.45);G=mix(G,(vec3(.055,.045,.042)+vec3(.9,.25,.05)*puy.y*pow(1.-max(v.y,0.),7.))*(.6+n2*.9)*puy.z,k*min(1.,puy.x*1.3));}
  c=G;float f=1.-exp(-sis*uzS*exp(-max(kp.y-taban,0.)/ykS)*ykS/(max(v.y,.0)+.018)/ykS*.05);f=max(f,1.-smoothstep(-.005,.10,v.y))*sisM;c=mix(c,sisRenk(v),f)+gr*h.x*.045*pow(max(dot(v,gy),0.)*.5+.5,3.);}
 else{float te,a=mix(1.,ao4(z,te),aoG);float L=dot(c,vec3(.3,.6,.1));vec3 al=clamp(c*1.5,0.,.7),mb=max(vec3(a),((a*(2.0404*al-.3324)-(4.7951*al-.6417))*a+(2.7552*al+.6903))*a);c*=mix(mb,vec3(1.),smoothstep(1.,4.,L));c*=mix(1.,te,aoG*.55);
  vec2 q=1./vec2(textureSize(sT,0));vec4 s=texture2D(sT,U)*2.+texture2D(sT,U+q*vec2(1.3,.4))+texture2D(sT,U+q*vec2(-.4,1.3))+texture2D(sT,U-q*vec2(1.3,.4))+texture2D(sT,U-q*vec2(-.4,1.3))+texture2D(sT,U+q*vec2(0.,2.8))+texture2D(sT,U-q*vec2(0.,2.8));s/=8.;s.rgb/=max(s.a,1e-4);c=mix(c,s.rgb,s.a*ssG);
  float f=sisK(kp,v,z*ol);c=mix(c,sisRenk(v),f)+gr*h.x*.045*pow(max(dot(v,gy),0.)*.5+.5,3.);}
 if(suA.w>-900.){/*su altı: soğurma, saçılan gün ışığı, tabanda ışık ağı, yukarıda Snell penceresi*/float L=z>=uz*.999?400.:z*ol,ds=v.y>1e-3?(suA.w-kp.y)/v.y:1e4,d=min(L,ds);vec3 w=kp+v*d;if(ds<L){vec2 q=w.xz;vec2 e=vec2(fb(q*.9+zmn*.5),fb(q.yx*.9-zmn*.45))-.5;float pn=smoothstep(.60,.74,v.y+(e.x+e.y)*.35);c=mix(suA.rgb*(1.1+e.x*1.6),c*.9+suA.rgb*.4,pn);}else{float de=suA.w-w.y,k1_=abs(fb(w.xz*1.35+zmn*.35+w.y*.3)-.5),k2_=abs(fb(w.zx*1.9-zmn*.30-w.y*.3)-.5);float ka=smoothstep(.10,.0,k1_)*.8+smoothstep(.09,.0,k2_)*.7;c*=1.+ka*1.5*exp(-de*.28)*gd;}vec3 T=exp(-suE*d*.42);c=c*T+suA.rgb*(1.-exp(-(suE.g*.9+.055)*d))*(1.+.5*max(v.y,-.4))*(1.+1.6*pow(max(dot(v,gy),0.),6.));}
 gl_FragColor=vec4(max(c,0.),1.);}`.replace('uniform float sis,','uniform vec4 suA;uniform vec3 suE;uniform float zmn,sis,'),
kop:`uniform sampler2D cT;void main(){gl_FragColor=texture2D(cT,U);}`,
taa:`uniform sampler2D cT,hT,vT,zT;uniform float ilk,say;uniform mat4 Vi,vpO;uniform vec2 tit;
vec3 y(vec3 c){return vec3(dot(c,vec3(.25,.5,.25)),dot(c,vec3(.5,0.,-.5)),dot(c,vec3(-.25,.5,-.25)));}vec3 r(vec3 c){float t=c.x-c.z;return vec3(t+c.y,c.x+c.z,t-c.y);}
vec3 N0(vec3 c){return vec3(c.r>=0.?min(c.r,400.):0.,c.g>=0.?min(c.g,400.):0.,c.b>=0.?min(c.b,400.):0.);}
vec3 T(vec3 c){c=N0(c);return c/(1.+max(c.r,max(c.g,c.b)));}vec3 I(vec3 c){return c/max(1.-max(c.r,max(c.g,c.b)),1e-3);}
vec3 bik(vec2 u){vec2 s=1./px,p=u*s,q=floor(p-.5)+.5,f=p-q;vec2 a=f*(-.5+f*(1.-.5*f)),b=1.+f*f*(-2.5+1.5*f),c=f*(.5+f*(2.-1.5*f)),d=f*f*(-.5+.5*f),e=b+c,g=c/e;vec2 u0=(q-1.)*px,u1=(q+g)*px,u2=(q+2.)*px;vec3 R=texture2D(hT,vec2(u1.x,u0.y)).rgb*e.x*a.y+texture2D(hT,vec2(u0.x,u1.y)).rgb*a.x*e.y+texture2D(hT,u1).rgb*e.x*e.y+texture2D(hT,vec2(u2.x,u1.y)).rgb*d.x*e.y+texture2D(hT,vec2(u1.x,u2.y)).rgb*e.x*d.y;float w=e.x*a.y+a.x*e.y+e.x*e.y+d.x*e.y+e.x*d.y;return max(R/w,0.);}
void main(){vec4 c4=texture2D(cT,U);vec3 c=T(c4.rgb),m1=vec3(0.),m2=vec3(0.);float zd=1e9;vec2 zu=U;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 u=U+vec2(i,j)*px;vec3 q=y(T(texture2D(cT,u).rgb));m1+=q;m2+=q*q;float d=texture2D(zT,u).r;if(d<zd){zd=d;zu=u;}}m1/=9.;m2/=9.;vec3 s=sqrt(max(m2-m1*m1,0.));
 vec4 vv=texture2D(vT,zu);vec2 v=vv.xy;if(vv.a<.5){/*gökyüzü: yalnız kamera dönüşü*/vec3 d=mat3(Vi)*gz(zu,1.);vec4 o=vpO*vec4(d,0.);v=(zu-tit)-(o.xy/o.w*.5+.5);}
 vec2 hu=U-v;if(ilk>.5||hu.x<0.||hu.y<0.||hu.x>1.||hu.y>1.){gl_FragColor=vec4(I(c),1.);return;}
 float hz=length(v/px);vec3 h=y(T(bik(hu))),yc=y(c);float g=mix(1.5,.9,clamp(hz*.1,0.,1.));if(c4.a<.9)g=1.1;vec3 e=s*g+1e-4,o=h-m1,k=abs(o/e);float mk=max(k.x,max(k.y,k.z));if(mk>1.)h=m1+o/mk;float al=mix(.06,.14,clamp(hz*.05,0.,1.));al=mix(al,.3,clamp((mk-1.)*.12,0.,1.)*.35);al=max(al,1./(say+1.));gl_FragColor=vec4(I(clamp(r(mix(h,yc,al)),0.,.999)),1.);}`,
hzt:`uniform sampler2D vT;uniform mat4 Vi,vpO;uniform vec2 tit;void main(){vec2 m=vec2(0.);float b=-1.;for(int j=0;j<6;j++)for(int i=0;i<6;i++){vec2 u=U+(vec2(i,j)/5.-.5)*px;vec4 q=texture2D(vT,u);vec2 v=q.xy;if(q.a<.5){vec3 d=mat3(Vi)*gz(u,1.);vec4 o=vpO*vec4(d,0.);v=(u-tit)-(o.xy/o.w*.5+.5);}float l=dot(v,v);if(l>b){b=l;m=v;}}gl_FragColor=vec4(m,0.,1.);}`,
kom:`uniform sampler2D vT;void main(){vec2 m=vec2(0.);float b=0.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 v=texture2D(vT,U+vec2(i,j)*px).xy;float l=dot(v,v);if(l>b){b=l;m=v;}}gl_FragColor=vec4(m,0.,1.);}`,
har:`uniform sampler2D cT,vT,kT,zT;uniform float ort,kare;uniform mat4 Vi,vpO;uniform vec2 tit;vec2 H(vec2 u){vec4 q=texture2D(vT,u);if(q.a<.5){vec3 d=mat3(Vi)*gz(u,1.);vec4 o=vpO*vec4(d,0.);return(u-tit)-(o.xy/o.w*.5+.5);}return q.xy;}
void main(){vec3 c=texture2D(cT,U).rgb;vec2 n=texture2D(kT,U+(hx(gl_FragCoord.xy+kare)-.5)*.6/vec2(textureSize(kT,0))).xy*ort;float l=length(n/px);if(l<1.){gl_FragColor=vec4(c,1.);return;}float mx=max(6.,.016/px.x);n*=min(1.,mx/l);float z=texture2D(zT,U).r;vec2 v0=H(U)*ort;float w0=1./max(length(v0/px),1.),T=w0;vec3 S=c*w0;float j=hx(gl_FragCoord.xy+kare*3.3)-.5;for(int i=0;i<11;i++){float t=(float(i)+.5+j)/11.-.5;vec2 u=U+n*t;vec2 v=H(u)*ort;float zy=texture2D(zT,u).r,d=abs(t)*l,vl=max(length(v/px),.5),vk=max(length(v0/px),.5);float on=clamp(1.+(z-zy)/(.03*z+.05),0.,1.),ar=clamp(1.+(zy-z)/(.03*z+.05),0.,1.);float w=on*clamp(1.-d/vl,0.,1.)+ar*clamp(1.-d/vk,0.,1.)+(1.-smoothstep(.95*vl,1.05*vl,d))*(1.-smoothstep(.95*vk,1.05*vk,d))*2.;T+=w;S+=texture2D(cT,u).rgb*w;}gl_FragColor=vec4(S/T,1.);}`,
// belgesel çekim için alan derinliği (yalnız sinema kamerasında)
net:`uniform sampler2D cT,zT;uniform float odak,acik,kare;float co(float z){return clamp(abs(1./odak-1./z)*acik,0.,1.);}void main(){float z=texture2D(zT,U).r,k=co(z);vec3 s=texture2D(cT,U).rgb;float w=1.;float fi=hx(gl_FragCoord.xy+kare*5.58)*6.28;for(int i=0;i<22;i++){float r=sqrt((float(i)+.5)/22.),a=float(i)*2.39996+fi;vec2 o=vec2(cos(a),sin(a))*r*.011;vec2 u=U+o*vec2(px.x/px.y,1.);float zz=texture2D(zT,u).r,kk=co(zz);if(zz>z)kk=min(kk,k);float g=smoothstep(r-.12,r+.02,kk);vec3 q=min(texture2D(cT,u).rgb,vec3(14.));s+=q*g;w+=g;}gl_FragColor=vec4(s/w,1.);}`,
as:`uniform sampler2D cT;uniform float ilk;vec3 N0(vec3 c){return vec3(c.r>=0.?min(c.r,400.):0.,c.g>=0.?min(c.g,400.):0.,c.b>=0.?min(c.b,400.):0.);}
vec3 k(vec2 o){vec3 c=min(N0(texture2D(cT,U+o*px*.5).rgb),vec3(80.));return ilk>.5?c/(1.+max(c.r,max(c.g,c.b))*.2):c;}void main(){vec3 c=k(vec2(0.))*.125;c+=(k(vec2(-2,-2))+k(vec2(2,-2))+k(vec2(-2,2))+k(vec2(2,2)))*.03125;c+=(k(vec2(0,-2))+k(vec2(-2,0))+k(vec2(2,0))+k(vec2(0,2)))*.0625;c+=(k(vec2(-1,-1))+k(vec2(1,-1))+k(vec2(-1,1))+k(vec2(1,1)))*.125;gl_FragColor=vec4(c,1.);}`,
yu:`uniform sampler2D cT,bT;uniform float kr;void main(){vec2 p2=px*2.;vec3 s=texture2D(bT,U).rgb*4.;s+=(texture2D(bT,U+vec2(p2.x,0.)).rgb+texture2D(bT,U-vec2(p2.x,0.)).rgb+texture2D(bT,U+vec2(0.,p2.y)).rgb+texture2D(bT,U-vec2(0.,p2.y)).rgb)*2.;s+=texture2D(bT,U+p2).rgb+texture2D(bT,U-p2).rgb+texture2D(bT,U+vec2(p2.x,-p2.y)).rgb+texture2D(bT,U+vec2(-p2.x,p2.y)).rgb;gl_FragColor=vec4(mix(texture2D(cT,U).rgb,s/16.,kr),1.);}`,
// göz uyumu: son ışıma karosunun ortalaması, yavaşça izlenir
poz:`uniform sampler2D cT,eT;uniform float hiz,ilk,hed,alt_,ust_;void main(){float s=0.,w=0.;for(int j=0;j<6;j++)for(int i=0;i<8;i++){vec2 u=(vec2(i,j)+.5)/vec2(8.,6.);float k=1.-.55*length(u-vec2(.5,.45));s+=k*log2(max(dot(texture2D(cT,u).rgb,vec3(.2126,.7152,.0722)),1e-4));w+=k;}float e=clamp(hed/exp2(s/w),alt_,ust_),o=texture2D(eT,vec2(.5)).r;gl_FragColor=vec4(ilk>.5?e:mix(o,e,hiz),0.,0.,1.);}`,
son:`uniform sampler2D cT,bT,eT;uniform float poz,isi,kare,kes,doy,kon,sol,vin;uniform vec3 den,gol_,isk;uniform vec4 teh;
vec3 agx(vec3 c){const mat3 m=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859);c=clamp((log2(max(m*c,1e-10))+12.47393)/16.5,0.,1.);vec3 a=c*c,b=a*a;return 15.5*b*a-40.14*b*c+31.96*b-6.868*a*c+.4298*a+.1191*c-.00232;}
vec3 agt(vec3 v){const mat3 m=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);return pow(max(m*v,0.),vec3(2.2));}
vec3 al(vec2 u){return mix(texture2D(cT,u).rgb,texture2D(bT,u).rgb,isi)*poz;}
vec3 cev(vec3 c){c=agx(c*den);c=pow(max(c,0.),vec3(kon));float l=dot(c,vec3(.2126,.7152,.0722));c=l+(c-l)*mix(doy*.82,doy,smoothstep(.08,.42,l));c+=mix(gol_,isk,smoothstep(.1,.75,l));c=agt(c)*1.06;c=mix(c,c*c*(3.-2.*min(c,1.)),.12);return clamp(mix(c*12.92,1.055*pow(max(c,1e-5),vec3(1./2.4))-.055,step(.0031308,c)),0.,1.);}
void main(){float E=texture2D(eT,vec2(.5)).r;vec3 c=cev(al(U)*E),n=cev(al(U+vec2(0.,px.y))*E),s=cev(al(U-vec2(0.,px.y))*E),e=cev(al(U+vec2(px.x,0.))*E),w=cev(al(U-vec2(px.x,0.))*E);vec3 mn=min(c,min(min(n,s),min(e,w))),mx=max(c,max(max(n,s),max(e,w)));vec3 a=sqrt(clamp(min(mn,1.-mx)/max(mx,1e-3),0.,1.));float k=-min(a.g,min(a.r,a.b))*kes;c=clamp((c+(n+s+e+w)*k)/(1.+4.*k),0.,1.);
 vec2 q=U-.5;float dq=dot(q,q);c*=1.-dq*vin;float l=dot(c,vec3(.3,.6,.1));c=mix(c,vec3(l)*vec3(.9,.75,.7),teh.x*smoothstep(.05,.5,dq));c*=1.-teh.x*.55*smoothstep(.08,.5,dq);float g=hx(gl_FragCoord.xy+fract(kare*.7548)*97.)-.5;c+=g*(.016*(1.-l)*sqrt(max(l,0.))+1./255.);gl_FragColor=vec4(c*(1.-sol),1.);}`};
const halton=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
export class Hatt{
 constructor(R,S,cam,gunes){Object.assign(this,{R,S,cam,gunes,kare:0,ilk:1,olcek:1,once:[],sonra:[]});this.ikinci=new THREE.Scene();
  this.ayar={ao:.95,ssr:1,mb:.9,taa:1,hac:1,net:0,odak:6,acik:.9,bloom:.05,poz:1,hed:.25,hiz:.05,altP:.2,ustP:6,sis:.004,ykS:38,taban:0,sisM:1,uzS:12,doy:1.1,kon:1.38,kes:.16,yr:.9,sol:0,vin:.26,teh:new THREE.Vector4(),den:new V3(1,1,1),gol_:new V3(0,.002,.006),isk:new V3(.006,.002,-.006),tonG:new V3(1,1,1),sisR:new V3(1,1,1),puy:new V3(),suA:new THREE.Vector4(0,0,0,-999),suE:new V3(.6,.12,.09),gd:1,k0:null,k1:null,o0:1,o1:1,kar:0,don:0,gT:null};
  this.q=new THREE.Mesh(new THREE.PlaneGeometry(2,2));this.q.frustumCulled=false;this.sc=new THREE.Scene();this.sc.add(this.q);this.sc.matrixAutoUpdate=false;this.oc=new THREE.Camera();
  this.U={Pi:{value:new M4()},P:{value:new M4()},yk:{value:.1},uz:{value:1000},Vi:{value:new M4()},vpO:{value:new M4()},tit:{value:new V2()}};this.M={};
  for(const k in F){const u={px:{value:new V2()}};for(const e of(ORT+F[k]).matchAll(/uniform (?:highp )?(\w+) ([^;]+);/g))for(const n0 of e[2].split(',')){const n=n0.trim();if(this.U[n])u[n]=this.U[n];else u[n]??={value:e[1]==='float'?0:null}}this.M[k]=new THREE.ShaderMaterial({vertexShader:VS,fragmentShader:ORT+F[k],uniforms:u,depthTest:false,depthWrite:false,blending:THREE.NoBlending,toneMapped:false})}}
 boyut(w,h){w=Math.max(16,Math.round(w*this.olcek));h=Math.max(16,Math.round(h*this.olcek));if(this.w===w&&this.h===h)return;this.sil();this.w=w;this.h=h;const t=(a,b,o={})=>new THREE.WebGLRenderTarget(Math.max(1,Math.ceil(a)),Math.max(1,Math.ceil(b)),{type:HF,depthBuffer:false,generateMipmaps:false,...o}),near={minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter},d=new THREE.DepthTexture(w,h,THREE.UnsignedIntType);d.minFilter=d.magFilter=THREE.NearestFilter;
  this.T={s:t(w,h,{depthBuffer:true,depthTexture:d,count:2}),z:t(w,h,{...near,type:THREE.FloatType,format:THREE.RedFormat}),z2:t(w/2,h/2,{...near,type:THREE.FloatType,format:THREE.RedFormat}),ao:t(w/2,h/2,near),ab:t(w/2,h/2,near),ssr:t(w/2,h/2),ha:t(w/3,h/3,near),hb:t(w/3,h/3),b:t(w,h),b2:t(w,h,{depthBuffer:true}),h0:t(w,h),h1:t(w,h),k:t(w/16,h/16,near),k2:t(w/16,h/16,near),m:t(w,h),n:t(w,h),e0:t(1,1,near),e1:t(1,1,near),a:[],y:[]};
  this.T.b2.depthTexture=d;this.T.s.textures[1].minFilter=this.T.s.textures[1].magFilter=THREE.NearestFilter;
  for(let i=0,a=w,b=h;i<6&&Math.min(a,b)>6;i++){a=Math.ceil(a/2);b=Math.ceil(b/2);this.T.a.push(t(a,b));this.T.y.push(t(a,b))}this.ilk=1}
 sil(){if(!this.T)return;this.T.b2.depthTexture=null;const f=x=>{x.depthTexture?.dispose();x.dispose()};for(const x of Object.values(this.T))Array.isArray(x)?x.forEach(f):f(x);this.T=null}
 g(k,h,u){const m=this.M[k];for(const n in u)if(m.uniforms[n])m.uniforms[n].value=u[n];m.uniforms.px.value.set(1/(h?.width||this.w),1/(h?.height||this.h));this.q.material=m;this.R.setRenderTarget(h);this.R.render(this.sc,this.oc)}
 ciz(dt=1/60,hedef=null){const{R,S,cam,T,ayar:a}=this;cam.updateMatrixWorld();cam.updateProjectionMatrix();const P0=cam.projectionMatrix.clone(),U=this.U,kare=this.kare%64;OU.kare.value=kare;OU.vp.value.multiplyMatrices(P0,cam.matrixWorldInverse);if(this.ilk)OU.vpO.value.copy(OU.vp.value);U.vpO.value.copy(OU.vpO.value);cam.getWorldPosition(OU.kam.value);
  let tx=0,ty=0;if(a.taa){const i=this.kare%16+1;tx=(halton(i,2)-.5)/this.w;ty=(halton(i,3)-.5)/this.h;cam.projectionMatrix.elements[8]-=tx*2;cam.projectionMatrix.elements[9]-=ty*2;cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert()}U.tit.value.set(tx,ty);
  U.P.value.copy(cam.projectionMatrix);U.Pi.value.copy(cam.projectionMatrixInverse);U.yk.value=cam.near;U.uz.value=cam.far;U.Vi.value.copy(cam.matrixWorld);R.toneMapping=THREE.NoToneMapping;R.autoClear=true;R.setClearColor(0,0);
  for(const f of this.once)f(dt);R.setRenderTarget(T.s);R.render(S,cam);const D=T.s.depthTexture,vT=T.s.textures[1],ren=T.s.textures[0];this.cag=R.info.render.calls;this.ucg=R.info.render.triangles;
  this.g('lin',T.z,{dT:D});this.g('lin',T.z2,{dT:D});const gY=OU.gY.value,gV=gY.clone().transformDirection(cam.matrixWorldInverse);
  if(a.ao){this.g('ao',T.ao,{zT:T.z2.texture,kare,yr:a.yr,olc:.5*P0.elements[5],gV});this.g('aob',T.ab,{aT:T.ao.texture})}
  if(a.ssr)this.g('ssr',T.ssr,{zT:T.z2.texture,cT:ren,vT,kare});else if(this.ilk){R.setRenderTarget(T.ssr);R.clear()}
  const L=this.gunes;if(a.hac&&L[0].shadow.map?.depthTexture&&L[1].shadow.map?.depthTexture&&L[2].shadow.map?.depthTexture){this.g('hac',T.ha,{zT:T.z2.texture,g0:L[0].shadow.map.depthTexture,g1:L[1].shadow.map.depthTexture,g2:L[2].shadow.map.depthTexture,m0:L[0].shadow.matrix,m1:L[1].shadow.matrix,m2:L[2].shadow.matrix,kp:OU.kam.value,kare,sis:a.sis,ykS:a.ykS,taban:a.taban,menz:150});this.g('hab',T.hb,{aT:T.ha.texture})}else{R.setRenderTarget(T.hb);R.clear()}
  this.g('bir',T.b,{cT:ren,zT:T.z.texture,aT:T.ab.texture,sT:T.ssr.texture,hT:T.hb.texture,gT:a.gT,k0:a.k0,k1:a.k1,o0:a.o0,o1:a.o1,kar:a.kar,don:a.don,kp:OU.kam.value,gy:gY,gr:OU.gR.value,tonG:a.tonG,sisR:a.sisR,puy:a.puy,gd:a.gd,sis:a.sis,ykS:a.ykS,taban:a.taban,sisM:a.sisM,uzS:a.uzS,aoG:a.ao,ssG:a.ssr,zmn:OU.zaman.value,suA:a.suA,suE:a.suE});
  // su ve saydamlar: opak görüntünün kopyasını kırılma ve yansıma için okur
  this.g('kop',T.b2,{cT:T.b.texture});R.autoClear=false;const sh=R.shadowMap.enabled,au=R.shadowMap.autoUpdate;R.shadowMap.autoUpdate=false;R.setRenderTarget(T.b2);R.render(this.ikinci,cam);R.autoClear=true;R.shadowMap.autoUpdate=au;
  let c=T.b2;const ort={Vi:cam.matrixWorld,vpO:U.vpO.value};
  if(a.taa){const[y,e]=this.kare&1?[T.h1,T.h0]:[T.h0,T.h1];this.g('taa',y,{cT:c.texture,hT:e.texture,vT,zT:T.z.texture,ilk:this.ilk,say:this.say=this.ilk?0:(this.say||0)+1});c=y}
  if(a.net){this.g('net',T.n,{cT:c.texture,zT:T.z.texture,odak:a.odak,acik:a.acik,kare});c=T.n}
  if(a.mb&&!this.ilk){this.g('hzt',T.k,{vT});this.g('kom',T.k2,{vT:T.k.texture});this.g('har',T.m,{cT:c.texture,vT,kT:T.k2.texture,zT:T.z.texture,ort:a.mb*Math.min(1.4,(1/60)/Math.max(dt,1/240))*.55,kare});c=T.m}
  const n=T.a.length;let e=c;for(let i=0;i<n;i++){this.g('as',T.a[i],{cT:e.texture,ilk:i?0:1});e=T.a[i]}for(let i=n-2;i>=0;i--){const b=i===n-2?T.a[n-1]:T.y[i+1];this.g('yu',T.y[i],{cT:T.a[i].texture,bT:b.texture,kr:.6})}
  const[ey,ee]=this.kare&1?[T.e1,T.e0]:[T.e0,T.e1];this.g('poz',ey,{cT:T.a[n-1].texture,eT:ee.texture,hiz:Math.min(1,a.hiz*dt*60),ilk:this.ilk,hed:a.hed,alt_:a.altP,ust_:a.ustP});
  this.g('son',hedef,{cT:c.texture,bT:T.y[0].texture,eT:ey.texture,poz:a.poz,isi:a.bloom,kare,kes:a.kes,doy:a.doy,kon:a.kon,den:a.den,gol_:a.gol_,isk:a.isk,sol:a.sol,vin:a.vin,teh:a.teh});
  if(!hedef)R.setRenderTarget(null);cam.projectionMatrix.copy(P0);cam.projectionMatrixInverse.copy(P0).invert();OU.vpO.value.copy(OU.vp.value);OU.zamanO.value=OU.zaman.value;this.kare++;this.ilk=0}
}
