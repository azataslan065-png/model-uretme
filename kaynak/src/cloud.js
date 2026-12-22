// Ücretsiz bulut üretimi (Hugging Face Spaces, ZeroGPU)
import {Client,handle_file} from '@gradio/client';
export const SP={img:'black-forest-labs/FLUX.2-klein-4B',img2:'Tongyi-MAI/Z-Image-Turbo',tre:'microsoft/TRELLIS.2',mv:'tencent/Hunyuan3D-2mv'};
let token=null;export const setToken=t=>{token=t||null;con.clear()};const con=new Map();
async function client(s){if(!con.has(s))con.set(s,Client.connect(s,{...(token?{token,hf_token:token}:{}),events:['status','data']}).catch(e=>{con.delete(s);throw e}));return con.get(s)}
export function trErr(e){const m=String(e?.message||e?.title||e||'');let x;
  if(/exceeded your|quota|runs limit/i.test(m)){x=m.match(/(?:in|after)\s+(\d+:\d+:\d+|\d+\s*\w+)/i);return `Bugünkü ücretsiz GPU kotan doldu.${x?` ${x[1]} sonra yenilenir.`:' İlk kullanımından 24 saat sonra yenilenir.'}${token?'':' Ayarlar bölümüne ücretsiz Hugging Face anahtarını eklersen kotan artar.'}`}
  if(/401|403|unauthor|invalid.*token/i.test(m))return'Hugging Face anahtarı kabul edilmedi. Ayarlar bölümünden kontrol et.';
  if(/paused|sleep|not running|could not (get|resolve)|metadata|503|502|building/i.test(m))return'Ücretsiz motor şu an kapalı veya uyanıyor. Birkaç dakika sonra yeniden dene.';
  if(/no gpu|queue|timeout|timed out/i.test(m))return'Boş GPU bulunamadı, sıra çok uzun. Biraz sonra yeniden dene.';
  if(/fetch|network/i.test(m)||(typeof navigator!=='undefined'&&!navigator.onLine))return'Buluta ulaşılamadı. İnternet bağlantını kontrol et.';
  return'Bulut motoru hata verdi: '+(m||'ayrıntı vermedi').slice(0,160)}
async function call(space,ep,args,st,signal){const c=await client(space);const job=c.submit(ep,args);const stop=()=>job.cancel?.();signal?.addEventListener('abort',stop);
  try{for await(const m of job){if(signal?.aborted)throw new DOMException('iptal','AbortError');if(m.type==='status'){if(m.stage==='error')throw new Error(m.message||m.title||'');if(m.stage==='pending'){const q=m.position>0?`Sırada ${m.position+1}. kişisin`:null;st?.(q)}else if(m.stage==='generating')st?.(null)}else if(m.type==='data')return m.data}}finally{signal?.removeEventListener('abort',stop)}throw new Error('sonuç gelmedi')}
const url=x=>x?.url||x?.value?.url||(typeof x==='string'?x:null);
async function get(u,type){const h=token&&/\.hf\.space|huggingface\.co/.test(new URL(u).host)?{headers:{Authorization:'Bearer '+token}}:{};const r=await fetch(u,h);if(!r.ok)throw new Error('indirme '+r.status);const b=await r.blob();return type?new Blob([b],{type}):b}
export async function translate(t){try{const r=await fetch('https://api.mymemory.translated.net/get?langpair=tr|en&q='+encodeURIComponent(t.slice(0,480)));const j=await r.json();const x=j?.responseData?.translatedText;if(x&&!/MYMEMORY|INVALID/i.test(x))return x}catch{}return t}
const HUMAN='full body, standing, front view, arms slightly away from the body in A-pose, legs slightly apart, fully clothed, whole figure visible from head to feet, ';
const BASE='single isolated subject, centered, entire object in frame, plain light gray background, soft even studio lighting, no cast shadow, photorealistic, physically accurate materials, sharp focus, high detail';
export const buildPrompt=(en,cat)=>`${en}, ${cat?.en?cat.en+', ':''}${cat?.human?HUMAN:'three-quarter front view, '}${BASE}`;
export async function makeImage(prompt,refs,st,signal){
  try{const d=await call(SP.img,'/infer',[prompt,(refs||[]).map(b=>({image:handle_file(b),caption:null})),'Distilled (4 steps)',Math.random()*2e9|0,true,1024,1024,4,1,false],st,signal);const u=url(d[0]);if(!u)throw new Error('boş görsel');return await get(u)}
  catch(e){if(signal?.aborted||refs?.length||/quota|exceeded|runs limit/i.test(e.message||''))throw e;const d=await call(SP.img2,'/generate',[prompt,'1024x1024 ( 1:1 )',42,8,3,true,[]],st,signal);const g=d[0]?.[0];return await get(url(g?.image||g))}}
export const sketchPrompt=(en,cat)=>`Turn this rough sketch into a realistic photograph of ${en||'the drawn object'}. Keep the same silhouette, proportions and pose as the sketch. ${cat?.human?'Fully clothed. ':''}${BASE}`;
const RES={low:['512',100000,1024],medium:['1024',150000,2048],high:['1024',300000,2048],ultra:['1536',400000,4096],film:['1536',500000,4096]};
export async function imageTo3D(blob,q,st,signal){
  const[r,dec,tex]=RES[q]||RES.medium;const c=await client(SP.tre);try{await c.predict('/start_session',[])}catch{}
  st('Arka plan temizleniyor');let img=handle_file(blob);const p=await call(SP.tre,'/preprocess_image',[img],x=>x&&st(x),signal);if(p?.[0])img=p[0];
  st('3B şekil ve dokular üretiliyor');const seed=Math.random()*2e9|0;const d=await call(SP.tre,'/generate_glb',[img,seed,r,7.5,.7,12,5,7.5,.5,12,3,1,0,12,3,dec,tex],x=>st(x||'3B şekil ve dokular üretiliyor'),signal);
  const u=url(d[0]);if(!u)throw new Error('model dosyası gelmedi');st('Model indiriliyor');return get(u,'model/gltf-binary')}
export async function viewsTo3D(v,q,st,signal){
  st('Görünüşlerden şekil üretiliyor');const f=b=>b?handle_file(b):null;const oct={low:196,medium:256,high:320,ultra:384,film:384}[q];
  const d=await call(SP.mv,'/shape_generation',['',null,f(v.on),f(v.arka),f(v.sol),f(v.sag),q==='low'?5:20,5,Math.random()*1e7|0,oct,true,8000,true],x=>st(x||'Görünüşlerden şekil üretiliyor'),signal);const u=url(d[0]);if(!u)throw new Error('model dosyası gelmedi');st('Model indiriliyor');return get(u,'model/gltf-binary')}
