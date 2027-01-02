// Eylemler: yeme, içme, saldırma, savunma… Her biri zamana bağlı gövde katkısı verir; canli.js bunları yürüyüşün üstüne ekler
// pit gövde eğimi (+ öne) · cok çömelme · ilr ileri · boyn boyun (+ aşağı) · boyg boyun uzaması · by/bp/br baş · cene · kol (− öne) · kolF önkol · ky/kp kuyruk · yat devrilme · don gövde dönüşü · yere burnu hedef yüksekliğe indirir (0..1)
const{sin,cos,PI,min,max,abs,exp}=Math,S=(a,b,x)=>{x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)},T=(a,b,c,d,x)=>S(a,b,x)*(1-S(c,d,x));
export const EYLEM={
 // etçil: ısır, geri çekilip kopar, başını kaldırıp yut
 ye:{dongu:3.6,f(t,o){const p=t%3.6/3.6,tur=(t/3.6|0)&1?1:-1,cek=T(.20,.28,.50,.58,p),yut=T(.64,.72,.93,1,p);return{yere:1-.62*S(.60,.70,p)*(1-S(.94,1,p)),yereB:.95,cene:.75*T(.03,.09,.13,.17,p)+yut*.30*max(0,sin((p-.66)*PI*2*12)),bp:-cek*(.22+.16*sin(t*17))-yut*.75,by:cek*.34*sin(t*9)*tur,br:cek*.28*sin(t*9+1)*tur,ilr:-cek*.07+.02*T(.0,.1,.15,.2,p),pit:-cek*.05,kol:-.55*(1-yut),kolF:-.25,ky:cek*.16*sin(t*9+2)}}},
 // otçul: yerden koparır, birkaç dilimleyici ısırıkla yutar (çiğneme yok denecek kadar az)
 otla:{dongu:4.4,f(t){const p=t%4.4/4.4,n=sin(p*PI*2*6)*(p<.5),kop=max(0,-n),yu=T(.56,.66,.92,1,p);return{yere:1-.45*S(.52,.64,p)*(1-S(.92,1,p)),yereB:.85,cene:max(0,n)*.42+yu*.16*max(0,sin(t*13)),bp:-kop*.16-yu*.20,by:.16*sin(t*.8)+kop*.07,br:kop*.10}}},
 // yüksekten yaprak: iki ayaklı olan doğrulur, boynunu uzatır
 yaprak:{dongu:4,f(t,o){const p=t%4/4,n=sin(p*PI*2*4)*(p<.55);return{pit:o.iki?-.46:-.05,cok:o.iki?.03:0,boyn:-.32,boyg:.55,cene:max(0,n)*.45+T(.6,.7,.9,1,p)*.16*max(0,sin(t*13)),bp:.34+max(0,-n)*.22-T(.6,.7,.9,1,p)*.15,by:.20*sin(t*.7)+max(0,-n)*.12,kol:-.45,kp:-.10}}},
 // su içme: burnu suya, sonra başını kaldırıp suyu boğazına akıtır
 ic:{dongu:5.6,f(t){const p=t%5.6/5.6,ic=T(.16,.20,.44,.48,p),yu=T(.54,.66,.90,1,p);return{yere:1-S(.48,.62,p)*(1-S(.93,1,p)),yereB:.62,ic:1,cene:ic*(.10+.09*sin(t*12))+yu*.10*max(0,sin(t*11)),bp:-yu*.62,boyn:-yu*.30}}},
 // atılıp ısırma: boynu S çeker, öne atılır, çeneyi kapatır, sarsar
 saldir:{sur:1.55,f(t,o){const k=T(.0,.24,.28,.36,t),a=T(.27,.38,.62,1.1,t),s=T(.44,.50,.90,1.1,t);return{cok:k*.10+a*.03,ilr:-k*.07+a*.34,pit:-k*.10+a*.24,boyg:-k*.55+a*.75,boyn:a*.06,bp:k*.22-a*.10,cene:(.25*k+1.05*T(.20,.33,.40,.455,t)),by:s*.46*sin((t-.45)*23),br:s*.30*sin((t-.45)*23+.8),kol:-a*(o.her?1.15:.75)+k*.25,kolF:-a*.35,ky:s*.11*sin((t-.45)*23+2.5),kp:-a*.02}}},
 // gözdağı: başını alçaltıp ağzını açar, kuyruğunu savurur
 tehdit:{sur:2.8,f(t){const a=T(0,.35,2.2,2.8,t),b=T(.35,.6,1.9,2.3,t);return{pit:-a*.06,cok:a*.06,boyg:a*.15,boyn:a*.12,bp:-a*.14+b*.02*sin(t*40),cene:b*(.95+.05*sin(t*43)),by:b*.10*sin(t*5),kol:-a*.35,kolF:-a*.2,ky:a*.42*sin(t*4.6),kp:-a*.06}}},
 // kuyruk savurma: gövde döner, kuyruk gecikmeyle çarpar
 kuyruk:{sur:1.5,f(t){const k=T(0,.38,.42,.55,t),v=T(.42,.62,.80,1.45,t);return{don:-k*.30+v*.34,ky:k*.34-v*.52,kp:.04*v,cok:.05*(k+v),by:k*.5-v*.1,pit:.04*v,yat:k*.05-v*.07}}},
 // başparmak tırnağı: doğrulup kolunu indirir
 pence:{sur:1.3,f(t,o){const k=T(0,.30,.36,.46,t),v=T(.36,.48,.62,1.2,t);return{pit:o.iki?-.36*T(0,.3,.7,1.25,t):-.06*k,boyn:-.15*T(0,.3,.7,1.25,t),boyg:-.3*k,cene:.5*T(.1,.3,.7,1.,t),kol:-k*1.5-v*.55,kolF:-k*.5+v*.35,ilr:v*.10,by:.15*v}}},
 yara:{sur:.8,f(t){const a=exp(-t*5)*S(0,.05,t);return{pit:a*.14,yat:a*.16,by:a*.6*cos(t*14),bp:-a*.35,cene:a*.9,cok:a*.12,ky:-a*.5*cos(t*12)}}},
 ol:{kal:1,sur:9,f(t){/*sendeler, dizleri çözülür, yana yıkılır, boyun ve kuyruk gecikerek iner, birkaç son nefes*/const se=T(0,.25,.95,1.5,t),a=S(.45,1.65,t),u=min(1,max(0,(t-1.15)/1.45)),d=u*u*(2.2-1.2*u),y=S(2.35,3.7,t),z=max(0,t-2.6),n=t>3.4?exp(-(t-3.4)*.36)*sin((t-3.4)*2.9):0;return{ol:d,cok:a*.30*(1-.2*d)+se*.05*abs(sin(t*6)),yat:d*1.50+se*.11*sin(t*5.2)+.05*exp(-z*5)*sin(z*15)*(z>0),pit:a*.10*(1-d)+n*.05,don:se*.10*sin(t*3.4),boyn:se*.22*sin(t*4)*.5+a*.22-y*.12-n*.10,bp:a*.28-y*.17+se*.12*sin(t*5+1),by:se*.22*sin(t*4.4)+y*.18,cene:.45*T(0,.3,1.6,2.5,t)+y*.14+max(0,n)*.30,ky:se*.25*sin(t*4.2)+y*.16+n*.10,kp:-a*.05-.10*T(1.6,2.2,2.5,3.2,t)}}},
 // çömelip dinlenme
 din:{dongu:6,f(t,o){const n=sin(t*1.05);return{cok:(o.iki?.60:.50),boyn:.02+n*.01,boyg:-.35,bp:.05,ky:.07,pit:n*.006,kol:-.55,kolF:-.75}}}
};
// türün beslenmesine göre hareket adları
export const ayarla=(o)=>o.bes==='et'?{ye:'ye',vur:'saldir',sav:'tehdit'}:{ye:'otla',vur:o.iki?'pence':'kuyruk',sav:'kuyruk'};
