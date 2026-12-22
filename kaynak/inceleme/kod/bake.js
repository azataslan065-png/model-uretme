// PBR doku pişirici: taban renk, normal, pürüzlülük, metalik, AO, yükseklik
import * as THREE from "three";
const NOISE = `
float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
vec3 h33(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+7.1;a*=.5;}return s;}
vec2 cell(vec3 p){vec3 i=floor(p),f=fract(p);float a=9.,b=9.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int z=-1;z<=1;z++){vec3 g=vec3(x,y,z);vec3 r=g+h33(i+g)-f;float d=dot(r,r);if(d<a){b=a;a=d;}else if(d<b)b=d;}return sqrt(vec2(a,b));}
float ln(float d,float w){return exp(-d*d/(w*w));}
`;
const VS = `precision highp float;in vec2 uv;in vec3 position;in vec3 normal;in vec3 rest;in vec4 ma;in vec4 mb;out vec3 P;out vec3 R;out vec3 N;out vec4 A;out vec4 B;out vec2 U;uniform vec4 box;
void main(){P=position;R=rest;N=normal;A=ma;B=mb;U=uv;vec2 q=(uv-box.xy)/box.zw;gl_Position=vec4(q*2.-1.,0,1);}`;
const HEAD = `precision highp float;precision highp int;in vec3 P;in vec3 R;in vec3 N;in vec4 A;in vec4 B;in vec2 U;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;
uniform vec3 c1,c2,hairC;uniform float tone,age,red,freck,beard,brow,scalp,lipK,vein,mus,kind,seed,wear,rgh,met,scl;uniform vec3 lipC;${NOISE}`;
// A: dudak,kas(kaş),burun,yanak  B: kulak,çene,baş,ao
const SKIN =
  HEAD +
  `
void main(){vec3 p=R;float lx=clamp(1.-p.x*p.x/(.0268*.0268),0.,1.);float lt=.6612+.0112*lx*(1.-.10*exp(-p.x*p.x/.000012)),lb=.6612-.0128*lx;float lip=smoothstep(lt+.0007,lt-.0009,p.y)*smoothstep(lb-.0009,lb+.0012,p.y)*step(.05,p.z)*smoothstep(0.,.05,lx);float hd=B.z,ao=B.w;
 float x=abs(p.x);float old=smoothstep(.35,1.,age);
 vec3 col=c1;float m=fbm(p*38.),m2=fbm(p*140.+3.),m3=fbm(p*9.);
 col*=1.+(m-.5)*.34+(m2-.5)*.24+(m3-.5)*.22;
 float rd=A.w*.55+smoothstep(.2,.9,A.z)*.6+B.x*.55+(1.-hd)*smoothstep(.36,.46,x)*.35;
 float kn=(1.-hd)*(ln(p.y+.37,.05)*step(x,.3)+ln(x-.315,.03)*step(.2,p.y))*.35;
 col=mix(col,col*vec3(1.08,.72,.66),clamp((rd+kn)*(.35+red)*(.6+m*.8),0.,.8));
 col=mix(col,col*vec3(.86,.8,.86),hd*ln(p.y-.722,.012)*ln(x-.032,.02)*smoothstep(.1,.13,p.z)*(.45+old*.5));
 float sp=cell(p*230.+seed).x;float fr=smoothstep(.34,.12,sp)*step(.55,h13(floor(p*230.+seed)));
 col=mix(col,col*vec3(.72,.5,.36),fr*freck*smoothstep(.4,1.,hd)*step(.08,p.z));
 float as=smoothstep(.30,.1,cell(p*62.+seed).x)*step(.72,h13(floor(p*62.+5.)));col=mix(col,col*vec3(.68,.52,.42),as*old*.55);
 vec2 mo=cell(p*17.+seed*3.);col=mix(col,vec3(.12,.06,.04),smoothstep(.035,.02,mo.x)*.75*step(.35,h13(floor(p*17.+seed*3.))));
 col=mix(col,mix(col,lipC,.95)*(.92+.16*m2),lip*lipK);
 // yükseklik (metre)
 vec2 c=cell(p*1050.);vec2 cc=cell(p*520.+2.);float face=smoothstep(.3,1.,hd)*(1.-lip);
 float h=(smoothstep(0.,.55,c.x)*.00005+smoothstep(0.,.5,cc.x)*.00008*face)*(1.+old*.7)+(m2-.5)*.00016;
 float wn=(fbm(p*30.)-.5)*.012;
 float fh=hd*smoothstep(.1,.125,p.z)*smoothstep(.758,.77,p.y)*smoothstep(.815,.80,p.y)*smoothstep(.055,.03,x);
 h-=fh*pow(.5+.5*sin((p.y+wn)*820.),5.)*.0011*old;
 float crow=hd*ln(x-.062,.011)*ln(p.y-.728,.014);h-=crow*pow(.5+.5*sin(((p.y-.728)*(1.+30.*(x-.05))+wn*.6)*1300.),4.)*.0009*old;
 float nl=hd*ln(x-(.024+(.70-p.y)*.35),.0032)*smoothstep(.645,.66,p.y)*smoothstep(.70,.69,p.y)*step(.1,p.z);h-=nl*.0016*(.12+old);
 h-=smoothstep(.56,.575,p.y)*smoothstep(.64,.62,p.y)*pow(.5+.5*sin((p.y+wn)*420.),8.)*.0009*(.15+old);
 h-=old*(1.-lip)*abs(fbm(p*vec3(120.,210.,120.))-.5)*.0011*smoothstep(.45,1.,age);
 h-=lip*pow(.5+.5*sin((p.x+wn*.12)*3400.),2.)*.00016;
 float arm=(1.-hd)*smoothstep(.31,.36,x)*step(.1,p.y);float vv=abs(fbm(p*vec3(26.,26.,26.)+11.)-.5);float ve=smoothstep(.03,.0,vv)*arm;h+=ve*.0007*vein;col=mix(col,col*vec3(.86,.93,1.),ve*vein*.35);
 // saç dipleri
 float strand=fbm(vec3(p.x*900.,p.y*260.,p.z*900.));float hy=p.z>.09?mix(.784,.797,smoothstep(.09,.135,p.z)):p.z>.06?mix(.748,.784,(p.z-.06)/.03):p.z>.02?mix(.70,.748,(p.z-.02)/.04):mix(.652,.70,clamp((p.z+.04)/.06,0.,1.));
 float sc=smoothstep(hy-.004,hy+.012,p.y+(m-.5)*.016)*smoothstep(.55,.85,hd)*(1.-smoothstep(.3,.6,B.x));
 col=mix(col,hairC*(.45+.55*strand),sc*mix(scalp*(.7+.3*strand),1.,smoothstep(.9,.94,scalp)));
 float jl=smoothstep(.55,.9,hd+B.y)*smoothstep(.708-.35*(.09-p.z)*step(p.z,.09),.672,p.y+(x>.045?-.012:.0))*smoothstep(.575,.60,p.y)*smoothstep(.035,.06,p.z)*(1.-smoothstep(.12,.35,A.x));
 float mst=ln(p.y-.679,.0075)*smoothstep(.032,.024,x)*step(.13,p.z)*(1.-lip);
 jl=max(jl*(1.-smoothstep(.055,.03,x)*smoothstep(.664,.676,p.y)*(1.-mst)),mst)*(1.-B.x);
 col=mix(col,hairC*(.6+.6*strand),clamp(jl*beard*(.35+.75*strand),0.,.93));
 float bx=clamp((x-.014)/.04,0.,1.);float by=.7445+.0058*sin(bx*2.6)-.005*bx*bx;float br=ln(p.y-by,mix(.0048,.0022,bx))*smoothstep(.010,.016,x)*smoothstep(.058,.049,x)*step(.09,p.z)*step(.3,hd);
 col=mix(col,hairC*(.5+.5*strand),clamp(br*brow*(.55+.7*strand),0.,.92));
 float rough=mix(.56,.44,smoothstep(.4,1.,hd)*smoothstep(.03,.0,x))+(m2-.5)*.12+old*.05;rough=mix(rough,.36,lip);rough=mix(rough,.85,sc*scalp);
 o0=vec4(clamp(col,0.,1.),1.);o1=vec4(h,rough,0.,mix(.35,1.,ao));}`;
// kind:0 pamuk 1 kot 2 örgü 3 deri 4 yün/kapüşon 5 spor teknik 6 ayakkabı 7 takım kumaşı 8 desen çizgili 9 düz
const CLOTH =
  HEAD +
  `
void main(){vec3 p=P;float s=1.;vec3 col=c1;float h=0.,rough=.86,mt=0.;
 float u=(abs(N.x)>abs(N.z)?p.z:p.x),v=p.y;float n1=fbm(p*8.+seed),n2=fbm(p*60.+seed),n3=fbm(p*300.);
 float arm=smoothstep(.17,.24,abs(R.x))*step(.1,R.y);
 float fold=0.;{vec3 q=p*vec3(9.,arm>.5?20.:7.,9.)+seed;float f=fbm(q*.8+fbm(q*.5)*2.2);fold=1.-abs(f-.5)*2.6;fold=max(fold,0.);fold=fold*fold*smoothstep(.35,.65,vn(q*.6+4.));
  float el=ln(length(vec2(abs(R.x)-.31,R.y-.35)),.09)+ln(R.y+.37,.10)*step(R.y,-.2)+ln(R.y-.05,.10)*.8+ln(abs(R.x)-.17,.05)*step(.3,R.y)*.7;
  h+=fold*(.0022+.0055*clamp(el,0.,1.2))*wear;}
 int k=int(kind+.5);
 if(k==0){h+=sin(u*5200.)*.00004+sin(v*3800.)*.00004+(n3-.5)*.00012;col*=.985+.03*n2;}
 else if(k==1){float tw=sin((u+v)*3600.);h+=tw*.00009+(n3-.5)*.0001;float fade=clamp(ln(R.y+.18,.16)*smoothstep(.02,.09,R.z)+ln(R.y+.37,.05)*.5+fold*.4,0.,1.);col=mix(col,min(col*1.9+.09,vec3(1)),fade*.55*(.4+n1));col*=.86+.16*tw+.2*(n2-.5);
  float sm=ln(R.z-.02,.0035)*step(R.y,.1);h+=sm*.0009;col=mix(col,col*.6,sm*.35);rough=.9;}
 else if(k==2){float a=sin(u*900.),b=sin(v*620.+abs(a)*2.2);h+=(a*.5+b)*.00055;col*=.86+.14*b+.1*(n2-.5);rough=.95;}
 else if(k==3){vec2 c=cell(p*420.);h+=smoothstep(0.,.35,c.y-c.x)*.00022+(n2-.5)*.0005;col*=.78+.34*n1+.1*smoothstep(0.,.3,c.y-c.x);rough=.42+.2*n2;}
 else if(k==4){h+=(n3-.5)*.0005+(n2-.5)*.0004;col*=.92+.16*n3;rough=.96;}
 else if(k==5){vec2 g=fract(vec2(u,v)*420.)-.5;h-=smoothstep(.3,.15,length(g))*.00025;col*=.98;rough=.6;float st=step(.12,abs(R.x))*step(.2,R.y);col=mix(col,c2,ln(R.z-.03,.012)*step(R.y,.2)+ln(R.z-.01,.014)*arm);}
 else if(k==6){float sole=smoothstep(scl+.006,scl+.002,p.y);col=mix(col*(.9+.2*n2),c2*(.92+.1*n2),sole);h+=mix((n3-.5)*.0002,sin(p.y*2400.)*.0002*step(.0,p.y),sole);float la=smoothstep(.02,.0,abs(fract(R.z*34.)-.5)-.2)*step(R.y,-.70)*smoothstep(.03,.05,R.z)*smoothstep(.115,.10,R.z)*smoothstep(.028,.018,abs(abs(R.x)-.215-R.z*.06))*step(-.775,R.y)*(1.-sole);col=mix(col,c2,la);h+=la*.0011;rough=mix(.72,.8,sole);}
 else if(k==7){float tw=sin((u*.8+v)*5200.);h+=tw*.00004;col*=.95+.05*tw+.08*(n2-.5);float ps=smoothstep(.96,1.,sin(u*420.));col=mix(col,col*1.35+.02,ps*.35);rough=.78;}
 else if(k==8){float s1=smoothstep(-.12,.12,sin(v*150.));col=mix(c1,c2,s1)*(.95+.1*n2);h+=(n3-.5)*.00015;}
 else {h+=(n3-.5)*.0001;}
 float ed=1.;o0=vec4(clamp(col,0.,1.)*1.,1.);o1=vec4(h,clamp(rough+rgh+(n2-.5)*.08,.05,1.),met,clamp(1.-.12*fold*wear,0.,1.)*mix(.6,1.,B.w));}`;
const FSV = `precision highp float;in vec3 position;out vec2 U;void main(){U=position.xy*.5+.5;gl_Position=vec4(position.xy,0,1);}`;
const DIL = `precision highp float;in vec2 U;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;uniform sampler2D t0,t1;uniform float px;void main(){vec4 a=texture(t0,U),b=texture(t1,U);if(a.a<.5){float n=0.;vec4 s=vec4(0),r=vec4(0);for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec2 q=U+vec2(x,y)*px;vec4 c=texture(t0,q);if(c.a>.5){s+=c;r+=texture(t1,q);n+=1.;}}if(n>0.){a=vec4(s.rgb/n,1.);b=r/n;}}o0=a;o1=b;}`;
const OUTF = `precision highp float;in vec2 U;out vec4 o;uniform sampler2D t0,t1;uniform float px,mode,mpt,ns;
void main(){vec4 a=texture(t0,U),b=texture(t1,U);if(mode<.5){vec3 c=a.rgb;c=mix(c*12.92,1.055*pow(max(c,vec3(0)),vec3(1./2.4))-.055,step(.0031308,c));o=vec4(c,1);}
 else if(mode<1.5){float l=texture(t1,U-vec2(px,0)).r,r=texture(t1,U+vec2(px,0)).r,d=texture(t1,U-vec2(0,px)).r,u=texture(t1,U+vec2(0,px)).r;vec3 n=normalize(vec3((l-r)*ns/mpt,(u-d)*ns/mpt,2.));o=vec4(n*.5+.5,1);}
 else if(mode<2.5)o=vec4(b.a,b.g,b.b,1);else o=vec4(vec3(clamp(.5+b.r*120.,0.,1.)),1);}`;
let R = null,
  own = null;
export function initBaker() {
  if (R) return R;
  const c = document.createElement("canvas");
  R = new THREE.WebGLRenderer({ canvas: c, antialias: false });
  R.setSize(4, 4);
  R.outputColorSpace = THREE.LinearSRGBColorSpace;
  own = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  return R;
}
const mat = (v, f, u) =>
  new THREE.RawShaderMaterial({
    glslVersion: THREE.GLSL3,
    vertexShader: v,
    fragmentShader: f,
    uniforms: u,
    depthTest: false,
    depthWrite: false,
    side: THREE.DoubleSide,
  });
const M = {};
const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2));
quad.frustumCulled = false;
// geo: uv,position,normal,rest,ma,mb   opt: {type,size,uniforms,box,want}
export async function bake(geo, opt) {
  initBaker();
  const S = Math.min(opt.size, R.capabilities.maxTextureSize);
  const D = {
    c1: [1, 1, 1],
    c2: [1, 1, 1],
    hairC: [0.1, 0.1, 0.1],
    lipC: [0.6, 0.2, 0.2],
    tone: 0,
    age: 0,
    red: 0.3,
    freck: 0,
    beard: 0,
    brow: 1,
    scalp: 0,
    lipK: 0.8,
    vein: 0.3,
    mus: 0,
    kind: 0,
    seed: 1,
    wear: 1,
    rgh: 0,
    met: 0,
    scl: 0,
    ...opt.u,
  };
  const key = opt.type;
  if (!M[key]) {
    const u = { box: { value: new THREE.Vector4() } };
    for (const k in D) u[k] = { value: Array.isArray(D[k]) ? new THREE.Vector3() : 0 };
    M[key] = mat(VS, key === "skin" ? SKIN : CLOTH, u);
  }
  const m = M[key];
  for (const k in D)
    if (m.uniforms[k]) Array.isArray(D[k]) ? m.uniforms[k].value.set(...D[k]) : (m.uniforms[k].value = D[k]);
  m.uniforms.box.value.set(...(opt.box || [0, 0, 1, 1]));
  const mk = () =>
    new THREE.WebGLRenderTarget(S, S, {
      count: 2,
      type: THREE.HalfFloatType,
      format: THREE.RGBAFormat,
      minFilter: THREE.NearestFilter,
      magFilter: THREE.NearestFilter,
      depthBuffer: false,
      generateMipmaps: false,
    });
  let a = mk(),
    b = mk();
  const sc = new THREE.Scene(),
    ms = new THREE.Mesh(geo, m);
  ms.frustumCulled = false;
  sc.add(ms);
  R.setClearColor(0, 0);
  R.setRenderTarget(a);
  R.clear();
  R.render(sc, own);
  M.dil ||= mat(FSV, DIL, { t0: { value: null }, t1: { value: null }, px: { value: 0 } });
  M.out ||= mat(FSV, OUTF, {
    t0: { value: null },
    t1: { value: null },
    px: { value: 0 },
    mode: { value: 0 },
    mpt: { value: 1 },
    ns: { value: 1 },
  });
  const qs = new THREE.Scene();
  qs.add(quad);
  quad.material = M.dil;
  M.dil.uniforms.px.value = 1 / S;
  for (let i = 0; i < (S > 2048 ? 8 : 6); i++) {
    M.dil.uniforms.t0.value = a.textures[0];
    M.dil.uniforms.t1.value = a.textures[1];
    R.setRenderTarget(b);
    R.clear();
    R.render(qs, own);
    [a, b] = [b, a];
  }
  b.dispose();
  const o = new THREE.WebGLRenderTarget(S, S, { depthBuffer: false, generateMipmaps: false });
  quad.material = M.out;
  const U = M.out.uniforms;
  U.t0.value = a.textures[0];
  U.t1.value = a.textures[1];
  U.px.value = 1 / S;
  U.mpt.value = opt.mpu / S;
  U.ns.value = opt.ns || 1;
  const res = {};
  const names = ["map", "normal", "orm", "height"];
  for (let i = 0; i < 4; i++) {
    if (i === 3 && !opt.height) break;
    U.mode.value = i;
    R.setRenderTarget(o);
    R.render(qs, own);
    const px = new Uint8Array(S * S * 4);
    R.readRenderTargetPixels(o, 0, 0, S, S, px);
    const c = document.createElement("canvas");
    c.width = c.height = S;
    const id = new ImageData(new Uint8ClampedArray(px.buffer), S, S);
    c.getContext("2d").putImageData(id, 0, 0);
    const t = new THREE.CanvasTexture(c);
    t.flipY = false;
    t.colorSpace = i === 0 ? THREE.SRGBColorSpace : THREE.NoColorSpace;
    t.anisotropy = 8;
    t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping;
    t.userData.mimeType = "image/jpeg";
    res[names[i]] = t;
    await new Promise((r) => setTimeout(r));
  }
  a.dispose();
  o.dispose();
  R.setRenderTarget(null);
  return res;
}

// ---------- döşenebilir PBR malzemeler ----------
const TILE = `precision highp float;precision highp int;in vec2 U;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;uniform float kind,seed;uniform vec3 c1,c2;
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031+seed*.017);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float pn(vec2 p,vec2 r){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(mod(i,r)),h2(mod(i+vec2(1,0),r)),f.x),mix(h2(mod(i+vec2(0,1),r)),h2(mod(i+vec2(1,1),r)),f.x),f.y);}
float fb(vec2 u,vec2 r){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*pn(u*r,r);r*=2.;a*=.5;}return s/.97;}
vec3 ce(vec2 u,vec2 r){vec2 p=u*r,i=floor(p),f=fract(p);float a=9.,b=9.,k=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec2 g=vec2(x,y),c=mod(i+g,r);vec2 o=vec2(h2(c),h2(c+17.3));float d=length(g+o-f);if(d<a){b=a;a=d;k=h2(c+5.1);}else if(d<b)b=d;}return vec3(a,b,k);}
void main(){int k=int(kind+.5);vec2 u=U;float a=fb(u,vec2(4)),b=fb(u,vec2(24)),c=pn(u*256.,vec2(256));vec3 col=c1;float h=0.,ro=.6,me=0.,ao=1.;
 if(k==1){float s=pn(u*vec2(512,6),vec2(512,6));h=(s-.5)*.00012;col*=.92+.12*s;ro=.32+.12*a;me=1.;}
 else if(k==2||k==16){float n=k==2?5.:1.;float r=floor(u.x*n);float fx=fract(u.x*n);float o=h2(vec2(r,3.));vec2 w=vec2(u.x,fract(u.y+o));float g=fb(w,vec2(26,3));float ring=.5+.5*sin((g*7.+w.x*n*9.+o*6.)*3.);float fi=pn(w*vec2(300,14),vec2(300,14));col=mix(c1,c2,ring*.55+fi*.3)*(.84+.26*o*step(1.5,n)+.1*a);h=(fi-.5)*.0005+ring*.0002;ro=.5+.2*fi;if(k==2){float e=min(fx,1.-fx)/n;float gp=smoothstep(.0035,.0008,e);h-=gp*.003;col*=1.-.65*gp;ao=1.-.6*gp;}}
 else if(k==3){vec2 q=u*vec2(4.,12.);q.x+=.5*mod(floor(q.y),2.);vec2 i=mod(floor(q),vec2(4,12)),f=fract(q);vec2 e=min(f,1.-f)*vec2(.25,.0833);float m=smoothstep(.004,.0075,min(e.x,e.y)+(b-.5)*.004);float r=h2(i);col=mix(c2*(.85+.3*b),c1*(.72+.5*r)*(.82+.36*b),m);h=m*.006+(b-.5)*.002+(c-.5)*.0007;ro=.88;ao=mix(.6,1.,m);}
 else if(k==4){float p=smoothstep(.16,.05,ce(u,vec2(40)).x);col*=.82+.3*a+.12*(b-.5);col*=1.-.3*p;h=(b-.5)*.0012-p*.0012+(c-.5)*.0003;ro=.9;}
 else if(k==5){vec2 w=u+vec2((fb(u,vec2(6))-.5)*.10,0.);vec3 q=ce(w,vec2(9,4));float r=smoothstep(.02,.32,q.y-q.x);col=mix(c2,c1,r)*(.7+.55*b);h=r*.012+(b-.5)*.004;ro=.95;ao=mix(.45,1.,r);}
 else if(k==6){vec3 q=ce(u+(a-.5)*.12,vec2(6));float cr=smoothstep(.0,.07,q.y-q.x);col=mix(c1,c2,smoothstep(.35,.7,a))*(.72+.5*b);h=(a-.5)*.03+(b-.5)*.010+cr*.004;col*=mix(.62,1.,cr);ro=.9;ao=mix(.6,1.,cr);}
 else if(k==7){vec2 q=u*vec2(5.,4.);vec2 i=mod(floor(q),vec2(5,4)),f=fract(q);float r=h2(i);float cy=sqrt(max(0.,1.-pow(f.x*2.-1.,2.)));h=cy*.03+(1.-f.y)*.02;col=mix(c1,c2,r*.6)*(.78+.35*b)*(.55+.45*cy);col*=mix(.55,1.,smoothstep(1.,.88,f.y));ro=.85;ao=.5+.5*cy;}
 else if(k==8){float g=pn(u*vec2(220,90),vec2(220,90));col=mix(c1,c2,g*.7+a*.4)*(.7+.5*g);h=g*.012;ro=1.;}
 else if(k==9){float w=smoothstep(.60,.68,a+(b-.5)*.35);float ed=smoothstep(.54,.62,a+(b-.5)*.35)-w;col=mix(c1*(.92+.12*b),c2*(.6+.7*b),w);col=mix(col,col*.6,ed*.5);h=-w*.0009+(b-.5)*.0002+w*(c-.5)*.0008;ro=mix(.42+.12*b,.9,w);me=mix(.25,.35,w);}
 else if(k==10){vec2 q=u*64.;float s=sin(q.x*6.2832),t=sin(q.y*6.2832);h=(s*t)*.0004+(c-.5)*.0002;col=mix(c1,c2,smoothstep(.45,.6,a)*.25)*(.86+.14*s*t+.1*b);ro=.95;}
 else if(k==11){h=(c-.5)*.0002;col*=.85+.3*b;ro=.82;}
 else if(k==12){float s=ce(u,vec2(90)).z;col*=.62+.7*s*c+.2*a;h=(c-.5)*.0025;ro=.95;}
 else if(k==13){h=(b-.5)*.0016+(c-.5)*.0005;col*=.94+.1*a;ro=.92;}
 else if(k==14){vec2 q=u*vec2(26.,26.);q.x+=.5*mod(floor(q.y),2.);vec2 i=mod(floor(q),vec2(26)),f=fract(q)-.5;float d=length(f*vec2(1.,.9)+vec2(0,.12));float s=smoothstep(.55,.3,d);h=s*.0014;col=mix(c1*.62,mix(c1,c2,h2(i)*.6),s);ro=.38;ao=.7+.3*s;}
 else if(k==15){vec2 g=vec2(4);vec2 i=floor(u*g),f=fract(u*g);float r=h2(i);vec2 s=r>.6?vec2(2,1):r>.3?vec2(1,2):vec2(1);f=fract(f*s);vec2 e=min(f,1.-f)/s/g;float ln=smoothstep(.0045,.0015,min(e.x,e.y));float bo=smoothstep(.007,.004,length((min(f,1.-f)-.09)/s/g*1.));col=mix(c1,c2,step(.72,h2(i+floor(fract(u*g)*s)+9.)))*(.88+.16*b);h=-ln*.004+bo*.0012;col*=1.-.7*ln;ro=.42+.2*b;me=.75;ao=1.-.5*ln;}
 else if(k==17){vec3 q=ce(u,vec2(70));h=smoothstep(0.,.3,q.y-q.x)*.0005+(b-.5)*.0006;col*=.8+.3*a;ro=.48+.15*b;}
 else if(k==19){float s=sin(u.x*6.2832*14.);h=s*.012;col*=.86+.12*s+.1*b;ro=.45;me=.7;ao=.8+.2*s;}
 else if(k==20){vec2 q=u*vec2(4.);vec2 f=fract(q);float e=min(min(f.x,1.-f.x),min(f.y,1.-f.y));float m=smoothstep(.012,.03,e);col=mix(c2,c1*(.9+.15*h2(mod(floor(q),4.))),m)*(.92+.12*b);h=m*.002;ro=mix(.9,.3,m);}
 else if(k==21){vec2 w=vec2(u.x+(fb(u,vec2(5))-.5)*.06,u.y);float f1=pn(w*vec2(150,16),vec2(150,16)),f2=pn(w*vec2(330,34)+3.,vec2(330,34));float f=f1*.6+f2*.4;col=mix(c1,c2,smoothstep(.45,.75,a)*.55+(1.-f)*.3)*(.66+.62*f);h=f*.0022;ro=.88;ao=.65+.35*f;}
 else {col*=.97+.05*b;ro=.45;}
 o0=vec4(clamp(col,0.,1.),1);o1=vec4(h,clamp(ro,.05,1.),me,ao);}`;
let TM = null;
export async function tile({ kind, c1 = [1, 1, 1], c2 = [0.5, 0.5, 0.5], size = 1024, m = 1, seed = 1 }) {
  initBaker();
  TM ||= mat(FSV, TILE, {
    kind: { value: 0 },
    seed: { value: 1 },
    c1: { value: new THREE.Vector3() },
    c2: { value: new THREE.Vector3() },
  });
  TM.uniforms.kind.value = kind;
  TM.uniforms.seed.value = seed;
  TM.uniforms.c1.value.set(...c1);
  TM.uniforms.c2.value.set(...c2);
  const S = size,
    a = new THREE.WebGLRenderTarget(S, S, {
      count: 2,
      type: THREE.HalfFloatType,
      minFilter: THREE.NearestFilter,
      magFilter: THREE.NearestFilter,
      wrapS: THREE.RepeatWrapping,
      wrapT: THREE.RepeatWrapping,
      depthBuffer: false,
      generateMipmaps: false,
    }),
    qs = new THREE.Scene();
  qs.add(quad);
  quad.material = TM;
  R.setRenderTarget(a);
  R.render(qs, own);
  M.out ||= mat(FSV, OUTF, {
    t0: { value: null },
    t1: { value: null },
    px: { value: 0 },
    mode: { value: 0 },
    mpt: { value: 1 },
    ns: { value: 1 },
  });
  const o = new THREE.WebGLRenderTarget(S, S, { depthBuffer: false, generateMipmaps: false });
  quad.material = M.out;
  const U = M.out.uniforms;
  U.t0.value = a.textures[0];
  U.t1.value = a.textures[1];
  U.px.value = 1 / S;
  U.mpt.value = m / S;
  U.ns.value = 1;
  const res = {};
  for (const [i, n] of ["map", "normal", "orm"].entries()) {
    U.mode.value = i;
    R.setRenderTarget(o);
    R.render(qs, own);
    const px = new Uint8Array(S * S * 4);
    R.readRenderTargetPixels(o, 0, 0, S, S, px);
    const c = document.createElement("canvas");
    c.width = c.height = S;
    c.getContext("2d").putImageData(new ImageData(new Uint8ClampedArray(px.buffer), S, S), 0, 0);
    const t = new THREE.CanvasTexture(c);
    t.flipY = false;
    t.colorSpace = i ? THREE.NoColorSpace : THREE.SRGBColorSpace;
    t.anisotropy = 8;
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.userData.mimeType = "image/jpeg";
    res[n] = t;
    await new Promise((r) => setTimeout(r));
  }
  a.dispose();
  o.dispose();
  R.setRenderTarget(null);
  return res;
}
