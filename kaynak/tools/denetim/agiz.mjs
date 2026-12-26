// Ağız denetimi: canlı hazır modellerde çene kemiğine bağlı köşe sayısı, ağız hareketinde köşelerin başa göre en büyük açılması (kafa boyuna oranla) ve 4 bakış görüntüsü.
import{open}from'../run.mjs';import fs from'fs';
const x=await open('/out/t.html',{width:600,height:600}),p=x.p;const w=async()=>{await p.waitForTimeout(100);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:120000})};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();const L=await p.evaluate(async()=>await __y.hazirYukle());
const S=process.argv.slice(2),M=L.filter(e=>S.includes(e.t)||S.includes(e.ad));fs.mkdirSync('/tmp/tn/agiz',{recursive:true});
for(const e of M){try{await p.evaluate(i=>__y.hazirAl(i),e.i);await w();
const r=await p.evaluate(()=>{const y=__y,T=y.THREE,g=y.st.model,u=g.userData;y.oyna(null);if(!u.skeleton)return{iskelet:0};const kem=u.skeleton.bones,bn=kem.map(b=>b.name),ci=bn.indexOf('cene'),bi=bn.indexOf('bas');
 const tr=n=>{try{return y.RG_.modelKlibi(g,n).userData?.tr||n}catch{return n}},K=y.klipler_(),ag=K.filter(n=>/Kükre|Havla|Miyav|Kişne|Böğür|Mele|Uluma|Homurdan|Ciyak|Bağır|Vırak|Ağız|Otla|Yem|Kokla|Isır|Yeme|Çığlık/i.test(y.gor?.(n)||tr(n)));
 if(ci<0)return{cene:-1,klip:ag.map(tr)};
 const ms=[];g.traverse(o=>{if(o.isSkinnedMesh&&!o.userData.tel)ms.push(o)});const kose=[];let top=0;ms.forEach(m=>{const SI=m.geometry.attributes.skinIndex,SW=m.geometry.attributes.skinWeight;top+=SI.count;for(let i=0;i<SI.count;i++){let s=0;for(let q=0;q<4;q++)if(SI.getComponent(i,q)===ci)s+=SW.getComponent(i,q);if(s>.4)kose.push([m,i])}});
 const bas=kem[bi],yer=()=>{g.updateMatrixWorld(true);const inv=bas.matrixWorld.clone().invert();return kose.map(([m,i])=>{m.skeleton.update();const v=new T.Vector3().fromBufferAttribute(m.geometry.attributes.position,i);m.applyBoneTransform(i,v);return v.applyMatrix4(m.matrixWorld).applyMatrix4(inv).applyMatrix4(bas.matrixWorld)})};
 y.RG_.resetPose(kem[0]);const D=yer();const bb=new T.Box3().setFromObject(g),H=bb.getSize(new T.Vector3()).length();
 const R=[];for(const n of ag.length?ag:[]){const c=y.RG_.modelKlibi(g,n),mx=new T.AnimationMixer(g);y.RG_.resetPose(kem[0]);mx.clipAction(c).play();let en=0;for(let f=0;f<20;f++){mx.setTime(c.duration*f/20);g.updateMatrixWorld(true);const inv=bas.matrixWorld.clone().invert(),rest=[];const P=kose.map(([m,i])=>{m.skeleton.update();const v=new T.Vector3().fromBufferAttribute(m.geometry.attributes.position,i);m.applyBoneTransform(i,v);return v.applyMatrix4(m.matrixWorld).applyMatrix4(inv)});mx.stopAllAction();y.RG_.resetPose(kem[0]);g.updateMatrixWorld(true);const bm=bas.matrixWorld.clone();P.forEach((v,i)=>en=Math.max(en,v.applyMatrix4(bm).distanceTo(D[i])));mx.clipAction(c).play()}mx.stopAllAction();mx.uncacheRoot(g);y.RG_.resetPose(kem[0]);R.push([c.userData?.tr||n,+(en/H*100).toFixed(1)])}
 return{cene:kose.length,top,klip:R}});
console.log('#'+JSON.stringify({ad:e.ad,t:e.t,...r}))}catch(z){console.log('#'+JSON.stringify({ad:e.ad,hata:String(z.message).slice(0,100)}))}}
await x.done();
