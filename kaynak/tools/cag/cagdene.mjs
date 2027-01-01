process.env.APP='/root/app/dist';const{open}=await import('/root/app/tools/run.mjs');import fs from'fs';const O='/root/tri/w/t/';
const x=await open('/index.html',{width:412,height:870},{deviceScaleFactor:1,hasTouch:true,isMobile:true}),p=x.p;p.setDefaultTimeout(400000);const H=[];p.on('pageerror',e=>H.push(e.message));p.on('requestfailed',r=>H.push('ag '+r.url().slice(0,90)));p.on('response',r=>{if(r.status()>=400)H.push(r.status()+' '+r.url().slice(0,110))});
await p.waitForTimeout(12000);
await p.evaluate(()=>{document.querySelectorAll('#acilis,.acilis').forEach(e=>e.remove())});
const ok=await p.evaluate(()=>{const b=[...document.querySelectorAll('button')].filter(b=>/Haz[ıi]r/.test(b.textContent)).map(b=>b.textContent.trim()+'|'+b.id);return b});console.log(ok);
await p.evaluate(()=>document.querySelector("[data-m=hazir]").click());await p.waitForFunction(()=>/dinozoru incele/.test(document.body.innerHTML),null,{timeout:60000,polling:500}).catch(async()=>console.log('YOK',await p.evaluate(()=>document.body.innerText.slice(0,600))));
const k=await p.evaluate(()=>{const b=[...document.querySelectorAll('button')].find(b=>/dinozoru incele/.test(b.textContent));b?.click();return!!b});console.log('kart',k);await p.waitForTimeout(6000);
let f=p.frames().find(f=>f!==p.mainFrame()&&/cag/.test(f.url()));console.log(f?.url());await p.screenshot({path:O+'1-liste.png'});
console.log('kapalı',await f.evaluate(()=>document.querySelectorAll('button[data-d][disabled]').length+'/'+document.querySelectorAll('button[data-d]').length));
await f.evaluate(()=>{document.querySelector('button[data-d=melanorosaurus]').click()});await f.waitForFunction(()=>globalThis.SALON?.hal,null,{polling:1000,timeout:400000}).catch(e=>console.log('salon yok'));await p.waitForTimeout(9000);await p.screenshot({path:O+'2-salon.png'});
const dl=p.waitForEvent('download',{timeout:60000}).catch(()=>null);await f.evaluate(()=>document.querySelector('#sin').click());const d=await dl;console.log('indir',d&&d.suggestedFilename(),d&&fs.statSync(await d.path()).size,await f.evaluate(()=>document.querySelector('#sin').textContent));
const gk=await f.evaluate(()=>{const b=[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.id+':'+b.textContent.trim().slice(0,14));return b.join(' ')});console.log(gk);
await p.goBack().catch(()=>{});await p.waitForTimeout(1500);console.log('geri sonrası cerceve',await p.evaluate(()=>document.querySelectorAll('iframe').length));await p.screenshot({path:O+'3-geri.png'});
console.log('hata',H);await x.done();process.exit(0)
