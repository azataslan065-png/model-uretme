// Kare kare en alçak noktanın duruş zeminine göre yeri (boyun yüzdesi). Argüman: ad:hareket ...
import{open}from'../run.mjs';
const x=await open('/out/t.html',{width:390,height:844},{deviceScaleFactor:1,hasTouch:true,isMobile:true}),p=x.p;
const w=async()=>{await p.waitForTimeout(150);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:120000})};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();const L=await p.evaluate(()=>__y.hazirYukle());
for(const a of process.argv.slice(2)){const[ad,h]=a.split(':');await p.evaluate(i=>__y.hazirAl(i),L.find(e=>e.ad===ad).i);await w();
 console.log(a,await p.evaluate(h=>{const y=__y,T=y.THREE,g=y.st.model,u=g.userData,b=u.skeleton.bones,v=new T.Vector3();y.oyna(null);const n=y.klipler_().find(n=>(y.RG_.modelKlibi(g,n).userData?.tr||n)===h);if(!n)return'yok';const c=y.RG_.modelKlibi(g,n),M=[];g.traverse(o=>{if(o.isSkinnedMesh&&!o.userData.tel)M.push(o)});
  const olc=()=>{g.updateMatrixWorld(true);let t=1e9,e=1e9,ust=-1e9;for(const m of M){m.skeleton.update();const P=m.geometry.attributes.position,I=m.geometry.attributes.skinIndex,W=m.geometry.attributes.skinWeight;for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i);m.applyBoneTransform(i,v);v.applyMatrix4(m.matrixWorld);let k=0;for(let j=1;j<4;j++)if(W.getComponent(i,j)>W.getComponent(i,k))k=j;const el=/hand|lowerarm|thumb|index|middle|ring|pinky/i.test(m.skeleton.bones[I.getComponent(i,k)].name);t=Math.min(t,v.y);if(!el)e=Math.min(e,v.y);ust=Math.max(ust,v.y)}}return[t,e,ust]};
  y.RG_.resetPose(b[0]);const[z,,u1]=olc(),H=u1-z,mx=new T.AnimationMixer(g);mx.clipAction(c).play();const G=[],S=[];for(let f=0;f<20;f++){mx.setTime(c.duration*f/20);const[t,e]=olc();G.push(Math.round((e-z)/H*100));S.push(Math.round((t-z)/H*100))}mx.stopAllAction();y.RG_.resetPose(b[0]);return'gövde '+G.join(' ')+' | silah dahil en alçak '+Math.min(...S)},h))}
await x.done();
