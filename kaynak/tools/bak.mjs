// Fotoğraftan model üretip sayfada KOD dosyasındaki betiği çalıştırır (hata ayıklama): KOD=b.js node tools/bak.mjs ad1 ad2
import{open}from'./run.mjs';import http from'http';import fs from'fs';
const sv=http.createServer((q,r)=>{const f='/tmp/lab/'+q.url.slice(1);const v=fs.existsSync(f);r.writeHead(v?200:404,{'access-control-allow-origin':'*','cross-origin-resource-policy':'cross-origin','content-length':v?fs.statSync(f).size:0});r.end(v?fs.readFileSync(f):'')}).listen(0);
const f16=b=>{const u=new Uint16Array(b.buffer.slice(b.byteOffset,b.byteOffset+b.length)),o=new Float32Array(u.length);for(let i=0;i<u.length;i++){const h=u[i],s=h>>15?-1:1,e=h>>10&31,f=h&1023;o[i]=s*(e?2**(e-15)*(1+f/1024):2**-14*f/1024)}return Buffer.from(o.buffer)};
const x=await open('/out/t.html',{width:390,height:844},{deviceScaleFactor:1,hasTouch:true,isMobile:true}),p=x.p;const he=[];p.on('pageerror',e=>he.push(e.message));
await p.route('**/test-kapisi.js',r=>r.fulfill({body:'',contentType:'text/javascript'}));let sira=[];await p.route('**/motor-sonuc',r=>r.fulfill({body:f16(fs.readFileSync('/tmp/lab/'+sira.shift()+'.tp')),contentType:'application/octet-stream'}));
await p.addInitScript(()=>{const y=e=>window.__motor&&window.__motor(e);window.ModelMotor={durum:()=>JSON.stringify({hazir:true,bol:true,cek:4,mesgul:false}),indir(){},bolunmus:()=>true,hesapla(){setTimeout(()=>y({t:'bitti',yuk:0,hesap:0,cek:4,not:''}),20)},iptal(){},sil(){}}});
const w=async()=>{await p.waitForTimeout(300);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy&&!__y.st.kesiyor,null,{timeout:400000});await p.waitForTimeout(300)};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();await p.evaluate(k=>window.MODEL_KAYNAK=k,`http://localhost:${sv.address().port}/`);fs.mkdirSync('out/kare',{recursive:true});await p.click('[data-m=gorsel]');
for(const a of process.argv.slice(2)){sira=[a];await p.evaluate(()=>{__y.st.sekme='uret';__y.st.mod='gorsel';__y.ciz()});
 const ham=fs.existsSync('/tmp/lab/'+a+'_ham.jpg')&&!process.env.HAMSIZ;await p.setInputFiles('.yer.bir input','/tmp/lab/'+a+(ham?'_ham.jpg':'.webp'));await w();await p.click('#ur');await w();
 const r=await p.evaluate(new Function('return (async()=>{'+fs.readFileSync(process.env.KOD,'utf8')+'})()')).catch(e=>'HATA '+e.message);console.log(a,typeof r==='string'?r:JSON.stringify(r))}
console.log(he.length?'HATA '+he.join(' | '):'sayfa hatası yok');await x.done();sv.close();
