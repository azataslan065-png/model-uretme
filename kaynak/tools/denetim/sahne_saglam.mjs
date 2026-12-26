// Altı sahne: metinden kur → kaydet → yeniden aç → gece → GLB/FBX/OBJ indir → Oyna. Hata çıkarsa yazar.
import{open}from'../run.mjs';import fs from'fs';
const x=await open('/out/t.html',{width:390,height:844},{acceptDownloads:true}),p=x.p,E=[];p.on('pageerror',e=>E.push('SAYFA '+e.message.slice(0,200)));
const w=async()=>{await p.waitForTimeout(600);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:240000})};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();
const L=process.argv.slice(2);for(const ad of L.length?L:['şehir','kasaba','şelale','deniz','okyanus','nehir','dere']){const t0=Date.now();E.length=0;
 await p.evaluate(()=>{__y.st.sekme='uret';__y.st.mod='metin';__y.ciz()});await p.fill('#met',ad);await p.click('#ur');await w();
 const a=await p.evaluate(()=>{const u=__y.st.model.userData;let n=0;__y.st.model.traverse(m=>{if(m.isMesh)n+=(m.geometry.index?.count||m.geometry.attributes.position.count)/3});return{s:u.sahne,kid:__y.st.kid,uc:Math.round(n/1e3)+'b',kl:u.klipler.map(k=>k.ad).join('/'),hata:__y.st.hata}});const tk=Date.now()-t0;
 const ka=await p.evaluate(()=>{const d=[...document.querySelectorAll('[data-ac],[data-kid],[data-id]')].slice(0,3).map(e=>e.outerHTML.slice(0,80));return d});
 const R=[];for(const f of['glb','fbx','obj'])try{await p.evaluate(()=>{__y.st.sekme='aktar';__y.ciz()});await p.waitForTimeout(400);const v=await p.evaluate(()=>[...document.querySelector('#akf').options].map(o=>o.value));if(!v.includes(f)){R.push(f+' yok('+v+')');continue}await p.selectOption('#akf',f);await p.waitForTimeout(300);const[d]=await Promise.all([p.waitForEvent('download',{timeout:150000}),p.click('#ind')]);const g='/tmp/tn/d/ss.'+f;await d.saveAs(g);R.push(f+' '+(fs.statSync(g).size/1e6).toFixed(1)+'MB')}catch(e){R.push(f+' HATA '+e.message.slice(0,80)+' '+await p.evaluate(()=>__y.st.hata||''));break}
 console.log(ad,JSON.stringify(a),(tk/1000).toFixed(0)+'sn',R.join(' | '),E.join(';'))}
await x.done();
