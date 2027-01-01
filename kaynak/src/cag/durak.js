// Duraklar: her biri gerçek bir fosil birimine dayanan yer ve zaman
const K=(d,s,o={})=>({d,s,...o});
export const DURAK={
 g1:{ad:'Güneybatı Pangea',hava:['cisenti','yagmur','sisli','aksam'],tabaka:['#6d6a62','#8a7d72','#7d5a4c','#9a9284','#5f6660','#84685a'],tabakaS:2.6,tac:['#1a2a14','#2c3a20'],su:{emi:[1.1,.78,1.15],sac:'#5a5434'},
  katman:[K('brown_mud_03',2.2,{p:.95}),K('gravelly_sand',2.4,{ton:'#cfc6b4',p:1.05}),K('dry_river_pebbles',1.6,{ton:'#cfcac2'}),K('Ground048',1.7,{ton:'#d8cdbb'}),K('Moss001',1.5,{ton:'#d3dcb8',p:.9}),K('forest_ground_04',2.3,{ton:'#c9b9a4'}),K('mud_cracked_dry_riverbed_002',2.4,{ton:'#c8c0b2'}),K('dry_ground_rocks',3.4),K('rock_boulder_dry',5,{ton:'#8d857b',p:.8})]},
 g2:{ad:'Batı Pangea',hava:['acik','ikindi','aksam','yagmur'],tabaka:['#8b4a38','#b58f7c','#6c5a66','#c4b3a2','#7c3c30','#8f8ba0'],tabakaS:2.9,tac:['#26301a','#3e4228'],su:{emi:[.85,1.0,1.7],sac:'#7a5634'},
  katman:[K('brown_mud_03',2.2,{ton:'#e2b49a'}),K('gravelly_sand',2.4,{ton:'#f0d2b4',p:1.1}),K('dry_river_pebbles',1.6,{ton:'#e0c8b4'}),K('Ground048',1.7,{ton:'#e6cdb4'}),K('Moss001',1.5,{ton:'#d6d8a8',p:.9}),K('red_mud_stones',2.6,{ton:'#d9c2b2'}),K('mud_cracked_dry_riverbed_002',2.4,{ton:'#e6c2a8',p:1.1}),K('dry_ground_rocks',3.4),K('rock_face',5,{ton:'#d8c0b0'})]},
 g3:{ad:'Orta Pangea',hava:['ikindi','acik','yagmur','aksam'],tabaka:['#8a4038','#a06a58','#6e3a3c','#b79a86','#7a342e','#86606a'],tabakaS:2.2,tac:['#222e18','#3a4226'],su:{emi:[.9,1.0,1.5],sac:'#6e4c34'},
  katman:[K('brown_mud',2.3,{ton:'#d8a490'}),K('damp_beach_sand',2.2,{ton:'#e6c8b4',p:1.25}),K('dry_river_pebbles',1.6,{ton:'#d8c0b0'}),K('Ground048',1.7,{ton:'#e0c8b2'}),K('Moss001',1.5,{ton:'#d2daac',p:.9}),K('red_laterite_soil_stones',2.5,{ton:'#d8c6ba',p:1.08}),K('mud_cracked_dry_03',2.4,{ton:'#b8806a',p:.9}),K('dry_ground_rocks',3.4),K('rock_face',5,{ton:'#d0b0a4'})]},
 g4:{ad:'Yarılan kıta',hava:['puslu','kul'],tabaka:['#6c4438','#86685a','#584a4c','#94806e','#5e3a32','#6c6468'],tabakaS:3,tac:['#2a2c1c','#3a3626'],su:{emi:[1.1,1.1,1.3],sac:'#4a4034'},
  katman:[K('brown_mud',2.3,{ton:'#c8b0a0'}),K('gravelly_sand',2.4,{ton:'#c4b4a2'}),K('dry_river_pebbles',1.6,{ton:'#c2b6aa'}),K('burned_ground_01',2.4,{ton:'#e8dcd0',p:1.1}),K('dry_mud_field_001',2.4),K('forest_ground_04',2.3,{ton:'#c4a890'}),K('mud_cracked_dry_riverbed_002',2.4,{ton:'#c0aea0'}),K('dry_ground_rocks',3.4),K('dark_rock_02',5.5,{ton:'#e0dcd8',p:1.5}),K('Lava001',4,{a:'_e'})],lav:{yarik:[[-210,-452],[440,-430]],kol:22,baca:7,sinir:-225,tohum:9}}
};

/* ---- bitki türleri ---- */
import*as Y from'./bitkiyap.js';import{ss,kis}from'./yukle.js';
const kuruY=(A,x,z,a=.25)=>A.y(x,z)-A.suY(x,z)>a,egim=(A,x,z)=>{const e=2;return Math.hypot(A.y(x+e,z)-A.y(x-e,z),A.y(x,z+e)-A.y(x,z-e))/(2*e)};
// yavaş değişen kümelenme
const kume=(x,z,f,t=0)=>.5+.5*Math.sin(x*f+1.7*Math.sin(z*f*.7+t)+t)*Math.cos(z*f*.9+1.3*Math.sin(x*f*.6+t*2));
const dis=(x,z)=>Math.max(Math.abs(x),Math.abs(z))>512;
const agac=(o,e,n,t)=>(A,x,z)=>{if(dis(x,z))return .22*(kume(x,z,.011,3)>.45);if(!kuruY(A,x,z,.45)||egim(A,x,z)>.75)return 0;const O=A.w(12,x,z),E=A.w(13,x,z),K=A.w(14,x,z),N=A.w(11,x,z);return(O*o+E*e*kume(x,z,.03,t)+n*ss(.5,.85,N)*kume(x,z,.021,t+2))*(1-K)};
const ot=f=>(A,x,z)=>{if(dis(x,z)||!kuruY(A,x,z,.10))return 0;const e=egim(A,x,z);if(e>.8)return 0;return f({O:A.w(12,x,z),E:A.w(13,x,z),K:A.w(14,x,z),T:A.w(15,x,z),V:A.w(16,x,z),N:A.w(11,x,z),kum:A.w(1,x,z),cam:A.w(0,x,z),cat:A.w(6,x,z),cak:A.w(2,x,z),tas:A.w(8,x,z),x,z,e})};
const kiyi=(a,b)=>(A,x,z)=>{if(dis(x,z))return 0;const s=A.suY(x,z);if(s<-40)return 0;const d=s-A.y(x,z);return d>a&&d<b&&A.w(1,x,z)<.45?1:0};
const KAYA=[['namaqualand_boulder_03'],['namaqualand_boulder_05'],['namaqualand_boulder_06'],['namaqualand_boulder_02']],YOSK=[['rock_moss_set_01'],['rock_moss_set_02']],UFAK=[['namaqualand_rocks_01'],['namaqualand_boulders_01']],DAL=[['dry_branches_medium_01'],['bark_debris_01']];
export function turler(d){const g1=d==='g1',g2=d==='g2',g3=d==='g3',g4=d==='g4',nemli=g1?1:g3?.75:g4?.45:.6,kur=g1?0:g2?.14:g3?.10:.55,yos=g1?1:g3?.5:.25,olu=g4?1:0;const T=[];const ek=o=>T.push({tohum:T.length*101+7,n:2,olcek:[.8,1.25],...o});
 ek({ad:'kozalak',uret:Y.kozalak,n:olu?3:5,d:[26,85],uzak:1,uzakD:700,kabuk:g1?'bark_brown_02':'pine_bark',yosun:yos,hucre:13,sik:4,olcek:[.42,1.15],carp:.75,kur:kur*.8,p:{H:g1?34:g4?27:36,...(olu?{dal:54,olu:.75}:{})},yogun:agac(olu?.34:.80,.05,.10,1),ton:[.92,.95,.9]});
 ek({ad:'serit',uret:Y.kozalak,n:3,d:[22,70],uzak:1,uzakD:520,kabuk:'japanese_cedar_bark',yosun:yos*.6,hucre:12,sik:2,olcek:[.6,1.2],carp:.35,kur,p:{H:15,tip:'serit',koni:1,dal:80,en:.25,kal:.014,kart:.95,sik:3.6,olu:.16},yogun:agac(.42,g3?.16:.10,.16,2.2)});
 if(olu)ek({ad:'kuru',uret:Y.kuru,n:3,d:[24,80],uzak:1,uzakD:520,kabuk:'japanese_cedar_bark',hucre:13,sik:3,olcek:[.7,1.3],carp:.4,yanik:.8,tonK:'#b0a8a0',yogun:agac(.42,.15,.05,4)});
 else ek({ad:'baiera',uret:Y.ginkgo,n:2,d:[22,70],uzak:1,uzakD:460,kabuk:'knotted_pine_bark',yosun:yos*.5,hucre:14,sik:2,olcek:[.7,1.15],carp:.3,kur,yogun:agac(.08,.07,.34,3.3),ton:[1.05,1,.8]});
 if(g1||g3)ek({ad:'agacegr',uret:Y.agacegr,n:3,d:[16,60],uzak:1,uzakD:300,kabuk:'palm_bark',hucre:8,sik:3,carp:.22,kur:kur*.6,yogun:(A,x,z)=>dis(x,z)||!kuruY(A,x,z,.3)||egim(A,x,z)>.6?0:ss(.42,.8,A.w(11,x,z))*(.25+A.w(12,x,z)*.5)*(kume(x,z,.05,5)>.42?1:.12)*nemli});
 ek({ad:'sikas',tonK:'#7d6650',uret:Y.sikas,n:3,d:[13,58],kabuk:'palm_bark',hucre:8,sik:3,carp:.2,olcek:[.7,1.35],kur,yogun:ot(q=>(q.E*.22+q.O*.10+q.K*.07+q.T*.10)*(kume(q.x,q.z,.06,1)>.5?1:.25)*(g4?.5:1)),ton:[.9,.97,.95]});
 if(g1)ek({ad:'dicroid',uret:Y.dicroid,n:3,d:[16,60],uzak:1,uzakD:260,kabuk:'knotted_pine_bark',hucre:9,sik:3,carp:.1,yogun:(A,x,z)=>dis(x,z)||!kuruY(A,x,z,.3)||egim(A,x,z)>.6?0:(A.w(13,x,z)*.30+A.w(12,x,z)*.14)*kume(x,z,.045,2)*(1-A.w(14,x,z))});
 ek({ad:'fide',uret:Y.fide,n:2,d:[13,52],kabuk:'japanese_cedar_bark',hucre:9,sik:3,olcek:[.5,1.2],kur:kur*1.2,yogun:ot(q=>(q.O*.30+q.E*.10)*(olu?.35:1))});
 ek({ad:'egrelti',uret:Y.egrelti,n:4,d:[9,g4?40:56],hucre:5,sik:g1?34:g3?26:22,olcek:[.45,1.15],egik:.7,golge:1,kur:kur*.9,cok0:420,cok1:2600,yogun:ot(q=>kis((q.E*1.0+q.O*.62+q.T*.35*q.N)*ss(.10,.55,q.N*.7+kume(q.x,q.z,.085,1)*.5)*(kume(q.x,q.z,.31,4)*.7+.45)*(1-q.cat)*(1-q.kum)*(g4?.55:1)-.06))});
 ek({ad:'kucuk',uret:Y.egrelti,n:2,d:[5,24],hucre:4,sik:g1?84:60,olcek:[.14,.50],egik:1,golge:0,kur:kur*.8,cok0:420,cok1:2400,ton:[1.05,1.08,.8],yogun:ot(q=>kis((q.E*.8+q.O*.8+q.T*.5)*ss(.2,.7,q.N*.7+kume(q.x,q.z,.21,7)*.5)*(1-q.cat)*(1-q.kum)*(g4?.35:1)))});
 ek({ad:'yamac',uret:Y.egrelti,n:2,d:[9,44],hucre:6,sik:12,olcek:[.28,.75],egik:.9,kur:.25+kur*.6,cok0:420,cok1:2400,ton:[1.06,1,.74],yogun:ot(q=>q.K*.55*ss(.48,.72,kume(q.x,q.z,.15,3))*(1-ss(.35,.7,q.e))*(olu?.3:1))});
 ek({ad:'fern02',model:[['fern_02']],yapraklik:1,d:[7,34],hucre:5,sik:g1?9:5,olcek:[.7,1.5],egik:.8,kur,ton:[.9,.95,.8],yogun:ot(q=>(q.O*.6+q.E*.3)*ss(.3,.7,q.N)*kume(q.x,q.z,.19,2)*(g4?.3:1))});
 ek({ad:'clath',uret:Y.clath,n:3,d:[9,44],hucre:5,sik:g2||g1?10:7,olcek:[.6,1.3],egik:.6,kur,yogun:ot(q=>ss(.35,.8,q.N)*(q.O*.5+q.E*.4)*(kume(q.x,q.z,.13,6)>.55?.9:.06)*(olu?.25:1))});
 ek({ad:'atkuyrugu',uret:Y.atkuyrugu,n:3,d:[9,50],hucre:5,sik:22,olcek:[.7,1.3],kur,cok0:260,cok1:1500,yogun:(A,x,z)=>{const q=kiyi(-.55,.28)(A,x,z);return q*(kume(x,z,.09,3)>.38?.95:.10)*(olu?.45:1)}});
 if(!olu||1)ek({ad:'neo',uret:Y.atkuyrugu,n:3,p:{buyuk:1},d:[14,62],hucre:7,sik:10,olcek:[.7,1.2],kur:kur*1.1,kabuk:0,yogun:(A,x,z)=>kiyi(-.7,.35)(A,x,z)*(kume(x,z,.045,1.5)>.52?.9:.02)*(olu?.35:1)});
 ek({ad:'dokuntu',uret:Y.dokuntu,n:3,d:[6,26],hucre:4,sik:24,olcek:[.6,1.5],egik:1,golge:0,gom:0,cok0:900,yogun:ot(q=>q.O*.85+q.T*.30+q.E*.26)});
 ek({ad:'dal',model:DAL,d:[8,40],hucre:6,sik:9,olcek:[.5,1.6],egik:1,gom:.02,yogun:ot(q=>q.O*.5+q.T*.22+q.E*.16+q.kum*.10)});
 ek({ad:'kutuk',uret:Y.kutuk,n:3,d:[22,90],kabuk:g1?'bark_brown_02':'pine_bark',yosun:yos*1.2,yanik:olu*.7,hucre:22,sik:2,egik:1,gom:.06,carp:.5,olcek:[.6,1.25],yogun:ot(q=>q.O*.30+q.T*.22+q.kum*.5)});
 ek({ad:'devrik',model:[['dead_tree_trunk_02']],d:[18,80],hucre:26,sik:2,egik:1,gom:.05,carp:.6,yosun:yos*.6,yogun:ot(q=>q.O*.3+q.T*.2+q.kum*.5)});
 ek({ad:'kaya',model:g1?YOSK:KAYA,d:[24,130],hucre:17,sik:3,egik:.5,gom:.22,carp:.9,olcek:[.35,1.25],yosun:g1?.34:0,tonK:g1?'#a8a294':g4?'#8c8580':g2?'#d8b8a2':'#c69c8c',yogun:ot(q=>q.K*.30+q.V*.75+q.tas*.5+q.O*.06+q.cak*.3+q.e*.10)});
 ek({ad:'ufak',model:UFAK,d:[9,46],hucre:5,sik:12,egik:.8,gom:.035,olcek:[.35,1.5],golge:1,tonK:g1?'#b0a898':g4?'#827c78':g2?'#dcbba6':'#bf9484',yogun:ot(q=>q.K*.45+q.cak*.9+q.V*.5+q.T*.05+q.tas*.5)});
 return T}
