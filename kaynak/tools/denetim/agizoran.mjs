// yan kafa resminde işaretlenen dünya noktalarını modelin kutusuna oranla src/agiz-tablo.js dosyasına yazar
import{open}from'../run.mjs';import fs from'fs';
const x=await open('/out/t.html',{width:600,height:600}),p=x.p;const w=async()=>{await p.waitForTimeout(100);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:120000})};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();await p.evaluate(async()=>await __y.hazirYukle());
const S=JSON.parse(fs.readFileSync('/tmp/tn/kafa/agiz_dunya.json')),T={};
for(const[i,s]of Object.entries(S)){await p.evaluate(i=>__y.hazirAl(i),i);await w();
const b=await p.evaluate(()=>{const y=__y,g=y.st.model;y.oyna(null);y.RG_.resetPose(g.userData.skeleton.bones[0]);g.updateMatrixWorld(true);const b=new y.THREE.Box3().setFromObject(g,true);return[b.min.y,b.max.y,(b.min.z+b.max.z)/2]});
const H=b[1]-b[0],n=([z,y])=>[+((z-b[2])/H).toFixed(4),+((y-b[0])/H).toFixed(4)];T[i]=[...n(s.k),...n(s.t),+((s.c-b[0])/H).toFixed(4),s.a];console.log('#',s.ad,JSON.stringify(T[i]))}
fs.writeFileSync('src/agiz-tablo.js',`// hazır hayvanların ağız çizgisi (elle işaretlendi, tools/denetim/agizoran.mjs): [köşe z,y, uç z,y, çene altı y, ağız modelde açık mı]; boya oranlı\nexport const AGIZ=${JSON.stringify(T)};\n`);await x.done();
