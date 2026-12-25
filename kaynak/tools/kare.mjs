// Fotoğraftan model üretip hareketlerini karelere döker ve ölçer (kayma, titreme, zemine girme, kemik sayısı).
// node tools/kare.mjs ad1 ad2 …   (çıktı: out/kare/<ad>_<hareket>.jpg, özet stdout'a JSON)
// KLIP=Walk,Run,... ile hareket listesi verilebilir; yoksa modelin ilk 6 hareketi.
import{open}from'./run.mjs';import http from'http';import fs from'fs';
const sv=http.createServer((q,r)=>{const f='/tmp/lab/'+q.url.slice(1);const v=fs.existsSync(f);r.writeHead(v?200:404,{'access-control-allow-origin':'*','cross-origin-resource-policy':'cross-origin','content-length':v?fs.statSync(f).size:0});r.end(v?fs.readFileSync(f):'')}).listen(0);
const f16=b=>{const u=new Uint16Array(b.buffer.slice(b.byteOffset,b.byteOffset+b.length)),o=new Float32Array(u.length);for(let i=0;i<u.length;i++){const h=u[i],s=h>>15?-1:1,e=h>>10&31,f=h&1023;o[i]=s*(e?2**(e-15)*(1+f/1024):2**-14*f/1024)}return Buffer.from(o.buffer)};
const x=await open('/out/t.html',{width:390,height:844},{deviceScaleFactor:1,hasTouch:true,isMobile:true}),p=x.p;const he=[];p.on('pageerror',e=>he.push(e.message));
await p.route('**/test-kapisi.js',r=>r.fulfill({body:'',contentType:'text/javascript'}));let sira=[];await p.route('**/motor-sonuc',r=>r.fulfill({body:f16(fs.readFileSync('/tmp/lab/'+sira.shift()+'.tp')),contentType:'application/octet-stream'}));
await p.addInitScript(()=>{const y=e=>window.__motor&&window.__motor(e);window.ModelMotor={durum:()=>JSON.stringify({hazir:true,bol:true,cek:4,mesgul:false}),indir(){},bolunmus:()=>true,hesapla(){setTimeout(()=>y({t:'bitti',yuk:0,hesap:0,cek:4,not:''}),20)},iptal(){},sil(){}}});
const w=async()=>{await p.waitForTimeout(300);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy&&!__y.st.kesiyor,null,{timeout:400000});await p.waitForTimeout(300)};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();await p.evaluate(k=>window.MODEL_KAYNAK=k,`http://localhost:${sv.address().port}/`);const OUT=process.env.CIKTI||'out/kare';fs.mkdirSync(OUT,{recursive:true});await p.click('[data-m=gorsel]');
for(const a of process.argv.slice(2)){sira=[a];await p.evaluate(()=>{__y.st.sekme='uret';__y.st.mod='gorsel';__y.ciz()});
 const ham=fs.existsSync('/tmp/lab/'+a+'_ham.jpg')&&!process.env.HAMSIZ;await p.setInputFiles('.yer.bir input','/tmp/lab/'+a+(ham?'_ham.jpg':'.webp'));await w();await p.click('#ur');await w();
 {const u=await p.evaluate(()=>{const T=__y.THREE,g=__y.st.model,S=300,o=document.createElement('canvas');o.width=S*4;o.height=S*2;const x=o.getContext('2d'),b=new T.Box3().setFromObject(g),m=b.getCenter(new T.Vector3()),l=b.getSize(new T.Vector3()).length(),cam=new T.PerspectiveCamera(26,1,.01,500),bk=g.userData.bakis||[0,0,1],r0=__y.R.getSize(new T.Vector2()),pr=__y.R.getPixelRatio();__y.R.setPixelRatio(1);__y.R.setSize(S,S,false);for(let i=0;i<8;i++){const a=i*Math.PI/4+Math.atan2(bk[0],bk[2]);cam.position.set(m.x+Math.sin(a)*l*2.1,m.y+l*.45,m.z+Math.cos(a)*l*2.1);cam.lookAt(m);__y.R.render(__y.S,cam);x.drawImage(__y.R.domElement,i%4*S,(i>>2)*S,S,S);x.fillStyle='#fff';x.font='14px sans-serif';x.fillText(i*45+'°',i%4*S+6,(i>>2)*S+16)}const s=b.getSize(new T.Vector3());x.fillStyle='#ff0';x.fillText(`${(g.userData.etiket||g.userData.tur||'')} · ${s.x.toFixed(2)} × ${s.y.toFixed(2)} × ${s.z.toFixed(2)} m`,6,S*2-8);__y.R.setPixelRatio(pr);__y.R.setSize(r0.x,r0.y,false);return o.toDataURL('image/jpeg',.88)});fs.writeFileSync(`${OUT}/${a}_8.jpg`,Buffer.from(u.split(',')[1],'base64'))}
 const r=await p.evaluate(async([KL])=>{const y=__y,T=y.THREE,g=y.st.model,u=g.userData,sk=u.skeleton,B=new T.Box3().setFromObject(g),S=B.getSize(new T.Vector3()),C=B.getCenter(new T.Vector3());
  const bilgi={tur:u.tur,etiket:u.etiket,rig:u.rig,kemik:sk?.bones.length||0,olcu:S.toArray().map(v=>+v.toFixed(2)),gercek:u.gercek||0};if(!sk)return{bilgi,kl:[]};
  const sec=y.klipler_(),tr=n=>{try{return y.RG_.modelKlibi(g,n).userData?.tr||n}catch{return n}};let L=KL?KL.split(',').map(k=>sec.find(n=>n===k||tr(n)===k)).filter(Boolean):sec.filter(n=>n[0]!=='@').slice(0,6);
  const H=S.y,cam=new T.PerspectiveCamera(26,1,.005,200),W=300,R=y.R,pr=R.getPixelRatio(),r0=R.getSize(new T.Vector2());R.setPixelRatio(1);R.setSize(W,W,false);const out=[];
  const bk=u.bakis||[0,0,1],a0=Math.atan2(bk[0],bk[2]),l=S.length();
  for(const n of L){y.oyna(null);y.RG_.resetPose(sk.bones[0]);const c=y.RG_.modelKlibi(g,n),mx=new T.AnimationMixer(g),ac=mx.clipAction(c);ac.play();const D=c.duration||1;
   // ölçüm: 48 örnek; ayak kemiklerinin yere değdiği andaki yatay kayması, kemik dönüş titremesi, zeminin altına inme
   const N=48,ayak=sk.bones.filter(b=>/^(foot|ball)_|ayak|pati|toe/i.test(b.name)&&!/[0-9]_[0-9]/.test(b.name)),wp=new T.Vector3(),iz=ayak.map(()=>[]),Q=sk.bones.map(()=>[]),kok=[],minY=[];
   for(let i=0;i<N;i++){ac.time=D*i/N;mx.update(0);g.updateMatrixWorld(true);ayak.forEach((b,k)=>{b.getWorldPosition(wp);iz[k].push(wp.toArray())});sk.bones.forEach((b,k)=>Q[k].push(b.getWorldQuaternion(new T.Quaternion())));kok.push(sk.bones[0].getWorldPosition(new T.Vector3()).toArray());let m=1e9;for(const b of sk.bones){b.getWorldPosition(wp);if(wp.y<m)m=wp.y}minY.push(m)}
   let kay=0,kayN=0;const kokHiz=[];for(let i=1;i<N;i++)kokHiz.push([kok[i][0]-kok[i-1][0],kok[i][2]-kok[i-1][2]]);
   iz.forEach(t=>{const m=Math.min(...t.map(p=>p[1]));for(let i=1;i<N;i++){if(t[i][1]<m+H*.025&&t[i-1][1]<m+H*.025){kay+=Math.hypot(t[i][0]-t[i-1][0],t[i][2]-t[i-1][2]);kayN++}}});
   let tit=0;Q.forEach(q=>{for(let i=2;i<N;i++){const a1=q[i-1].angleTo(q[i-2]),a2=q[i].angleTo(q[i-1]);tit=Math.max(tit,Math.abs(a2-a1))}});
   const gir=Math.min(...minY)-B.min.y;
   // kareler: yandan 4, önden 2, çapraz 2
   const cv=document.createElement('canvas');cv.width=4*W;cv.height=2*W;const cx=cv.getContext('2d');const A=[[90,0],[90,.25],[90,.5],[90,.75],[0,0],[0,.5],[35,.25],[35,.75]];
   A.forEach(([ac_,t],i)=>{ac.time=D*t;mx.update(0);g.updateMatrixWorld(true);const aa=a0+ac_*Math.PI/180;cam.position.set(C.x+Math.sin(aa)*l*1.9,C.y+l*.35,C.z+Math.cos(aa)*l*1.9);cam.lookAt(C);R.render(y.S,cam);cx.drawImage(R.domElement,i%4*W,(i>>2)*W);cx.fillStyle='#ff0';cx.font='15px sans-serif';cx.fillText(`${tr(n)} ${ac_}° %${Math.round(t*100)}`,i%4*W+6,(i>>2)*W+18)});
   mx.stopAllAction();y.RG_.resetPose(sk.bones[0]);out.push({ad:n,tr:tr(n),sure:+D.toFixed(2),kayma:+(kayN?kay/kayN/H*100:0).toFixed(2),titreme:+tit.toFixed(3),zemin:+(gir/H*100).toFixed(1),im:cv.toDataURL('image/jpeg',.85)})}
  R.setPixelRatio(pr);R.setSize(r0.x,r0.y,false);return{bilgi,kl:out,hepsi:sec.map(tr)}},[process.env.KLIP||'']);
 for(const k of r.kl){fs.writeFileSync(`${OUT}/${a}_${k.ad.replace(/[^\w]/g,'')}.jpg`,Buffer.from(k.im.split(',')[1],'base64'));delete k.im}
 console.log(JSON.stringify({ad:a,...r}))}
console.log(he.length?'HATA '+he.join(' | '):'sayfa hatası yok');await x.done();sv.close();
