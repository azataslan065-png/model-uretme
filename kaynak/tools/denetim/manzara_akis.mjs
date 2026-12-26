// Fotoğraf yükle → panel → üret; panel ve sonuç görüntülerini alır. Fotoğraflar out/sf/ içinde.
import{open}from'../run.mjs';import fs from'fs';
const x=await open('/out/t.html',{width:390,height:844},{deviceScaleFactor:1.5}),p=x.p;await p.goto(`http://localhost:${x.port}/dist/index.html`);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:120000});
for(const [i,f] of process.argv.slice(2).entries()){
 await p.evaluate(()=>{__y.st.sekme='uret';__y.st.mod='gorsel';__y.ciz()});await p.setInputFiles('.yer input','out/sf/'+f);await p.waitForFunction(()=>!__y.st.kesiyor&&__y.st.gor.on,null,{timeout:180000});await p.waitForTimeout(500);
 await p.screenshot({path:`/tmp/tn/d/m${i}_panel.jpg`,quality:85});
 const t=Date.now();await p.click('#ur');await p.waitForTimeout(800);await p.waitForFunction(()=>!__y.st.busy,null,{timeout:400000});await p.waitForTimeout(1500);
 await p.screenshot({path:`/tmp/tn/d/m${i}_son.jpg`,quality:85});console.log(f,await p.evaluate(()=>[__y.st.man?.id,__y.st.ad,JSON.stringify(__y.st.model.userData.recete?.parcalar?.[0]?.p),__y.st.hata].join(' | ')),Date.now()-t)}
await x.done();
