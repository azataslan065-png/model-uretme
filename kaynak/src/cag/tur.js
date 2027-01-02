// Canlı türleri: gövde, hız, davranış. Her durakta yalnız orada ve o zamanda yaşayanlar çıkar
import{DINO,dinoTur}from'./dinolar.js';
const t=(k,o)=>({kalip:k,olcek:1,...o});
const S={gur:(f,s,o)=>({tur:'gur',f,s,...o}),tis:(f,s,o)=>({tur:'tis',f,s,...o}),cik:(f,s,o)=>({tur:'cik',f,s,form:2.2,nefes:.2,...o})};
export const TUR={
 saurosuchus:t('saurosuchus',{dort:1,yur:1.15,kos:6.0,kg:950,tip:'avci',gor:38,guc:7,onF:.22,ses:S.gur(48,2.2,{egri:[.9,1.15,.7],tit:22,titd:.12,g:1.2,form:4})}),
 hyperodapedon:t('hyperodapedon',{yayik:1,yur:.45,kos:2.6,kg:55,tip:'otcul',onF:.25,ses:S.gur(190,.5,{egri:[1,.9,.7],tekrar:2,g:.45})}),
 ischigualastia:t('ischigualastia',{dort:1,yur:.8,kos:3.4,kg:1100,tip:'otcul',onF:.22,iri:1,ses:S.gur(62,1.8,{egri:[1,1.1,.8],g:1,form:5})}),
 exaeretodon:t('exaeretodon',{dort:1,yur:.8,kos:4.2,kg:70,tip:'otcul',onF:.24,ses:S.gur(230,.35,{tekrar:3,egri:[1,1.1,.8],g:.4})}),
 devamfibi:t('metoposaurus',{olcek:.9,yayik:1,su:1,yur:.3,kos:1.6,kg:120,tip:'pusu',gor:5,yuzD:.84,ton:'#e0d0b0',ses:S.gur(70,.9,{tekrar:2,g:.6})}),
 postosuchus:t('postosuchus',{iki:1,yur:1.2,kos:6.6,kg:280,tip:'avci',gor:36,guc:8,durus:0,ses:S.gur(70,1.7,{egri:[.8,1.2,.7],tit:27,titd:.12,g:1.1})}),
 fitozor:t('fitozor',{yayik:1,su:1,yur:.7,kos:3.6,kg:800,tip:'pusu',gor:13,guc:3,yuzD:.92,ses:S.gur(42,2.4,{egri:[1,.9,.8],tit:18,titd:.2,g:1.1})}),
 aetozor:t('aetozor',{dort:1,yur:.65,kos:2.8,kg:300,tip:'otcul',onF:.24,iri:1,ses:S.gur(110,.8,{tekrar:2,g:.5})}),
 placerias:t('placerias',{dort:1,yur:.8,kos:3.4,kg:900,tip:'otcul',onF:.22,iri:1,ses:S.gur(66,1.6,{egri:[1,1.15,.8],g:1,form:5})}),
 metoposaurus:t('metoposaurus',{yayik:1,su:1,yur:.3,kos:1.6,kg:180,tip:'pusu',gor:5,yuzD:.84,ses:S.gur(64,1,{tekrar:2,g:.6})}),
 hesperosuchus:t('hesperosuchus',{dort:1,yur:.9,kos:5.4,kg:12,tip:'kucuk',urkek:1,onF:.24,ses:S.cik(380,.2,{g:.3})}),
 proganochelys:t('proganochelys',{yayik:1,yur:.12,kos:.22,kg:40,tip:'otcul',sakin:1,onF:.25,ses:S.tis(1600,.9,{g:.25})}),
 eudimorphodon:t('eudimorphodon',{uc:1,yur:6,kos:8,kg:.5,tip:'ucan',ses:S.cik(1500,.25,{tekrar:2,egri:[1,1.2,.9],g:.4})}),
 semionotus:t('semionotus',{balik:1,yur:.4,kos:1.5,kg:.5,tip:'balik'}),
 morganucodon:t('morganucodon',{dort:1,olcek:1.25,yur:.35,kos:1.9,kg:.05,tip:'av',urkek:1,onF:.24,ses:S.cik(3200,.07,{tekrar:2,g:.12})}),
 songec:t('fitozor',{olcek:.8,yayik:1,su:1,yur:.6,kos:3.2,kg:450,tip:'pusu',gor:12,guc:3,yuzD:.92,ton:'#9a9488',ses:S.gur(46,2.2,{tit:18,titd:.2,g:1})})};
// ---- Jura: dinozor olmayanlar
Object.assign(TUR,{
 sarahsaurus:dinoTur('massospondylus',{olcek:.95,kg:220}),yangzig:dinoTur('yangchuanosaurus',{olcek:.80,kg:850}),
 kayentatherium:t('exaeretodon',{dort:1,olcek:.72,yur:.6,kos:3.2,kg:30,tip:'otcul',onF:.24,ses:S.gur(260,.3,{tekrar:3,g:.35})}),
 kayentachelys:t('proganochelys',{yayik:1,olcek:.62,yur:.10,kos:.2,kg:10,tip:'otcul',sakin:1,onF:.25,ses:S.tis(1900,.7,{g:.2})}),
 kayentasuchus:t('hesperosuchus',{dort:1,olcek:1.05,yur:.9,kos:5.2,kg:14,tip:'kucuk',urkek:1,onF:.24,ses:S.cik(360,.2,{g:.3})}),
 rhamphinion:t('ramforinkus',{uc:1,olcek:1.3,yur:6.5,kos:8.5,kg:.9,tip:'ucan',ses:S.cik(1250,.25,{tekrar:2,egri:[1,1.25,.9],g:.4})}),
 dinnetherium:t('morganucodon',{dort:1,yur:.35,kos:1.9,kg:.04,tip:'av',urkek:1,onF:.24,ses:S.cik(3400,.07,{tekrar:2,g:.12})}),
 angustina:t('ramforinkus',{uc:1,olcek:1.65,yur:7,kos:9,kg:2,tip:'ucan',ses:S.cik(980,.3,{tekrar:2,egri:[1,1.2,.85],g:.45})}),
 sunosuchus:t('timsah',{yayik:1,su:1,olcek:.62,yur:.55,kos:3.2,kg:150,tip:'pusu',gor:10,guc:3,yuzD:.95,ses:S.gur(58,1.8,{egri:[1,.9,.8],tit:20,titd:.2,g:.9})}),
 sinobrachyops:t('metoposaurus',{yayik:1,su:1,olcek:.70,yur:.3,kos:1.5,kg:70,tip:'pusu',gor:4,yuzD:.84,ton:'#d8d0b4',ses:S.gur(84,.9,{tekrar:2,g:.5})}),
 bienotheroides:t('exaeretodon',{dort:1,olcek:.45,yur:.5,kos:2.8,kg:7,tip:'otcul',onF:.24,ses:S.gur(330,.25,{tekrar:3,g:.3})}),
 lepidotes:t('semionotus',{balik:1,olcek:1.9,yur:.4,kos:1.6,kg:3,tip:'balik'}),
 rhamphorhynchus:t('ramforinkus',{uc:1,olcek:1.25,yur:7,kos:9,kg:1,tip:'ucan',ses:S.cik(1150,.28,{tekrar:2,egri:[1,1.25,.9],g:.45})}),
 pterodactylus:t('pterodaktil',{uc:1,olcek:1.0,yur:6.5,kos:8.5,kg:.7,tip:'ucan',ses:S.cik(1500,.2,{tekrar:3,egri:[1,1.15,.95],g:.35})}),
 ihtiyozor:t('ihtiyozor',{balik:1,olcek:1,yur:1.5,kos:4.5,kg:90,tip:'balik',der:[1.7,6],gez:46,dal:.42,donus:1.1}),
 pleziyozor:t('pleziyozor',{balik:1,olcek:1.05,yur:.9,kos:2.6,kg:320,tip:'balik',der:[2.0,6],gez:60,dal:.60,donus:.55}),
 ammonit:t('ammonit',{balik:1,olcek:1.5,yur:.13,kos:.5,kg:1,tip:'balik',der:[1.1,5],gez:10,dal:.55,donus:.5}),
 timsahj:t('timsah',{yayik:1,su:1,olcek:.80,yur:.6,kos:3.4,kg:300,tip:'pusu',gor:12,guc:3,yuzD:.95,ses:S.gur(48,2.1,{egri:[1,.9,.8],tit:18,titd:.2,g:1})}),
 harpactognathus:t('ramforinkus',{uc:1,olcek:2.4,yur:8,kos:10,kg:3.5,tip:'ucan',ses:S.cik(820,.35,{tekrar:2,egri:[1,1.2,.85],g:.5})}),
 docodon:t('morganucodon',{dort:1,olcek:1.15,yur:.35,kos:1.9,kg:.05,tip:'av',urkek:1,onF:.24,ses:S.cik(3000,.07,{tekrar:2,g:.12})})});
for(const k in DINO)TUR[k]=dinoTur(k);TUR.grallator=dinoTur('coelophysis',{olcek:.55,kg:7,tip:'kucuk'});
// [tür, grup sayısı, gruptaki birey, bölgeler]
export const YERLESIM={
 g1:[['hyperodapedon',3,4,['egrelti','ova']],['ischigualastia',2,3,['egrelti','ova']],['exaeretodon',2,3,['egrelti','orman']],['herrerasaurus',2,1,['orman','egrelti']],['gnathovorax',1,1,['orman','kurak']],['staurikosaurus',1,2,['egrelti','ova']],['saurosuchus',1,1,['egrelti','kurak']],['buriolestes',1,2,['orman','egrelti']],['saturnalia',1,4,['egrelti','ova']],['eodromaeus',1,2,['ova','egrelti']],['pisanosaurus',1,2,['egrelti','orman']],['devamfibi',1,2,['gol']]],
 g2:[['placerias',2,4,['ova','egrelti']],['aetozor',2,2,['egrelti','ova']],['postosuchus',2,1,['orman','kurak','egrelti']],['coelophysis',1,4,['egrelti','ova']],['chindesaurus',1,1,['orman','kurak']],['lepidus',1,1,['kurak','ova']],['fitozor',2,2,['gol','nehir']],['metoposaurus',1,3,['gol']],['hesperosuchus',2,1,['orman','egrelti']],['semionotus',1,6,['gol']]],
 g3:[['plateosaurus',2,4,['ova','egrelti']],['liliensternus',2,1,['orman','egrelti']],['efraasia',1,2,['egrelti','ova']],['ruehleia',1,1,['ova','egrelti']],['proganochelys',2,2,['gol','ova']],['eudimorphodon',1,5,['gol']],['morganucodon',3,1,['orman','egrelti']]],
 g4:[['songec',1,2,['gol']],['grallator',1,3,['egrelti','ova']],['hesperosuchus',2,1,['orman','egrelti']],['morganucodon',2,1,['orman','egrelti']],['semionotus',2,7,['gol']]],
 // ---- JURA (beşinci alan: olu = ölü başlar, goc = göç eder)
 j1:[['dilophosaurus',2,1,['orman','egrelti','kurak']],['sarahsaurus',2,3,['egrelti','ova']],['scutellosaurus',2,3,['egrelti','ova']],['megapnosaurus',1,3,['egrelti','ova']],['kayentatherium',2,2,['egrelti','orman']],['kayentachelys',2,2,['gol','ova']],['kayentasuchus',1,2,['orman','egrelti']],['rhamphinion',1,4,['gol']],['dinnetherium',2,1,['orman','egrelti']],['semionotus',1,6,['gol']]],
 j2:[['shunosaurus',2,3,['egrelti','ova']],['huayangosaurus',2,2,['egrelti','orman']],['agilisaurus',2,3,['egrelti','ova']],['yangzig',2,1,['orman','egrelti']],['angustina',1,4,['gol']],['sunosuchus',1,2,['gol','nehir']],['sinobrachyops',1,2,['gol']],['bienotheroides',2,2,['orman','egrelti']],['lepidotes',2,6,['gol']]],
 j3:[['archaeopteryx',3,2,['kurak','ova','egrelti','orman']],['compsognathus',2,2,['kurak','ova','egrelti']],['pterodactylus',1,6,['gol']],['rhamphorhynchus',1,5,['gol']],['ihtiyozor',1,3,['gol']],['pleziyozor',1,1,['gol']],['ammonit',3,5,['gol']],['lepidotes',2,7,['gol']]],
 j4:[['camarasaurus',1,3,['ova','egrelti']],['diplodocus',1,2,['ova','egrelti']],['brontosaurus',1,1,['ova','egrelti']],['apatosaurus',1,1,['egrelti','ova']],['brachiosaurus',1,1,['orman','egrelti']],['stegosaurus',2,2,['egrelti','ova']],['allosaurus',2,1,['orman','egrelti','kurak']],['ceratosaurus',1,1,['orman','egrelti']],['camptosaurus',1,3,['egrelti','ova']],['dryosaurus',1,4,['egrelti','ova']],['ornitholestes',1,1,['orman','egrelti']],['gargoyleosaurus',1,1,['egrelti','ova']],['timsahj',1,2,['gol','nehir']],['harpactognathus',1,3,['gol']],['docodon',2,1,['orman','egrelti']]],
 j5:[['camarasaurus',1,4,['ova','egrelti'],{goc:1}],['diplodocus',1,2,['ova','egrelti'],{goc:1}],['camptosaurus',1,4,['ova','egrelti'],{goc:1}],['stegosaurus',1,2,['egrelti','ova']],['allosaurus',1,1,['orman','egrelti']],['torvosaurus',1,1,['kurak','egrelti']],['dryosaurus',1,3,['egrelti','ova']],['camptosaurus',2,1,['ova','egrelti'],{olu:1}],['timsahj',1,4,['gol']],['harpactognathus',1,2,['gol']]]};
