// Her canlı hazır modelin başını yandan (düz izdüşüm) çizer; ağız çizgisi bu resimler üzerinde işaretlenir. Piksel → model ölçüsü bilgisi kafa.json'a yazılır.
import{open}from'../run.mjs';import fs from'fs';
const x=await open('/out/t.html',{width:600,height:600}),p=x.p;const w=async()=>{await p.waitForTimeout(100);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:120000})};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();const L=await p.evaluate(async()=>await __y.hazirYukle());
const S=process.argv.slice(2),M=L.filter(e=>S.includes(e.t)||S.includes(e.ad));fs.mkdirSync('/tmp/tn/kafa',{recursive:true});const J={};
for(const e of M){try{await p.evaluate(i=>__y.hazirAl(i),e.i);await w();
const r=await p.evaluate(()=>{const y=__y,T=y.THREE,g=y.st.model,u=g.userData;y.oyna(null);const B=u.skeleton.bones,f=n=>B.find(b=>b.name===n);y.RG_.resetPose(B[0]);g.updateMatrixWorld(true);const bas=f('bas'),burun=f('burun')||bas;if(!bas)return null;const a=bas.getWorldPosition(new T.Vector3()),b=burun.getWorldPosition(new T.Vector3()),bb=new T.Box3().setFromObject(g),H=bb.getSize(new T.Vector3()).length();
 const c=a.clone().lerp(b,.6),yari=Math.max(a.distanceTo(b)*1.3,H*.12);const cam=new T.OrthographicCamera(-yari,yari,yari,-yari,.001,100);cam.position.set(c.x+H*3,c.y,c.z);cam.lookAt(c);
 const sc=new T.Scene();sc.background=new T.Color(0x66707c);sc.add(new T.HemisphereLight(0xffffff,0x777777,3.2));const par=g.parent;sc.add(g);const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(400,400);R.render(sc,cam);const img=R.domElement.toDataURL('image/jpeg',.92);R.dispose();R.forceContextLoss();par&&par.add(g);return{img,cz:c.z,cy:c.y,yari,ileri:Math.sign(b.z-a.z)||1}});
if(!r)continue;fs.writeFileSync(`/tmp/tn/kafa/${e.i}.jpg`,Buffer.from(r.img.split(',')[1],'base64'));delete r.img;J[e.i]={ad:e.ad,t:e.t,...r};console.log('#',e.i,e.ad)}catch(z){console.log('#hata',e.ad,String(z.message).slice(0,100))}}
fs.writeFileSync('/tmp/tn/kafa/kafa.json',JSON.stringify(J));await x.done();
