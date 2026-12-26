// Sahneyi GLB olarak indirir; hareket, mesh ve boyut bilgisini yazar.
import{open}from'../run.mjs';import fs from'fs';
const x=await open('/out/t.html',{width:390,height:844},{acceptDownloads:true}),p=x.p;
const w=async()=>{await p.waitForTimeout(500);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:180000})};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();
for(const ad of ['şehir','ırmak']){await p.evaluate(()=>{__y.st.sekme='uret';__y.st.mod='metin';__y.ciz()});await p.fill('#met',ad);await p.click('#ur');await w();
 await p.evaluate(()=>{__y.st.sekme='aktar';__y.ciz()});await p.waitForTimeout(500);await p.selectOption('#akf','glb');await p.waitForTimeout(400);
 const[d]=await Promise.all([p.waitForEvent('download',{timeout:120000}),p.click('#ind')]);const f='/tmp/tn/d/s.glb';await d.saveAs(f);const b=fs.readFileSync(f);
 if(b.toString('ascii',0,4)!=='glTF'){console.log(ad,d.suggestedFilename(),'glb değil',b.length);continue}
 const j=JSON.parse(b.subarray(20,20+b.readUInt32LE(12)));console.log(ad,d.suggestedFilename(),(b.length/1e6).toFixed(1)+'MB','mesh',j.meshes.length,'kemik',j.skins?.[0]?.joints.length,'hareket',(j.animations||[]).map(a=>a.name+':'+a.channels.length).join(','),'adlar',j.nodes.filter(n=>n.mesh!==undefined).slice(0,8).map(n=>n.name).join(','))}
await x.done();
