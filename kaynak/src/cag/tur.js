// Canlı türleri: gövde, hız, davranış. Her durakta yalnız orada ve o zamanda yaşayanlar çıkar
import{DINO,dinoTur}from'./dinolar.js';
const t=(k,o)=>({kalip:k,olcek:1,...o});
const S={gur:(f,s,o)=>({tur:'gur',f,s,...o}),tis:(f,s,o)=>({tur:'tis',f,s,...o}),cik:(f,s,o)=>({tur:'cik',f,s,form:2.2,nefes:.2,...o})};
export const TUR={
 saurosuchus:t('saurosuchus',{dort:1,yur:1.15,kos:6.0,kg:950,tip:'avci',gor:38,guc:7,onF:.22,ses:S.gur(48,2.2,{egri:[.9,1.15,.7],tit:22,titd:.12,g:1.2,form:4})}),
 hyperodapedon:t('hyperodapedon',{yayik:1,yur:.45,kos:2.6,kg:55,tip:'otcul',onF:.25,ses:S.gur(190,.5,{egri:[1,.9,.7],tekrar:2,g:.45})}),
 ischigualastia:t('ischigualastia',{dort:1,yur:.8,kos:3.4,kg:1100,tip:'otcul',onF:.22,iri:1,ses:S.gur(62,1.8,{egri:[1,1.1,.8],g:1,form:5})}),
 exaeretodon:t('exaeretodon',{dort:1,yur:.8,kos:4.2,kg:70,tip:'otcul',onF:.24,ses:S.gur(230,.35,{tekrar:3,egri:[1,1.1,.8],g:.4})}),
 devamfibi:t('metoposaurus',{olcek:.9,yayik:1,su:1,yur:.3,kos:1.6,kg:120,tip:'pusu',gor:5,yuzD:.72,ton:'#e0d0b0',ses:S.gur(70,.9,{tekrar:2,g:.6})}),
 postosuchus:t('postosuchus',{iki:1,yur:1.2,kos:6.6,kg:280,tip:'avci',gor:36,guc:8,durus:0,ses:S.gur(70,1.7,{egri:[.8,1.2,.7],tit:27,titd:.12,g:1.1})}),
 fitozor:t('fitozor',{yayik:1,su:1,yur:.7,kos:3.6,kg:800,tip:'pusu',gor:13,guc:3,yuzD:.60,ses:S.gur(42,2.4,{egri:[1,.9,.8],tit:18,titd:.2,g:1.1})}),
 aetozor:t('aetozor',{dort:1,yur:.65,kos:2.8,kg:300,tip:'otcul',onF:.24,iri:1,ses:S.gur(110,.8,{tekrar:2,g:.5})}),
 placerias:t('placerias',{dort:1,yur:.8,kos:3.4,kg:900,tip:'otcul',onF:.22,iri:1,ses:S.gur(66,1.6,{egri:[1,1.15,.8],g:1,form:5})}),
 metoposaurus:t('metoposaurus',{yayik:1,su:1,yur:.3,kos:1.6,kg:180,tip:'pusu',gor:5,yuzD:.72,ses:S.gur(64,1,{tekrar:2,g:.6})}),
 hesperosuchus:t('hesperosuchus',{dort:1,yur:.9,kos:5.4,kg:12,tip:'otcul',urkek:1,onF:.24,ses:S.cik(380,.2,{g:.3})}),
 proganochelys:t('proganochelys',{yayik:1,yur:.12,kos:.22,kg:40,tip:'otcul',sakin:1,onF:.25,ses:S.tis(1600,.9,{g:.25})}),
 eudimorphodon:t('eudimorphodon',{uc:1,yur:6,kos:8,kg:.5,tip:'ucan',ses:S.cik(1500,.25,{tekrar:2,egri:[1,1.2,.9],g:.4})}),
 semionotus:t('semionotus',{balik:1,yur:.4,kos:1.5,kg:.5,tip:'balik'}),
 morganucodon:t('morganucodon',{dort:1,olcek:1.25,yur:.35,kos:1.9,kg:.05,tip:'av',urkek:1,onF:.24,ses:S.cik(3200,.07,{tekrar:2,g:.12})}),
 songec:t('fitozor',{olcek:.8,yayik:1,su:1,yur:.6,kos:3.2,kg:450,tip:'pusu',gor:12,guc:3,yuzD:.60,ton:'#9a9488',ses:S.gur(46,2.2,{tit:18,titd:.2,g:1})})};
for(const k in DINO)TUR[k]=dinoTur(k);TUR.grallator=dinoTur('coelophysis',{olcek:.55,kg:7,tip:'kucuk'});
// [tür, grup sayısı, gruptaki birey, bölgeler]
export const YERLESIM={
 g1:[['hyperodapedon',3,4,['egrelti','ova']],['ischigualastia',2,3,['egrelti','ova']],['exaeretodon',2,3,['egrelti','orman']],['herrerasaurus',2,1,['orman','egrelti']],['gnathovorax',1,1,['orman','kurak']],['staurikosaurus',1,2,['egrelti','ova']],['saurosuchus',1,1,['egrelti','kurak']],['buriolestes',1,2,['orman','egrelti']],['saturnalia',1,4,['egrelti','ova']],['eodromaeus',1,2,['ova','egrelti']],['pisanosaurus',1,2,['egrelti','orman']],['devamfibi',1,2,['gol']]],
 g2:[['placerias',2,4,['ova','egrelti']],['aetozor',2,2,['egrelti','ova']],['postosuchus',2,1,['orman','kurak','egrelti']],['coelophysis',1,4,['egrelti','ova']],['chindesaurus',1,1,['orman','kurak']],['lepidus',1,1,['kurak','ova']],['fitozor',2,2,['gol','nehir']],['metoposaurus',1,3,['gol']],['hesperosuchus',2,1,['orman','egrelti']],['semionotus',1,6,['gol']]],
 g3:[['plateosaurus',2,4,['ova','egrelti']],['liliensternus',2,1,['orman','egrelti']],['efraasia',1,2,['egrelti','ova']],['ruehleia',1,1,['ova','egrelti']],['proganochelys',2,2,['gol','ova']],['eudimorphodon',1,5,['gol']],['morganucodon',3,1,['orman','egrelti']]],
 g4:[['songec',1,2,['gol']],['grallator',1,3,['egrelti','ova']],['hesperosuchus',2,1,['orman','egrelti']],['morganucodon',2,1,['orman','egrelti']],['semionotus',2,7,['gol']]]};
