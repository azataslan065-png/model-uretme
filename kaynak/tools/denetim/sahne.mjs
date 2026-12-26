// Metinden sahne üretir; iki açıdan ve hareketin iki anından görüntü alır. Kullanım: node tools/denetim/sahne.mjs şehir şelale ...
import{open}from'../run.mjs';import fs from'fs';
const x=await open('/out/t.html',{width:390,height:844},{deviceScaleFactor:1}),p=x.p;
const w=async()=>{await p.waitForTimeout(300);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:180000})};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();
for(const [i,ad] of process.argv.slice(2).entries()){
 await p.evaluate(()=>{__y.st.sekme='uret';__y.st.mod='metin';__y.ciz()});await p.fill('#met',ad);const t0=Date.now();await p.click('#ur');await p.waitForTimeout(800);await w();await p.waitForTimeout(500);
 const r=await p.evaluate(()=>{const y=__y,T=y.THREE,g=y.st.model,u=g.userData;y.oyna(null);g.updateMatrixWorld(true);let tri=0,ms=0;g.traverse(m=>{if(m.isMesh){ms++;tri+=(m.geometry.index?.count||m.geometry.attributes.position.count)/3}});const b=new T.Box3().setFromObject(g),c=b.getCenter(new T.Vector3()),s=b.getSize(new T.Vector3()),l=s.length();
  const pr=y.R.getPixelRatio();y.R.setPixelRatio(1);const W=600,H=420;y.R.setSize(W,H,false);const cam=new T.PerspectiveCamera(30,W/H,l/200,l*10);
  const cek=(a,yk,d)=>{cam.position.set(c.x+Math.sin(a)*d*l,c.y+yk*l,c.z+Math.cos(a)*d*l);cam.lookAt(c);y.R.render(y.S,cam);const cv=document.createElement('canvas');cv.width=W;cv.height=H;const cx=cv.getContext('2d');cx.fillStyle='#9fc3de';cx.fillRect(0,0,W,H);cx.drawImage(y.R.domElement,0,0);return cv.toDataURL('image/jpeg',.9)};
  const K=u.klipler||[],im=[];const clip=K.length?y.klip(g,K[0].ad):null;const mx=clip?new T.AnimationMixer(g):null;if(mx)mx.clipAction(clip).play();
  for(const f of [0,.13]){if(mx){mx.setTime(f*clip.duration);g.updateMatrixWorld(true)}im.push(cek(.5,.55,1.25),cek(.12,.2,1.05))}
  y.R.setPixelRatio(pr);return{im,tri:Math.round(tri),ms,boy:s.toArray().map(v=>+v.toFixed(1)),klip:K.map(k=>k.ad),ad:y.st.ad}});
 console.log(ad,r.ad,r.tri,r.ms,JSON.stringify(r.boy),JSON.stringify(r.klip),Date.now()-t0);
 r.im.forEach((d,k)=>fs.writeFileSync(`/tmp/tn/d/sn${i}_${k}.jpg`,Buffer.from(d.split(',')[1],'base64')))}
await x.done();
