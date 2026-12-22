import{open}from'./run.mjs';import fs from'fs';import{execSync}from'child_process';const L=JSON.parse(process.argv[2]),ad=process.argv[3],sut=+(process.argv[4]||4);const x=await open('/out/t3.html');await x.p.evaluate(()=>init());let i=0;for(const a of L){try{console.log(await x.p.evaluate(a=>yap(...a),a));fs.writeFileSync(`out/_${i}.jpg`,Buffer.from((await x.p.evaluate(()=>R.domElement.toDataURL('image/jpeg',.9))).split(',')[1],'base64'))}catch(e){console.log('!!',JSON.stringify(a),e.message.slice(0,500));try{fs.unlinkSync(`out/_${i}.jpg`)}catch{}}i++}await x.done();
execSync(`python3 -c "
from PIL import Image,os
" 2>/dev/null || true`);fs.writeFileSync('/tmp/bir.py',`from PIL import Image
import os
n=${L.length};s=${sut};o=Image.new('RGB',(480*s,340*((n+s-1)//s)))
for i in range(n):
  f=f'/root/app/out/_{i}.jpg'
  if os.path.exists(f):o.paste(Image.open(f),(i%s*480,i//s*340))
o.save('/root/app/out/${ad}.jpg',quality=88)`);execSync('python3 /tmp/bir.py');
