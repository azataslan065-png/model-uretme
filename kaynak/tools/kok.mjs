import{open}from'./run.mjs';import{execSync}from'child_process';execSync('rm -rf /root/app/out/kok; cp -r /home/claude/model-uretme /root/app/out/kok');const x=await open('/out/kok/index.html',{width:390,height:844},{hasTouch:true,isMobile:true,deviceScaleFactor:2});const p=x.p;
// APK kaydetme köprüsünü taklit et
await p.addInitScript(()=>{window.__d={};let n=0;window.ModelDosya={basla(a){__d[++n]={a,b:0,k:0};return n},ekle(i,s){__d[i].b+=atob(s).length;return true},bitir(i){__d[i].k=1}}});await p.reload();
const w=async()=>{await p.waitForTimeout(300);await p.waitForFunction(()=>window.__y?.st.model&&!__y.st.busy,null,{timeout:150000});await p.waitForTimeout(400)};await w();await p.screenshot({path:'out/kok.png'});
for(const f of['glb','fbx','stl'])await p.evaluate(f=>__y.aktar(f),f);console.log(await p.evaluate(()=>[document.title,JSON.stringify(__d),__y.st.hata]));await x.done();
