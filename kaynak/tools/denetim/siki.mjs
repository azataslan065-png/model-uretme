// Sıkı hareket denetimi: her modelin her hareketinden 24 kare; ağın gerilmesi, zemine batma, döngü sıçraması, titreme sayılır.
// Kullanım: node tools/denetim/siki.mjs <tür ya da ad>... (ör. dort kus Kaplan) ; çıktı: her model bir JSON satırı
import{open}from'../run.mjs';
const x=await open('/out/t.html',{width:390,height:844},{deviceScaleFactor:1,hasTouch:true,isMobile:true}),p=x.p;let he=[];p.on('pageerror',e=>he.push(e.message));
const w=async()=>{await p.waitForTimeout(100);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:120000})};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();
const L=await p.evaluate(async()=>await __y.hazirYukle());
const S=process.argv.slice(2),M=L.filter(e=>!S.length||S.includes(e.t)||S.includes(e.ad)||S.includes(e.i)).slice(+(process.env.BAS||0),+(process.env.SON||1e9));
for(const e of M){try{await p.evaluate(i=>__y.hazirAl(i),e.i);await w();
const r=await p.evaluate(()=>{const y=__y,T=y.THREE,g=y.st.model,u=g.userData;y.oyna(null);if(!u.skeleton)return{iskelet:0};
 const mesh=[];g.traverse(o=>{if(o.isSkinnedMesh&&!o.userData.tel)mesh.push(o)});const kemik=u.skeleton.bones,v=new T.Vector3();
 const al=()=>{g.updateMatrixWorld(true);return mesh.map(m=>{m.skeleton.update();const P=m.geometry.attributes.position,o=new Float32Array(P.count*3);for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i);m.applyBoneTransform(i,v);v.applyMatrix4(m.matrixWorld);o[i*3]=v.x;o[i*3+1]=v.y;o[i*3+2]=v.z}return o})};
 y.RG_.resetPose(kemik[0]);const D=al(),kutu=new T.Box3().setFromObject(g),H=kutu.getSize(new T.Vector3()).length();
 let zem=1e9;for(const o of D)for(let i=1;i<o.length;i+=3)zem=Math.min(zem,o[i]);
 const kenar=mesh.map(m=>{const ix=m.geometry.index,n=ix?ix.count:m.geometry.attributes.position.count,E=[];for(let t=0;t<n;t+=3){const a=ix?ix.getX(t):t,b=ix?ix.getX(t+1):t+1,c=ix?ix.getX(t+2):t+2;E.push(a,b,b,c,c,a)}return E});
 const uz=(o,a,b)=>Math.hypot(o[a*3]-o[b*3],o[a*3+1]-o[b*3+1],o[a*3+2]-o[b*3+2]);
 const out=[];for(const n of y.klipler_()){let c;try{c=y.RG_.modelKlibi(g,n)}catch(z){out.push({k:n,hata:String(z).slice(0,60)});continue}
  const mx=new T.AnimationMixer(g);y.RG_.resetPose(kemik[0]);mx.clipAction(c).play();let ger=0,enger=0,bat=0,Q=[];
  for(let f=0;f<=24;f++){mx.setTime(c.duration*Math.min(f,23.999)/24);const P=al();Q.push(kemik.map(b=>b.getWorldQuaternion(new T.Quaternion())));
   let kot=0,top=0;P.forEach((o,mi)=>{const E=kenar[mi],d=D[mi];for(let i=0;i<E.length;i+=2){const l0=uz(d,E[i],E[i+1]),l=uz(o,E[i],E[i+1]);top++;/*gözle görülür: en az %1,2 boy uzamış ve iki katından fazla*/if(l-l0>.012*H&&l>2*l0){kot++;enger=Math.max(enger,(l-l0)/H)}}for(let i=1;i<o.length;i+=3)bat=Math.max(bat,(zem-o[i])/H)});ger=Math.max(ger,kot/top)}
  let sic=0,titr=0;kemik.forEach((b,j)=>{const ac=(p,q)=>p[j].angleTo(q[j]);let m=0;for(let f=1;f<=24;f++)m+=ac(Q[f],Q[f-1]);m/=24;sic=Math.max(sic,ac(Q[0],Q[24]))});
  /*titreme: ekrandaki gibi 30 kare/sn; dönüş hızının iki kare arasında ani değişmesi*/{const N=Math.max(8,Math.min(300,Math.round(c.duration*30))),R=[];for(let f=0;f<N;f++){mx.setTime(c.duration*f/N);R.push(kemik.map(b=>b.quaternion.clone()))}kemik.forEach((b,j)=>{for(let f=2;f<N;f++)titr=Math.max(titr,Math.abs(R[f][j].angleTo(R[f-1][j])-R[f-1][j].angleTo(R[f-2][j])))})}
  mx.stopAllAction();mx.uncacheRoot(g);y.RG_.resetPose(kemik[0]);
  out.push({k:c.userData?.tr||n,ger:+(ger*1000).toFixed(2),uz:+(enger*100).toFixed(1),bat:+(bat*100).toFixed(1),titr:Math.round(titr*57.3),sic:Math.round(sic*57.3)})}
 return{kemik:kemik.length,kl:out}});
console.log('#'+JSON.stringify({ad:e.ad,i:e.i,t:e.t,...r}))}catch(z){console.log('#'+JSON.stringify({ad:e.ad,i:e.i,hata:String(z.message).slice(0,120)}))}}
console.log(he.length?'HATA '+he.slice(0,3).join(' | '):'sayfa hatası yok');await x.done();
