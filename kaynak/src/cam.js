// Araba camı: fotoğrafta camın ardından görünen arka plan (ağaç, çimen, gökyüzü) arka plan ayıklamasında gövdede kalır,
// sonra doku olarak camlara ve aynalanınca arka cama yapışır (yeşil cam). Arka plan renginde olup gövde renginde olmayan
// cam bölgeleri bulunur ve koyu, hafif yansımalı cam rengine boyanır.
// kes: arka planı silinmiş tuval (saydam dış), ham: aynı boyda özgün fotoğraf. Döner: yeni tuval ya da null (değişiklik yoksa).
export function camTemizle(kes,ham){
 const W=kes.width,H=kes.height;if(!ham||ham.width!==W||ham.height!==H||W<32||H<32)return null;
 const K=kes.getContext('2d',{willReadFrequently:true}).getImageData(0,0,W,H),k=K.data,A=ham.getContext('2d',{willReadFrequently:true}).getImageData(0,0,W,H).data;
 let a=W,b=H,e=-1,f=-1,n=0;for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(k[(y*W+x)*4+3]>128){n++;if(x<a)a=x;if(x>e)e=x;if(y<b)b=y;if(y>f)f=y}
 if(n<W*H*.01)return null;const bw=e-a+1,bh=f-b+1,mg=Math.round(Math.max(bw,bh)*.25);
 // 16 düzeyli renk çizelgeleri: arka plan (dışarıda kalan, nesnenin çevresi) ve gövde (alt yarı: kaporta, tampon, teker)
 const q=i=>(A[i]>>4)<<8|(A[i+1]>>4)<<4|A[i+2]>>4,HB=new Float32Array(4096),HO=new Float32Array(4096);let nb=0,no=0;
 for(let y=Math.max(0,b-mg);y<Math.min(H,f+mg);y++)for(let x=Math.max(0,a-mg);x<Math.min(W,e+mg);x++){const i=(y*W+x)*4;if(k[i+3]<8){HB[q(i)]++;nb++}else if(k[i+3]>240&&y>b+bh*.55){HO[q(i)]++;no++}}
 if(nb<500||no<500)return null;
 // komşu kutulara yay: ışık farkıyla bir düzey kayan renk de aynı sayılsın
 const yay=h=>{const o=new Float32Array(4096);for(let r=0;r<16;r++)for(let g=0;g<16;g++)for(let c=0;c<16;c++){let s=0;for(let d=-1;d<2;d++)for(let u=-1;u<2;u++)for(let v=-1;v<2;v++){const R=r+d,G=g+u,C=c+v;if(R<0||G<0||C<0||R>15||G>15||C>15)continue;s+=h[R<<8|G<<4|C]*(d||u||v?.35:1)}o[r<<8|g<<4|c]=s}return o};
 const PB=yay(HB),PO=yay(HO);
 // camın olabileceği yer: kutunun üst %70'i (tavan, ön-arka cam, yan camlar)
 const s=4,w=Math.ceil(W/s),h=Math.ceil(H/s),M=new Uint8Array(w*h),C=new Uint16Array(w*h);
 for(let y=b;y<b+bh*.72;y++)for(let x=a;x<=e;x++){const i=(y*W+x)*4;if(k[i+3]<128)continue;const j=q(i),pb=PB[j]/nb,po=PO[j]/no;C[(y/s|0)*w+(x/s|0)]++;if(pb>2e-4&&pb>po*4)M[(y/s|0)*w+(x/s|0)]++}
 const m=new Uint8Array(w*h);for(let i=0;i<w*h;i++)m[i]=C[i]&&M[i]*2>C[i]?1:0;
 // aç-kapa: tek tük noktaları sil, delikleri kapat
 const yuvar=(src,es)=>{const o=new Uint8Array(w*h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){let t=0,c=0;for(let d=-1;d<2;d++)for(let u=-1;u<2;u++){const X=x+u,Y=y+d;if(X<0||Y<0||X>=w||Y>=h)continue;c++;t+=src[Y*w+X]}o[y*w+x]=t>=es(c)?1:0}return o};
 let z=yuvar(m,c=>c*.55);z=yuvar(z,c=>c*.45);
 // bağlı bölgeler: küçükler (gövdedeki yeşil yansıma lekeleri) atılır
 const L=new Int32Array(w*h).fill(-1),bol=[];let toplam=0;
 for(let i=0;i<w*h;i++){if(!z[i]||L[i]>=0)continue;const st=[i],id=bol.length;L[i]=id;let say=0;while(st.length){const p=st.pop();say++;const x=p%w,y=p/w|0;for(const[u,d]of[[1,0],[-1,0],[0,1],[0,-1]]){const X=x+u,Y=y+d;if(X<0||Y<0||X>=w||Y>=h)continue;const r=Y*w+X;if(z[r]&&L[r]<0){L[r]=id;st.push(r)}}}bol.push(say)}
 const alan=n/(s*s);for(let i=0;i<w*h;i++)if(L[i]>=0&&bol[L[i]]<alan*.004)z[i]=0;
 for(let i=0;i<w*h;i++)toplam+=z[i];if(toplam<alan*.01)return null;
 // yumuşak kenarlı boyama: koyu mavi-gri cam, üstte açılan gökyüzü yansıması, özgün parlaklığın küçük bir payı
 const o=document.createElement('canvas');o.width=W;o.height=H;const g=o.getContext('2d',{willReadFrequently:true}),O=g.createImageData(W,H),d=O.data;d.set(k);
 const ag=(x,y)=>{const X=Math.min(w-1,Math.max(0,x)),Y=Math.min(h-1,Math.max(0,y));return z[Y*w+X]};
 for(let y=b;y<b+bh*.75&&y<H;y++){const ty=(y-b)/(bh*.72);for(let x=a;x<=e;x++){const i=(y*W+x)*4;if(k[i+3]<10)continue;const X=x/s,Y=y/s,x0=Math.floor(X-.5),y0=Math.floor(Y-.5),fx=X-.5-x0,fy=Y-.5-y0;const t=(ag(x0,y0)*(1-fx)+ag(x0+1,y0)*fx)*(1-fy)+(ag(x0,y0+1)*(1-fx)+ag(x0+1,y0+1)*fx)*fy;if(t<=0)continue;
  const lu=(k[i]*.3+k[i+1]*.59+k[i+2]*.11)/255,yan=Math.max(0,.6-ty)*42,c=[30+yan+lu*22,38+yan+lu*24,50+yan*1.1+lu*26];for(let j=0;j<3;j++)d[i+j]=Math.round(k[i+j]*(1-t)+c[j]*t)}}
 g.putImageData(O,0,0);for(const p of['sahne'])if(kes[p])o[p]=kes[p];o.cam=toplam/alan;return o}
