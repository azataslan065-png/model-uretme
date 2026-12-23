// CMU hareket arşivinden seçilenleri kırpıp insan iskeletine aktarır → data/hareket/cmu.json
import*as THREE from'three';import fs from'fs';import zlib from'zlib';import{aktar}from'../src/aktarim.js';
const V=THREE.Vector3,Q=THREE.Quaternion,K='/root/ext/cmu-mocap/data/';
const L=`
05_06|Bale: çember ve dönüş|dans|0|7
05_08|Bale: havada bacak|dans|0|6
05_11|Bale: piruet|dans|0|6
05_13|Bale: küçük sıçrayış|dans|0|6
05_17|Bale: büyük jete|dans|0|6
49_04|Koşup sıçrama|dans|0|4
49_09|Bale: arabesk|dans|0|7
49_18|Tek ayakta denge|spor|0|7
60_01|Salsa 1|dans|1|3-7
60_05|Salsa 2|dans|1|3-7
60_12|Salsa 3|dans|1|3-7
61_01|Salsa 4 (eş)|dans|1|3-7
61_08|Salsa 5 (eş)|dans|1|3-7
90_30|Rus dansı|dans|1|2-6
90_31|Rus dansı 2|dans|1|2-6
90_28|Breakdans|dans|0|8
85_10|Breakdans finali|dans|0|7
85_05|Amuda kalkıp tekme|dans|0|6
85_08|Breakdans: helikopter|dans|0|6
85_04|Hızlı ayak oyunu|dans|0|8
120_21|Robot dansı|dans|1|3-8
120_05|Neşeli dans|dans|1|3-7
113_04|Serbest dans|dans|1|3-8
111_05|Serbest dans 2|dans|1|3-8
90_33|Yerde bacak savurma|dans|0|7
49_06|Çember|spor|0|4
90_02|Çember 2|spor|0|4
90_01|Geriye yuvarlanma|spor|0|5
90_08|Yan takla|spor|0|4
90_11|Elle öne perende|spor|0|4
90_14|Elle öne perende 2|spor|0|4
88_01|Geri takla (akrobat)|spor|0|4
88_05|Çemberden geri takla|spor|0|6
89_05|Baş aşağı dönüş|spor|0|7
90_19|Maymun taklası|spor|0|4
85_02|Dönerek zıplama|spor|0|4
10_01|Futbol: şut|spor|0|4
10_03|Futbol: plase|spor|0|4
11_01|Futbol: uzun top|spor|0|4
124_01|Beyzbol: atış|spor|0|5
124_07|Beyzbol: vuruş|spor|0|4
124_03|Basketbol: şut|spor|0|4
124_05|Basketbol: sıçrayarak şut|spor|0|4
124_06|Basketbol: turnike|spor|0|5
102_10|Basketbol: koşu|spor|1|.6-1.6
102_11|Basketbol: sola dönüş|spor|0|5
102_18|Basketbol: aldatma|spor|0|5
102_27|Basketbol: savunma|spor|1|1-4
124_09|Frizbi atma|spor|0|4
124_12|Alttan atış|spor|0|4
64_01|Golf salınışı|spor|0|5
64_11|Golf: kısa vuruş|spor|0|5
125_01|Kurbağalama yüzme|spor|1|1-3
125_05|Kelebek yüzme|spor|1|1-3
126_01|Sırtüstü yüzme|spor|1|1-3
126_10|Kulaç yüzme|spor|1|1-3
13_29|Isınma hareketleri|spor|0|9
111_38|Yoga 1|spor|0|9
111_40|Yoga 2|spor|0|9
113_28|Yoga 3|spor|0|9
111_32|Esneyip gerinme|jest|0|7
79_93|Ağırlık kaldırma|spor|0|7
79_95|Kürek çekme|spor|1|1-4
14_01|Boks: kombinasyon|dovus|0|8
14_02|Boks: çalışma|dovus|0|8
13_17|Boks: gölge boksu|dovus|0|8
80_10|Boks: savunma|dovus|0|7
135_04|Karate: ön tekme|dovus|0|4
135_07|Karate: yuvarlak tekme|dovus|0|4
135_11|Karate: yan tekme|dovus|0|4
135_09|Karate: hamleli yumruk|dovus|0|5
135_10|Karate: bıçak el blok|dovus|0|5
135_05|Karate: alt blok|dovus|0|5
135_06|Karate katası: Heian Shodan|dovus|0|14
135_02|Karate katası: Empi|dovus|0|14
90_05|Sıçrayarak tekme|dovus|0|4
88_06|Sıçrayıp dönerek tekme|dovus|0|5
87_01|Dönen uçan tekme|dovus|0|5
111_19|Yumruk ve tekme|dovus|0|6
105_19|Asker yürüyüşü|yuru|1|.8-2.4
138_01|Uygun adım|yuru|1|.8-2.4
105_05|Mumya yürüyüşü|zombi|1|1-3
104_41|Zombi yürüyüşü (gerçek)|zombi|1|1-3.5
104_03|Frankenstein yürüyüşü|zombi|1|1-3
105_13|Üzgün yürüyüş|yuru|1|.9-2.6
105_12|Havalı yürüyüş|yuru|1|.9-2.6
105_30|Podyum yürüyüşü|yuru|1|.9-2.6
105_33|Maço yürüyüşü|yuru|1|.9-2.6
105_32|Korkulu yürüyüş|yuru|1|.9-2.8
105_20|Utangaç yürüyüş|yuru|1|.9-2.8
105_25|Bacak sürüyerek yürüme|yuru|1|.9-3
105_26|Karnını tutarak yürüme|yuru|1|.9-3
105_17|Hızlı yürüyüş|yuru|1|.7-2
104_44|Tavırlı yürüyüş|yuru|1|.8-2.4
132_14|Paytak yürüyüş|yuru|1|.8-2.4
132_29|Zıpzıp yürüyüş|yuru|1|.8-2.4
132_23|Sol ayakla sekme|yuru|1|.4-1.4
132_40|Kaskatı yürüyüş|yuru|1|.8-2.4
120_08|Çizgi film sinsi yürüyüşü|yuru|1|1-4
120_17|Çizgi film yürüyüşü|yuru|1|.7-2.4
139_29|Sinsice ilerleme|yuru|1|1-4
127_24|Koşup takla atma|zipla|0|5
127_26|Koşup üstünden atlama|zipla|0|4
127_30|Koşup altından geçme|zipla|0|4
127_05|Koşup ani durma|zipla|0|4
127_15|Koşarken sola dönme|zipla|0|4
127_16|Koşarken sağa dönme|zipla|0|4
13_11|İleri atlama|zipla|0|4
105_46|Zıplayıp dönme|zipla|0|4
49_02|Zıplayıp sekme|zipla|1|.5-2
111_27|Merdiven çıkma|zipla|0|7
01_02|Parkta tırmanma|zipla|0|9
90_17|Muz kabuğuna basma|yara|0|4
90_18|Ayağı kayıp düşme|yara|0|4
90_16|Yüzüstü düşme|yara|0|4
104_13|Tökezleme|yara|0|5
139_18|Sırtüstünden kalkma|yara|0|6
113_08|Yatıp kalkma|otur|0|9
111_09|Sandalyeden kalkma (doğal)|otur|0|5
14_30|Bacak bacak üstüne oturma|otur|0|8
13_04|Çenesi elinde oturma|otur|0|8
13_14|Kahkaha|jest|0|6
79_72|Hıçkırarak ağlama|jest|0|7
79_73|Korkma|jest|0|6
79_69|Sevinme|jest|0|6
80_48|Tartışma|jest|0|8
111_25|Omuz silkme|jest|0|4
111_04|Reverans|jest|0|5
120_15|Şaşırma (çizgi film)|jest|0|5
13_26|Trafik yönetme|jest|0|8
139_25|Yol tarif etme|jest|0|7
139_01|Etrafa bakınma|jest|0|7
120_04|Orkestra yönetme|is|1|2-7
79_17|Keman çalma|is|1|1.5-6
79_19|Piyano çalma|is|1|1.5-6
79_36|Telefon açma|is|0|6
79_78|Kamerayla çekme|is|0|6
79_85|Dizüstünde yazma|is|1|1.5-6
79_81|Diş fırçalama|is|1|1-5
79_84|Saç tarama|is|1|1-5
79_12|Yemek yeme|is|1|2-7
13_07|İçecek içme|is|0|8
13_20|Cam silme|is|1|1-5
13_23|Yer süpürme|is|1|1-5
14_13|Paspas yapma|is|1|1-5
79_77|Elektrik süpürgesi|is|1|1-5
79_43|Boya yapma|is|1|1-5
79_10|Soğan doğrama|is|1|.8-4
79_16|Alışveriş|is|0|7
79_23|Ceket giyme|is|0|8
79_89|Bebek sallama|is|1|1.5-5
79_25|Ağır kutu taşıma|is|0|8
79_87|Tırmıklama|is|1|1-5
79_31|Tahtaya yazma|is|1|1.5-6
80_14|Ders anlatma|jest|0|9
80_49|Goril taklidi|jest|0|7
79_47|Tavuk taklidi|jest|0|6
79_64|Penguen taklidi|jest|0|6
79_56|T-rex taklidi|jest|0|6
79_86|Yayla ok atma|silah|0|6
139_05|Belinden silah çekme|silah|0|5
02_07|Kılıç dövüşü|silah|0|8
02_09|Kılıç dövüşü 2|silah|0|8
120_03|Sihirli değnek|buyu|0|7
09_01|Tam gaz koşu|yuru|1|.4-1
16_35|Sportif koşu|yuru|1|.4-1.2
`.trim().split('\n').map(l=>{const[f,a,g,d,m]=l.split('|');return{f,a,g,l:+d,m}});
const h=JSON.parse(zlib.gunzipSync(fs.readFileSync('data/pack.bin.gz')).subarray(4).toString('utf8').slice(0,0)||'null')||(()=>{const b=zlib.gunzipSync(fs.readFileSync('data/pack.bin.gz')),n=b.readUInt32LE(0);return JSON.parse(b.subarray(4,4+n).toString())})();
const R=h.rigs.human.b,W=[];R.forEach(([n,p,t,q,s],i)=>{const m=new THREE.Matrix4().compose(new V(...t),new Q(...q),new V(...s));W.push(p<0?m:W[p].clone().multiply(m))});const T={names:R.map(b=>b[0]),par:R.map(b=>b[1]),pos:W.map(m=>new V().setFromMatrixPosition(m)),rot:W.map(m=>{const q=new Q();m.decompose(new V(),q,new V());return q})};
const ROL={pelvis:'Hips',spine_01:'LowerBack',spine_02:'Spine',spine_03:'Spine1',neck_01:'Neck1',head:'Head'};for(const[s,S]of[['l','Left'],['r','Right']])Object.assign(ROL,{['clavicle_'+s]:S+'Shoulder',['upperarm_'+s]:S+'Arm',['lowerarm_'+s]:S+'ForeArm',['hand_'+s]:S+'Hand',['thigh_'+s]:S+'UpLeg',['calf_'+s]:S+'Leg',['foot_'+s]:S+'Foot',['ball_'+s]:S+'ToeBase'});
function bvh(f){const s=fs.readFileSync(f,'utf8').split(/\r?\n/);const J=[],yig=[];let i=0,nc=0;for(;i<s.length;i++){const t=s[i].trim().split(/\s+/);if(t[0]==='ROOT'||t[0]==='JOINT'){J.push({n:t[1],p:yig.at(-1)??-1});yig.push(J.length-1)}else if(t[0]==='End'){yig.push(-2)}else if(t[0]==='}')yig.pop();else if(t[0]==='OFFSET'&&yig.at(-1)>=0)J[yig.at(-1)].o=new V(+t[1],+t[2],+t[3]);else if(t[0]==='CHANNELS'){J[yig.at(-1)].c=t.slice(2);J[yig.at(-1)].b=nc;nc+=+t[1]}else if(t[0]==='MOTION')break}const N=+s[i+1].split(':')[1],dt=+s[i+2].split(':')[1],F=[];for(let k=0;k<N;k++){const v=s[i+3+k]?.trim().split(/\s+/).map(Number);if(v&&v.length>=nc)F.push(v)}return{J,F,dt}}
const X=new V(1,0,0),Y=new V(0,1,0),Z=new V(0,0,1);
const poz=(B,v)=>{const q=[],p=[];B.J.forEach((j,i)=>{const l=new Q(),o=j.o.clone();j.c.forEach((c,k)=>{const a=v[j.b+k];if(c==='Xposition')o.x=a;else if(c==='Yposition')o.y=a;else if(c==='Zposition')o.z=a;else l.multiply(new Q().setFromAxisAngle(c[0]==='X'?X:c[0]==='Y'?Y:Z,a*Math.PI/180))});if(j.p<0){q.push(l);p.push(o)}else{q.push(q[j.p].clone().multiply(l));p.push(o.applyQuaternion(q[j.p]).add(p[j.p]))}});return{q,p}};
const out=[];for(const c of L){const f=`${K}${c.f.slice(0,2).padStart(3,'0').length&&('0'.repeat(3-c.f.split('_')[0].length)+c.f.split('_')[0])}/${c.f}.bvh`;if(!fs.existsSync(f)){console.log('YOK',f);continue}const B=bvh(f),ad=Math.max(1,Math.round(1/24/B.dt)),ix=n=>B.J.findIndex(j=>j.n===n);const R0=poz(B,B.F[0]);let K_=[];for(let i=1;i<B.F.length;i+=ad)K_.push(poz(B,B.F[i]));if(K_.length<8){console.log('KISA',c.f);continue}
 // hareketli bölümü bul
 const key=Object.values(ROL).map(ix),fark=(a,b)=>{let s=0;for(const k of key)s+=1-Math.abs(a.q[k].dot(b.q[k]));return s};const hz=K_.map((k,i)=>i?fark(k,K_[i-1]):0),yum=hz.map((_,i)=>{let s=0,n=0;for(let d=-4;d<=4;d++)if(hz[i+d]!==undefined){s+=hz[i+d];n++}return s/n}),mx=[...yum].sort((a,b)=>a-b)[yum.length*.9|0];let a=0,b=K_.length-1;
 let dl=c.l;if(c.l){const[m0,m1]=c.m.split('-').map(Number);let en=1e9;const A0=Math.floor(K_.length*.12),A1=Math.floor(K_.length*.92);for(let i=A0;i<A1;i+=2)for(let n=Math.max(8,Math.round(m0*24));n<=Math.round(m1*24)&&i+n<A1;n+=1){let v=fark(K_[i],K_[i+n])+.7*fark(K_[i+1],K_[i+n+1])+.7*fark(K_[i-1]||K_[i],K_[i+n-1]);let e=0;for(let k=i;k<i+n;k+=3)e+=yum[k];e/=n/3;if(e<mx*.3)v+=.5;v+=.004*(m1*24-n)/24;if(v<en){en=v;a=i;b=i+n}}c.dv=en;if(en>.6){c.l=0;c.m=m1}}
 if(!c.l){a=0;b=K_.length-1;const es=mx*.16;while(a<b&&yum[a]<es)a++;while(b>a&&yum[b]<es)b--;a=Math.max(0,a-5);b=Math.min(K_.length-1,b+7);const M=Math.round(+c.m*24);if(b-a>M){/*en hareketli pencere*/let en=-1,s0=a;let s=0;for(let i=a;i<=b;i++){s+=yum[i];if(i-a>=M)s-=yum[i-M];if(i-a>=M&&s>en){en=s;s0=i-M}}a=s0;b=s0+M}}
 K_=K_.slice(a,b+1);const n=K_.length;
 // başlangıçta öne (+z) baksın
 const f0=ix('LeftUpLeg'),f1=ix('RightUpLeg'),y0=K_[0].p[f0].clone().sub(K_[0].p[f1]),D=new Q().setFromAxisAngle(Y,-Math.atan2(-y0.z,y0.x)),yr=R0.p[f0].clone().sub(R0.p[f1]),Dr=new Q().setFromAxisAngle(Y,-Math.atan2(-yr.z,yr.x)),x0=K_[0].p[0].clone();
 const h0=R0.p[ix('Hips')],kok0=new V(0,h0.y-Math.min(...R0.p.map(p=>p.y)),0),yer=Math.min(...R0.p.map(p=>p.y));let zem=1e9;for(const k of K_)for(const p of[ix('LeftToeBase'),ix('RightToeBase'),ix('LeftFoot'),ix('RightFoot')])zem=Math.min(zem,k.p[p].y);const zmin=[...K_.map(k=>Math.min(k.p[ix('LeftToeBase')].y,k.p[ix('RightToeBase')].y))].sort((a,b)=>a-b)[n*.1|0]-(Math.min(R0.p[ix('LeftToeBase')].y,R0.p[ix('RightToeBase')].y)-yer);
 const src={n,wq:(r,i)=>D.clone().multiply(K_[i].q[ix(ROL[r])]),rq:r=>Dr.clone().multiply(R0.q[ix(ROL[r])]),rp:r=>R0.p[ix(ROL[r])].clone().applyQuaternion(Dr),kok:i=>K_[i].p[0].clone().sub(x0).setY(0).applyQuaternion(D).setY(K_[i].p[0].y-zmin),kok0};
 const o=aktar(src,T,ROL);
 // titreşimi yumuşat, döngüyü kapat
 const yq=(t,w)=>{const s=t.slice(),q=new Q(),r=new Q();for(let i=0;i<n;i++){q.fromArray(s,i*4);for(const d of[-1,1]){const j=i+d;if(j<0||j>=n)continue;r.fromArray(s,j*4);q.slerp(r,w)}q.toArray(t,i*4)}};
 o.q.forEach(t=>yq(t,.2));if(c.l){const B_=Math.min(8,n>>2),q=new Q(),r=new Q();o.q.forEach(t=>{r.fromArray(t,0);const s=new Q().fromArray(t,(n-1)*4),D=r.clone().multiply(s.invert());for(let k=0;k<B_;k++){const i=n-B_+k,u=(k+1)/B_;q.fromArray(t,i*4);q.premultiply(new Q().slerp(D,u*u*(3-2*u)));q.toArray(t,i*4)}});for(let k=0;k<B_;k++){const i=n-B_+k,u=(k+1)/B_;o.p[i*3+1]+=(o.p[1]-o.p[(n-1)*3+1])*0;if(k<B_-1)o.p[i*3+1]=o.p[i*3+1]*(1-u)+o.p[1]*u;else o.p[i*3+1]=o.p[1]}}
 out.push({i:'cmu-'+c.f,a:c.a,g:c.g,l:c.l,d:+((n-1)/24).toFixed(4),n,q:T.names.map((nm,k)=>ROL[nm]?Array.from(o.q[k],v=>+v.toFixed(5)):null),p:Array.from(o.p,v=>+v.toFixed(4))});console.log(c.f,c.a,n,'kare',c.l?'döngü farkı '+c.dv.toFixed(3):'',`(${K_.length}/${B.F.length/ad|0})`)}
fs.mkdirSync('data/hareket',{recursive:true});fs.writeFileSync('data/hareket/cmu.json',JSON.stringify(out));console.log(out.length);
