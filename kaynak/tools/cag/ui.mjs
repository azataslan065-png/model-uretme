// telefon boyunda dokunarak deneme: giriş → Jura → salon → oyun
process.env.APP='/root/tri/yayin';const{open}=await import('/root/app/tools/run.mjs');const x=await open('/index.html',{width:412,height:860},{deviceScaleFactor:1.5,hasTouch:true,isMobile:true}),p=x.p;p.setDefaultTimeout(240000);const H=[];p.on('pageerror',e=>H.push('HATA '+e.message.slice(0,200)));
await p.evaluate(()=>{OYUN.kalite='dusuk'});await p.waitForTimeout(1500);const G='/home/claude/gonder/jura/47-ui-';
const bas=async m=>{const r=await p.evaluate(m=>{const b=[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&b.textContent.includes(m))[0];if(!b)return 'YOK '+m;b.click();return 'ok'},m);console.log(m,r);await p.waitForTimeout(1200)};
await bas('Jura');await p.screenshot({path:G+'1.jpg',type:'jpeg',quality:88});
console.log(await p.evaluate(()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.id+':'+b.textContent.trim().slice(0,40)).join(' | ')));
const a=process.argv.slice(2);for(const[i,m]of a.entries()){if(m.startsWith('#'))await p.evaluate(s=>document.querySelector(s).click(),m);else if(/^\d+$/.test(m))await p.waitForTimeout(+m);else await bas(m);await p.waitForTimeout(600);if(!/^\d+$/.test(m)||1)await p.screenshot({path:G+(i+2)+'.jpg',type:'jpeg',quality:88});console.log(m,(await p.evaluate(()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.id+':'+b.textContent.trim().slice(0,30)).join(' | '))).slice(0,700))}
console.log(H.join('\n'));await x.done();process.exit()
