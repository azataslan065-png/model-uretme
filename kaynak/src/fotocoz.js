// Tarayıcının açamadığı fotoğraf türlerini (HEIC, TIFF, JXL, JP2, PSD, EXR, TGA…) cihazda çözen işçi: ImageMagick (Apache-2.0)
import {initializeImageMagick,ImageMagick,MagickFormat,MagickReadSettings,ColorSpace,PixelChannel} from '@imagemagick/magick-wasm';
let haz;const BIC=new Set(Object.values(MagickFormat));
onmessage=async({data:{b,uz,tur,max}})=>{try{haz||=fetch(new URL('./magick.wasm',import.meta.url)).then(r=>{if(!r.ok)throw new Error('çözücü inmedi '+r.status);return r.arrayBuffer()}).then(a=>initializeImageMagick(new Uint8Array(a)));await haz;
  const oku=f=>ImageMagick.read(b,f,m=>{m.autoOrient();if(m.colorSpace!==ColorSpace.sRGB)m.colorSpace=ColorSpace.sRGB;const k=Math.min(1,max/Math.max(m.width,m.height));if(k<1)m.resize(Math.max(1,Math.round(m.width*k)),Math.max(1,Math.round(m.height*k)));return m.getPixels(p=>({W:m.width,H:m.height,d:p.toByteArray(0,0,m.width,m.height,'RGBA')}))});
  let r,h;for(const f of[tur,null,BIC.has(uz)?uz:''])if(f!=='')try{r=f?oku(new MagickReadSettings({format:f})):oku();if(r?.d)break}catch(e){h||=e}if(!r?.d)throw h||new Error('okunamadı');postMessage(r,[r.d.buffer])}catch(e){postMessage({hata:String(e?.message||e)})}};
