globalThis.self=globalThis;globalThis.ProgressEvent=class{};
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';import {MeshoptDecoder} from 'meshoptimizer';import fs from 'fs';
const M='/root/ext/m2m/static/assets/';const L=new GLTFLoader();L.setMeshoptDecoder(MeshoptDecoder);await MeshoptDecoder.ready;
const src=fs.readFileSync('tools/pack.py','utf8');const list=[...src.matchAll(/^ (\w+)=\{(.*)\}[,)]/gm)].flatMap(m=>[...m[2].matchAll(/'([^']+)':'([^']+)'/g)].map(x=>[m[1],x[2]]));
const out={};for(const[r,f]of list){const b=fs.readFileSync(`${M}${r}/animations/${f}.glb`);const g=await new Promise((o,e)=>L.parse(b.buffer.slice(b.byteOffset,b.byteOffset+b.length),'',o,e));
 out[r+'/'+f]=g.animations[0].tracks.map(t=>[t.name.replace(/\.(quaternion|position|scale)$/,''),t.name.split('.').pop(),Array.from(t.times),Array.from(t.values)]);}
fs.writeFileSync('data/clips.json',JSON.stringify(out));console.log(list.length)
