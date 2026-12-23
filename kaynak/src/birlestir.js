// Birden çok açının birleştirilmesi: simetri düzlemi, fotoğrafların birbirine hizalanması, ağırlıklar
// Çerçeve: her fotoğrafın kamerası kendi çerçevesinde +x yönünde, yukarı +z
export const G=41,ug=(M,x,y,z,o)=>{o[0]=M[0]*x+M[1]*y+M[2]*z+M[3];o[1]=M[4]*x+M[5]*y+M[6]*z+M[7];o[2]=M[8]*x+M[9]*y+M[10]*z+M[11];return o};
export const BIR=[1,0,0,0,0,1,0,0,0,0,1,0];
export const carp=(A,B)=>{const R=[];for(let i=0;i<3;i++)for(let j=0;j<4;j++)R.push(A[i*4]*B[j]+A[i*4+1]*B[4+j]+A[i*4+2]*B[8+j]+(j===3?A[i*4+3]:0));return R};
// kaba ızgaradan üç doğrusal okuma
export const oku3=(g,x,y,z)=>{const s=(G-1)/2,X=(x+1)*s,Y=(y+1)*s,Z=(z+1)*s;if(!(X>=0&&Y>=0&&Z>=0&&X<G-1&&Y<G-1&&Z<G-1))return 3;const a=X|0,b=Y|0,c=Z|0,u=X-a,v=Y-b,w=Z-c,i=a+G*(b+G*c),q=G*G;return((g[i]*(1-u)+g[i+1]*u)*(1-v)+(g[i+G]*(1-u)+g[i+G+1]*u)*v)*(1-w)+((g[i+q]*(1-u)+g[i+q+1]*u)*(1-v)+(g[i+q+G]*(1-u)+g[i+q+G+1]*u)*v)*w};
export function hacim(g){const L=[],b=[9,9,9,-9,-9,-9],s=2/(G-1);for(let z=0;z<G;z++)for(let y=0;y<G;y++)for(let x=0;x<G;x++)if(g[x+G*(y+G*z)]<0){const p=[x*s-1,y*s-1,z*s-1];L.push(...p);for(let q=0;q<3;q++){b[q]=Math.min(b[q],p[q]);b[3+q]=Math.max(b[3+q],p[q])}}
  const n=L.length/3,m=[0,0,0];for(let i=0;i<n;i++)for(let q=0;q<3;q++)m[q]+=L[i*3+q]/n;return{L,n,b,m}}
const ortak=(H,g,M,o=[0,0,0])=>{let k=0;const{L,n}=H,ad=Math.max(1,n/5000|0);let t=0;for(let i=0;i<n;i+=ad){t++;ug(M,L[i*3],L[i*3+1],L[i*3+2],o);if(oku3(g,o[0],o[1],o[2])<0)k++}return k/(t||1)*n};
const kesisim=(A,g,B,M,s)=>{const i=ortak(A,g,M);return i/(A.n+B.n/(s*s*s)-i)};
// düşey simetri düzlemi: normali (cos a, sin a, 0), uzaklığı d
export const aynaM=(a,d)=>{const c=Math.cos(a),s=Math.sin(a);return[1-2*c*c,-2*c*s,0,2*d*c,-2*c*s,1-2*s*s,0,2*d*s,0,0,1,0]};
export function simetri(g,H,boyuna){let en={p:-1};/*araçlarda düzlem uzun eksen boyunca geçer*/let a1=0;if(boyuna){let a=0,b=0,c=0;for(let i=0;i<H.n;i++){const x=H.L[i*3]-H.m[0],y=H.L[i*3+1]-H.m[1];a+=x*x;b+=x*y;c+=y*y}a1=.5*Math.atan2(2*b,a-c)+Math.PI/2}const dene=(a,d)=>{const p=kesisim(H,g,H,aynaM(a,d),1);if(p>en.p)en={p,a,d}};const r=Math.PI/180;
  for(let a=0;a<180;a+=5){if(boyuna&&Math.abs(Math.cos(a*r-a1))<.86)continue;const d0=H.m[0]*Math.cos(a*r)+H.m[1]*Math.sin(a*r);for(const e of[-.05,0,.05])dene(a*r,d0+e)}
  for(const[da,dd]of[[2.5,.025],[1.2,.012],[.6,.006]])for(let t=0;t<3;t++){const{a,d}=en;for(const x of[-1,0,1])for(const y of[-1,0,1])if(x||y){const A=a+x*da*r,m=H.m[0]*(Math.cos(A)-Math.cos(a))+H.m[1]*(Math.sin(A)-Math.sin(a));dene(A,d+m+y*dd)}}return en}
// B fotoğrafının modelini A'nınkine oturtur: A noktası → B çerçevesi. f: dönüş, s: ölçek, l/z: boyuna ve yükseklik esnemesi (u yönünde), p/r: küçük eğimler
const kur=t=>{const cu=Math.cos(t.u),su=Math.sin(t.u),l=t.l-1,E=[1+l*cu*cu,l*cu*su,0,0,l*cu*su,1+l*su*su,0,0,0,0,t.z,0],c=Math.cos(t.f),s=Math.sin(t.f),D=[c,-s,0,0,s,c,0,0,0,0,1,0],P=[1,0,t.p,0,0,1,t.r,0,-t.p,-t.r,1,0],M=carp(P,carp(D,E));for(let q=0;q<12;q++)M[q]=q%4<3?M[q]*t.s:0;for(let q=0;q<3;q++)M[q*4+3]=t.b[q]-(M[q*4]*t.a[0]+M[q*4+1]*t.a[1]+M[q*4+2]*t.a[2]);return M};
export function hizala(gA,A,gB,B,sA,sB){const or=b=>[0,1,2].map(q=>(b[q]+b[q+3])/2),s0=(B.b[5]-B.b[2])/(A.b[5]-A.b[2]),L=[],simli=sA&&sB&&sA.p>.68&&sB.p>.68,u=sA?sA.a+Math.PI/2:0;const puan=t=>kesisim(A,gB,B,kur(t),t.s*Math.cbrt(t.z*t.l)),T=(f,k)=>({f,s:s0*k,z:1,l:1,p:0,r:0,u,a:or(A.b),b:or(B.b)});
  if(simli)for(const f of[sB.a-sA.a,sB.a-sA.a+Math.PI])for(const k of[.85,.95,1,1.05,1.15]){const t=T(f,k);L.push([puan(t),t])}else for(let f=0;f<360;f+=10)for(const k of[.9,1,1.1]){const t=T(f*Math.PI/180,k);L.push([puan(t),t])}
  L.sort((x,y)=>y[0]-x[0]);const S=[];for(const x of L){if(S.length>=4)break;if(S.every(y=>Math.abs(Math.atan2(Math.sin(x[1].f-y[1].f),Math.cos(x[1].f-y[1].f)))>.6))S.push(x)}
  const ince=x=>{let[p,t]=x;for(const k of[1,.5,.25,.12])for(let d=0;d<4;d++){let ok=false;for(const[e,v]of[[0,.05],[1,.05],[2,.04],['s',.06*t.s],['f',simli?.04:.12],['l',.06],['z',.06],['p',.05],['r',.05]])for(const y of[-1,1]){const n={...t,b:t.b.slice()};if(typeof e==='number')n.b[e]+=y*v*k;else n[e]+=y*v*k;if(n.z<.8||n.z>1.25||n.l<.8||n.l>1.25||Math.abs(n.p)>.22||Math.abs(n.r)>.22)continue;const q=puan(n);if(q>p+1e-4){p=q;t=n;ok=true}}if(!ok)break}return{p,M:kur(t),f:t.f,s:t.s,t}};
  return S.map(ince)}
export const ters=M=>{const[a,b,c,,d,e,f,,g,h,i]=M,D=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g),R=[(e*i-f*h)/D,(c*h-b*i)/D,(b*f-c*e)/D,0,(f*g-d*i)/D,(a*i-c*g)/D,(c*d-a*f)/D,0,(d*h-e*g)/D,(b*g-a*h)/D,(a*e-b*d)/D,0];for(let q=0;q<3;q++)R[q*4+3]=-(R[q*4]*M[3]+R[q*4+1]*M[7]+R[q*4+2]*M[11]);return R};
// kameranın yönü, ortak çerçevede
export const yonu=M=>{const T=ters(M),l=Math.hypot(T[0],T[4],T[8]);return[T[0]/l,T[4]/l,T[8]/l]};
