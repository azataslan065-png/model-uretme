// Hiçbir harekette gövde yere gömülmez: klip karelerinde en alçak nokta ölçülür, duruştaki zeminin altına inen kadar kök kemik kaldırılır.
import*as THREE from'three';
const V=THREE.Vector3;
export function yereOtur(o,c,reset){if(!c||c.userData?.otur)return c;c.userData||={};c.userData.otur=1;const u=o.userData,B=u.skeleton?.bones;if(!B||u.rig==='ozel')return c;
 const M=[];o.traverse(m=>{if(m.isSkinnedMesh&&!m.userData.tel&&m.name!=='Ağız içi')M.push(m)});if(!M.length)return c;
 const by=new Map(B.map(b=>[b.name,b])),sak=B.map(b=>[b.position.clone(),b.quaternion.clone(),b.scale.clone()]),v=new V(),ters=new THREE.Matrix4(),N=M.reduce((a,m)=>a+m.geometry.attributes.position.count,0),adim=Math.max(1,Math.floor(N/4000));
 /*insanda el ve ön kol sayılmaz: elde tutulan kılıç, mızrak gövdeyi havaya kaldırmasın*/const sec=M.map(m=>{const P=m.geometry.attributes.position,I=m.geometry.attributes.skinIndex,W=m.geometry.attributes.skinWeight,L=[];for(let i=0;i<P.count;i+=adim){if(u.rig==='human'&&I){let k=0;for(let j=1;j<4;j++)if(W.getComponent(i,j)>W.getComponent(i,k))k=j;if(/hand|lowerarm|thumb|index|middle|ring|pinky/i.test(m.skeleton.bones[I.getComponent(i,k)]?.name||''))continue}L.push(i)}return L});
 const dip=()=>{o.updateMatrixWorld(true);ters.copy(o.matrixWorld).invert();let y=1e9,ust=-1e9;for(let k=0;k<M.length;k++){const m=M[k];m.skeleton.update();const P=m.geometry.attributes.position;for(const i of sec[k]){v.fromBufferAttribute(P,i);m.applyBoneTransform(i,v);v.applyMatrix4(m.matrixWorld).applyMatrix4(ters);if(v.y<y)y=v.y;if(v.y>ust)ust=v.y}}return[y,ust]};
 reset(B[0]);const[z0,z1]=dip(),H=z1-z0;
 const tr=c.tracks.map(t=>{const[ad,oz]=t.name.split('.');return{b:by.get(ad),oz,it:t.createInterpolant()}}).filter(x=>x.b&&(x.oz==='position'||x.oz==='quaternion'));
 const n=Math.max(9,Math.min(49,Math.round(c.duration*16)+1)),d=[];
 for(let i=0;i<n;i++){reset(B[0]);const t=c.duration*i/(n-1);for(const x of tr)x.b[x.oz].fromArray(x.it.evaluate(t));d.push(Math.max(0,z0-dip()[0]-H*.01))}
 B.forEach((b,i)=>{b.position.copy(sak[i][0]);b.quaternion.copy(sak[i][1]);b.scale.copy(sak[i][2])});o.updateMatrixWorld(true);
 const en=Math.max(...d);if(en<H*.01)return c;
 /*uçan ve yüzen harekette sabit yükseklik; yerdekinde kare kare, yumuşatılmış ama hiçbir karede gerekenden az değil*/
 const sabit=/kanat|süzül|uçma|yüzme|Fly|Glide|Swim/i.test(c.name+' '+(c.userData.tr||'')),/*tek seferlik harekette son kare (yerde yatış) ilk kareye karışmaz*/tek=c.userData.tek||/^(Die|Sit|Stand|Pick|Jump|Fall|Take|Land|Turn)/i.test(c.name),j=i=>tek?Math.min(n-1,Math.max(0,i)):(i+n)%n,g=d.map((_,i)=>Math.max(d[j(i-1)],d[i],d[j(i+1)])),h=sabit?d.map(()=>en):g.map((x,i)=>Math.max(d[i],(g[j(i-1)]+2*x+g[j(i+1)])/4));
 const kok=B[0],L=new THREE.Matrix3().setFromMatrix4(ters.copy(o.matrixWorld).invert().multiply(kok.parent.matrixWorld)).invert(),yon=new V(0,1,0).applyMatrix3(L);
 const eski=c.tracks.find(t=>t.name===kok.name+'.position'),it=eski?.createInterpolant(),r0=kok.userData.rest||kok.position,
  zaman=[...new Set([...(eski?eski.times:[]),...h.map((_,i)=>Math.fround(c.duration*i/(n-1)))])].sort((a,b)=>a-b),deg=new Float32Array(zaman.length*3),p=new V();
 zaman.forEach((t,i)=>{if(it)p.fromArray(it.evaluate(t));else p.copy(r0);const f=Math.min(n-1,Math.max(0,t/c.duration*(n-1))),a=Math.floor(f),k=f-a;p.addScaledVector(yon,h[a]*(1-k)+h[Math.min(n-1,a+1)]*k);p.toArray(deg,i*3)});
 const yeni=new THREE.VectorKeyframeTrack(kok.name+'.position',zaman,deg);if(eski)c.tracks[c.tracks.indexOf(eski)]=yeni;else c.tracks.push(yeni);return c}
