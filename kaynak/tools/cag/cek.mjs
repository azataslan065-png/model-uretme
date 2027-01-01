// Kare çekici: node cek.mjs iş.json  → {d,h,boy,w,hh,kareler:[{ad,poz,bak,fov,n,dt,kod}]}
import fs from'fs';process.env.APP='/root/tri/yayin';const{open}=await import('/root/app/tools/run.mjs');const J=JSON.parse(fs.readFileSync(process.argv[2]));const W=J.w||960,H=J.hh||540;
const t0=Date.now();const x=await open(`/deneme.html?d=${J.d}&h=${J.h||''}&boy=${J.boy||512}&k=${J.k||'yuksek'}&sec=${J.sec||''}`,{width:W,height:H},{deviceScaleFactor:1}),p=x.p;p.setDefaultTimeout(900000);
await p.waitForFunction(()=>window.hazir,null,{timeout:900000,polling:500});console.log('yüklendi',((Date.now()-t0)/1000).toFixed(1));await p.evaluate(([w,h])=>S.boyut(w,h),[W,H]);if(J.kod)await p.evaluate(k=>(0,eval)(k),J.kod);
for(const k of J.kareler){const t=Date.now();if(k.hava)await p.evaluate(h=>S.hv.git(h),k.hava);if(k.kod)await p.evaluate(async k=>{await(0,eval)(k)},k.kod);await p.evaluate(k=>{const c=S.cam;if(k.poz){let[x,y,z]=k.poz;if(k.yer!==0)y+=S.A.y(x,z);c.position.set(x,y,z)}if(k.fov){c.fov=k.fov;c.updateProjectionMatrix()}if(k.bak){let[x,y,z]=k.bak;if(k.yer!==0)y+=S.A.y(x,z);c.lookAt(x,y,z)}if(k.sicak!==1){S.h.ilk=1}S.hv.zorla=1},k);
 for(let i=0;i<(k.n||10);i++)await p.evaluate(dt=>{S.hv.zorla=1;S.kare(dt)},k.dt||.033);
 fs.writeFileSync(k.ad,Buffer.from((await p.evaluate(()=>{S.kare(.016);return S.R.domElement.toDataURL('image/jpeg',.93)})).split(',')[1],'base64'));console.log(k.ad,((Date.now()-t)/1000).toFixed(1)+' sn',await p.evaluate(()=>[S.h.cag,S.h.ucg,S.cam.position.toArray().map(v=>+v.toFixed(1)).join()].join(' ')))}
await x.done();process.exit(0);
