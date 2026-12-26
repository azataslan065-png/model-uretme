// Uygulamanın gerçek telefon görünümünde hareketin verilen anı. Argüman: model hareket oran...
import{open}from'../run.mjs';
const x=await open('/out/t.html',{width:390,height:844},{deviceScaleFactor:1,hasTouch:true,isMobile:true}),p=x.p;
const w=async()=>{await p.waitForTimeout(200);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:120000})};
await p.goto(`http://localhost:${x.port}/dist/index.html`);await w();const L=await p.evaluate(()=>__y.hazirYukle());const[ad,h,...T]=process.argv.slice(2);
await p.evaluate(i=>__y.hazirAl(i),L.find(e=>e.ad===ad).i);await w();let k=0;
for(const t of T){await p.evaluate(([h,t])=>{const y=__y,g=y.st.model;const n=y.klipler_().find(n=>(y.RG_.modelKlibi(g,n).userData?.tr||n)===h);y.oyna(n);const{act,mixer}=y.mix();act.time=act.getClip().duration*t;act.paused=true;mixer.update(0)},[h,+t]);await p.waitForTimeout(900);await p.screenshot({path:`/tmp/tn/d/e${k++}.png`})}
await x.done();
