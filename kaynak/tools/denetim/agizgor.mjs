// her çeneli hazır hayvanın başı: kapalı ve açık (Kükreme/Otlama'daki en büyük açı) yan ve ön-yan
import{open}from'../run.mjs';import fs from'fs';import{AGIZ}from'../../src/agiz-tablo.js';
const x=await open('/out/t.html',{width:600,height:600}),p=x.p;const w=async()=>{await p.waitForTimeout(100);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:120000})};
p.on('console',m=>{if(/ağız|çene/i.test(m.text()))console.log('#',m.text())});
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();await p.evaluate(async()=>await __y.hazirYukle());
const S=process.argv.slice(2),ids=Object.keys(AGIZ),sec=S.length?ids.filter((i,n)=>S.includes(String(n))):ids;
for(const i of sec){await p.evaluate(i=>__y.hazirAl(i),i);await w();
const r=await p.evaluate(()=>{const y=__y,T=y.THREE,g=y.st.model;y.oyna(null);const B=g.userData.skeleton.bones,f=n=>B.find(b=>b.name===n),c=f('cene');if(!c)return null;y.RG_.resetPose(B[0]);g.updateMatrixWorld(true);
 const bb=new T.Box3().setFromObject(g,true),H=bb.max.y-bb.min.y,k=c.getWorldPosition(new T.Vector3()),b=f('burun').getWorldPosition(new T.Vector3()),m=k.clone().lerp(b,.6),yari=Math.max(k.distanceTo(b)*1.25,H*.1);const cam=new T.OrthographicCamera(-yari,yari,yari,-yari,.001,100);
 const sc=new T.Scene();sc.background=new T.Color(0x8a96a3);sc.add(new T.HemisphereLight(0xffffff,0x777777,3.2));const par=g.parent;sc.add(g);const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(300,300);const out=[];const q=c.quaternion.clone();
 for(const[aci,yon]of[[0,90],[.5,90],[.5,35]]){c.quaternion.copy(q).multiply(new T.Quaternion().setFromAxisAngle(new T.Vector3(1,0,0),aci*(c.userData.oran||1)));g.updateMatrixWorld(true);const a=yon*Math.PI/180;cam.position.set(m.x+Math.sin(a)*H*3,m.y+(yon<90?H*.5:0),m.z+Math.cos(a)*H*3);cam.lookAt(m);R.render(sc,cam);out.push(R.domElement.toDataURL('image/jpeg',.9))}
 c.quaternion.copy(q);R.dispose();R.forceContextLoss();par&&par.add(g);return out});
if(!r){console.log('#cenesiz',i);continue}r.forEach((d,n)=>fs.writeFileSync(`/tmp/tn/kafa/ac_${i}_${n}.jpg`,Buffer.from(d.split(',')[1],'base64')));console.log('#ok',i)}
await x.done();
