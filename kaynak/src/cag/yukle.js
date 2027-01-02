// veri indirme: depo klasörü, tekrar deneme, önbellek
import * as THREE from 'three';import{GLTFLoader}from'three/examples/jsm/loaders/GLTFLoader.js';import{MeshoptDecoder}from'three/examples/jsm/libs/meshopt_decoder.module.js';
export const kok=()=>window.CAG_KOK||'veri/';
// Jura modelleri site dışında, ayrı dalda durur (site boyutu sınırı)
const RAW2='https://raw.githubusercontent.com/azataslan065-png/model-uretme/cag-jura/';export const adres=y=>y.startsWith('c2/')?(window.CAG2_KOK??(/github\.io$/.test(location.hostname)?RAW2:kok()))+y:kok()+y;
export async function al(y){for(let i=0;;i++)try{const r=await fetch(adres(y),{cache:i?'reload':'default'});if(!r.ok)throw Error(r.status+' '+y);return await r.arrayBuffer()}catch(e){if(i>=3)throw e;await new Promise(r=>setTimeout(r,700*(i+1)))}}
export const json=async y=>JSON.parse(new TextDecoder().decode(await al(y)));
export const ac=async b=>new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
export const resim=async(y,o={})=>createImageBitmap(new Blob([await al(y)],{type:'image/webp'}),{premultiplyAlpha:'none',colorSpaceConversion:'none',...o});
export async function piksel(y,boy){const b=await resim(y),w=boy||b.width,h=boy?Math.round(b.height*boy/b.width):b.height,c=new OffscreenCanvas(w,h),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(b,0,0,w,h);b.close?.();return{w,h,d:x.getImageData(0,0,w,h).data}}
export async function doku(y,{renk=false,tekrar=true,ani=8,cevir=false}={}){const t=new THREE.Texture(await resim(y,cevir?{imageOrientation:'flipY'}:{}));t.flipY=false;if(tekrar)t.wrapS=t.wrapT=THREE.RepeatWrapping;if(renk)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=ani;t.needsUpdate=true;t.name=y;return t}
const GB=new Map();export const glb=y=>{if(!GB.has(y))GB.set(y,al(y).then(b=>new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(b,'')));return GB.get(y)};
export function sayac(t){let a=t>>>0;const f=()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296};f.a=(x,y)=>x+(y-x)*f();return f}
export const mix=(a,b,t)=>a+(b-a)*t,kis=(x,a=0,b=1)=>x<a?a:x>b?b:x,ss=(a,b,x)=>{const t=kis((x-a)/(b-a));return t*t*(3-2*t)};
