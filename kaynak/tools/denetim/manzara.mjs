// Fotoğraflarda manzara tanıma sonucu. Fotoğraflar out/sf/ içinde olmalı.
import{open}from'../run.mjs';import fs from'fs';
const x=await open('/out/t.html',{width:390,height:844}),p=x.p;await p.goto(`http://localhost:${x.port}/dist/index.html`);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:120000});
for(const f of fs.readdirSync('out/sf').sort()){const r=await p.evaluate(u=>__y.manzara(u),'/out/sf/'+f);console.log(f.replace('ara_','').replace('.jpg','').padEnd(12),r.hep>.5?r.id:'-',r.hep.toFixed(2),r.sira.slice(0,3).join(' '),r.hava,Object.entries(r.oz).map(([k,v])=>k+v.toFixed(1)).join(' '))}
await x.done();
