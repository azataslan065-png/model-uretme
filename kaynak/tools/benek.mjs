import {benekSil} from '../src/benek.js';
// küre: koyu yüzey, üstünde uzun beyaz şerit, 12 baklava benek
const n=390000,P=new Float32Array(n*3),C=new Float32Array(n*3),tip=new Uint8Array(n),R=.6,S=[];for(let i=0;i<12;i++){const a=i*.52,z=.25+.12*(i%3);S.push([Math.cos(a)*Math.sqrt(1-z*z)*R,Math.sin(a)*Math.sqrt(1-z*z)*R,z*R])}
for(let i=0;i<n;i++){const z=1-2*(i+.5)/n,r=Math.sqrt(1-z*z),a=i*2.399963;P[i*3]=R*r*Math.cos(a);P[i*3+1]=R*r*Math.sin(a);P[i*3+2]=R*z;let v=.12+.04*Math.sin(P[i*3]*9);if(Math.abs(P[i*3+2]+.2)<.03){v=.9;tip[i]=1}else for(const s of S){const d=Math.abs(P[i*3]-s[0])+Math.abs(P[i*3+1]-s[1])+Math.abs(P[i*3+2]-s[2]);if(d<.035){v+=.8*(1-d/.035);tip[i]=2}}C[i*3]=C[i*3+1]=C[i*3+2]=v}
const e=C.slice(),t=performance.now(),s=benekSil(P,C),dt=performance.now()-t;let mb=0,es=0,sb=0,dg=0;for(let i=0;i<n;i++){if(tip[i]==2){mb=Math.max(mb,C[i*3]);es=Math.max(es,e[i*3])}else if(tip[i]==1)sb=Math.max(sb,Math.abs(C[i*3]-e[i*3]));else dg=Math.max(dg,Math.abs(C[i*3]-e[i*3]))}
console.log({benek:s,ms:dt|0,'benek en parlak önce':es,'sonra':mb,'şerit değişimi':sb,'diğer değişim':dg})
