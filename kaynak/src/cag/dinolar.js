import{JURA,GRUP2}from'./dinolar2.js';
// AZAT'ın Geç Triyas listesi: 48 dinozor. Her kayıtta fosil kanıtı ile tasarım yorumu ayrı
// bes: et | ot | hep (karışık); iki: iki ayaklı; guven: 3 iyi iskelet, 2 kısmi, 1 birkaç kemik
const D=(ad,grup,L,kg,bes,iki,guven,yer,zaman,kanit,yorum,o={})=>({ad,grup,L,kg,bes,iki,guven,yer,zaman,kanit,yorum,...o});
export const GRUP={erken:'Erken etçiller',ter:'Theropodlar',kucuk:'İlk sauropodomorflar',iri:'İri otçullar',tar:'Tartışmalı'};
const A='Arjantin',R='Brezilya',Y_='Renk, desen ve ses yorumdur.';
export const DINO={
 herrerasaurus:D('Herrerasaurus','erken',4.5,240,'et',1,3,'Ischigualasto, '+A,'~231 myö','Birçok iskelet ve tam kafatası. Uzun, alçak ve köşeli kafatası; üç uzun kavrayan parmak, iki körelmiş parmak. Boy tahminleri 3-6 metre.','Dudakların dişleri örtmesi, çizgili desen, pusu davranışı.'),
 staurikosaurus:D('Staurikosaurus','erken',2.25,20,'et',1,2,'Santa Maria, '+R,'~233 myö','Omurga, kalça, bacak ve alt çene. İnce bacaklar hızlı koşuya uygun.','Kafatasının üstü ve eller Herrerasaurus\'tan uyarlandı. '+Y_),
 sanjuansaurus:D('Sanjuansaurus','erken',3.1,75,'et',1,2,'Ischigualasto, '+A,'~231 myö','Kısmi iskelet: çene parçası, omurganın çoğu, kürek kemikleri, bacaklar. Uyluk kemiği 39,5 cm; orta boy bir Herrerasaurus kadar.','Kafa ve eller yakın akrabadan. '+Y_),
 gnathovorax:D('Gnathovorax','erken',3.2,95,'et',1,3,'Santa Maria, '+R,'~233 myö','Neredeyse tam iskelet. İnce, kıvrık, tırtıklı dişler; kısa boyun, uzun el. Yüzünde dövüş izi olabilecek yaralar var.','Yara izi modele eklenmedi. '+Y_),
 eodromaeus:D('Eodromaeus','erken',1.2,5,'et',1,3,'Ischigualasto, '+A,'~231 myö','Birkaç bireyden neredeyse tam iskelet. Küçük, ince bacaklı, hızlı bir etçil.',Y_),
 chindesaurus:D('Chindesaurus','erken',2.2,22,'et',1,2,'Chinle, ABD','~213-210 myö','Kalça, omur ve bacak kemikleri; bacakları ince ve uzun.','Kafa, boyun ve kollar bilinmiyor, akrabalarından uyarlandı. '+Y_),
 daemonosaurus:D('Daemonosaurus','erken',1.9,18,'et',1,2,'Ghost Ranch, New Mexico','~205 myö','Kafatası, alt çene ve ilk boyun omurları. Kısa ve derin kafa, iri göz, öne uzanan büyük ön dişler.','Boynun gerisinde hiç kemik yok: bütün beden yorumdur. '+Y_),
 tawa:D('Tawa','erken',2.4,16,'et',1,3,'Ghost Ranch, New Mexico','~213 myö','Birkaç iyi iskelet. Uzun boyun, ince gövde, burunda çene çentiği.',Y_),
 coelophysis:D('Coelophysis','ter',3,22,'et',1,3,'Chinle, New Mexico','~208 myö','Yüzlerce birey. İçi boş hafif kemikler, uzun boyun, dar kafa, küçük keskin dişler.','Sürü hâlinde gezmesi kesin değil. '+Y_),
 camposaurus:D('Camposaurus','ter',2.7,16,'et',1,1,'Placerias Quarry, Arizona','~220 myö','Yalnız bacak ve ayak bileği kemikleri.','Bedenin geri kalanı Coelophysis\'ten uyarlandı. '+Y_),
 procompsognathus:D('Procompsognathus','ter',1.1,1,'et',1,1,'Löwenstein, Almanya','~210 myö','Ezilmiş tek iskelet; uzun bacaklı, küçük bir teropod.','Bulunan kafatasının ona ait olup olmadığı tartışmalı; kafa akrabalarından. '+Y_),
 liliensternus:D('Liliensternus','ter',5.2,130,'et',1,2,'Trossingen birimi, Almanya','~210 myö','İki eksik iskelet. Döneminin en iri teropodlarından.','Kafanın çoğu ve burundaki alçak sırt yorumdur. '+Y_),
 lophostropheus:D('Lophostropheus','ter',4.2,110,'et',1,1,'Airel, Normandiya','~201 myö','Bir diş, boyun, sırt ve kuyruk omurları, kalça parçaları. Boyun omurlarında belirgin sırtlar. Boy tahminleri 3-5,2 metre.','Kafa ve bacaklar yorumdur. '+Y_),
 zupaysaurus:D('Zupaysaurus','ter',4.2,110,'et',1,2,'Los Colorados, '+A,'~220-213 myö','Neredeyse tam kafatası (yaklaşık 45 cm), omuz, alt bacak, 12 omur. Burunda alçak sırtlar; eskiden sanılan ibikler yer değiştirmiş kemik çıktı.','Kalça ve kuyruk akrabalarından. '+Y_),
 lepidus:D('Lepidus','ter',2.1,9,'et',1,1,'Dockum, Teksas','~223 myö','Ayak bileği, alt bacak ve uyluk parçaları; kemikte kas izleri.','Bedenin neredeyse tamamı yorumdur. '+Y_),
 powellvenator:D('Powellvenator','ter',1.8,6,'et',1,1,'Los Colorados, '+A,'~213 myö','Kısmi arka bacaklar.','Bacak dışındaki her yer yorumdur. '+Y_),
 gojirasaurus:D('Gojirasaurus','ter',5.6,170,'et',1,1,'Bull Canyon, New Mexico','~212 myö','Kürek, kalça, baldır kemiği, omurlar ve bir diş.','Geçerliliği şüpheli: bazı kemikler dinozor olmayan Shuvosaurus\'tan ayırt edilemiyor. Model, iri bir coelophysoid varsayımıdır.'),
 eoraptor:D('Eoraptor','kucuk',1.3,8,'hep',1,3,'Ischigualasto, '+A,'~231 myö','Neredeyse tam iskelet. Hem ete hem bitkiye uygun karışık dişler.',Y_),
 buriolestes:D('Buriolestes','kucuk',1.5,7,'et',1,3,'Santa Maria, '+R,'~233 myö','Tam kafatası ve iskelet. Sauropodların soyunun başında olduğu hâlde dişleri tam bir etçil dişi.',Y_),
 panphagia:D('Panphagia','kucuk',1.3,5,'hep',1,2,'Ischigualasto, '+A,'~231 myö','Kısmi iskelet; arka dişler yaprak biçimli, öndekiler daha sivri.','Kafanın bir bölümü akrabalarından. '+Y_),
 saturnalia:D('Saturnalia','kucuk',1.7,10,'hep',1,3,'Santa Maria, '+R,'~233 myö','Üç kısmi iskelet. Çok küçük kafa, hızlı hareketleri izleyebilen beyin bölgesi.',Y_),
 chromogisaurus:D('Chromogisaurus','kucuk',1.9,12,'hep',1,1,'Ischigualasto, '+A,'~231 myö','Kol, kalça, bacak ve kuyruktan parçalar.','Kafa ve boyun Saturnalia\'dan uyarlandı. '+Y_),
 pampadromaeus:D('Pampadromaeus','kucuk',1.5,7,'hep',1,2,'Santa Maria, '+R,'~233 myö','Kafatasının çoğu, omurlar ve uzuvlar; uzun alt bacaklar.',Y_),
 bagualosaurus:D('Bagualosaurus','kucuk',2.5,35,'ot',1,2,'Santa Maria, '+R,'~230 myö','Kafatasının alt bölümü, omurlar, kalça ve güçlü arka bacaklar. Dişler büyük ölçüde otçul; çağdaşlarından belirgin biçimde iri.','Boyun ve kollar yorumdur. '+Y_),
 nhandumirim:D('Nhandumirim','kucuk',1.4,5,'hep',1,1,'Santa Maria, '+R,'~233 myö','Genç bir birey: omurlar, kalça ve sağ arka bacak. Akrabalarına göre ince ve uzun bacaklı.','Kafa, boyun ve kollar yorumdur. '+Y_),
 mbiresaurus:D('Mbiresaurus','kucuk',1.8,20,'hep',1,3,'Pebbly Arkose, Zimbabve','~230 myö','Büyük bölümü korunmuş iskelet; Afrika\'nın bilinen en eski dinozorlarından.',Y_),
 guaibasaurus:D('Guaibasaurus','kucuk',2.6,35,'hep',1,2,'Caturrita, '+R,'~225 myö','Birkaç kısmi iskelet; biri bacaklarını altına toplayıp dinlenir hâlde gömülmüş.','Kafası bilinmiyor. '+Y_),
 thecodontosaurus:D('Thecodontosaurus','kucuk',2,15,'ot',1,2,'Bristol, İngiltere','~205 myö','Mağara dolgularında çok sayıda dağınık kemik; yaprak biçimli dişler.','Kafanın bir bölümü akrabalarından. '+Y_),
 pantydraco:D('Pantydraco','kucuk',1.5,6,'hep',1,2,'Galler','~205 myö','Genç bireylere ait kafatası ve ön gövde.','Yetişkin hâli bilinmiyor; model gençtir. '+Y_),
 asylosaurus:D('Asylosaurus','kucuk',2.1,20,'ot',1,1,'Bristol, İngiltere','~205 myö','Omuz, kol, el ve sırt omurları; güçlü kol kemiği.','Kafa, kalça ve arka bacaklar yorumdur. '+Y_),
 plateosaurus:D('Plateosaurus','iri',6.5,1050,'ot',1,3,'Trossingen, Almanya','~211-206 myö','Yüzden fazla birey. El yapısı iki ayak üstünde yürüdüğünü gösterir; iri başparmak tırnağı. Yetişkinler 5-10 metre.','Sürü hâlinde gezmesi kesin değil. '+Y_),
 plateosauravus:D('Plateosauravus','iri',8,2200,'ot',1,1,'Alt Elliot, Güney Afrika','~215 myö','Birkaç bireyden omur ve uzuv kemikleri.','Kafa Plateosaurus\'tan uyarlandı. '+Y_),
 efraasia:D('Efraasia','iri',5.5,600,'ot',1,2,'Löwenstein, Almanya','~213 myö','Çoğu genç birkaç iskelet; kavrayabilen eller.','Yetişkin oranları hesaplandı. '+Y_),
 ruehleia:D('Ruehleia','iri',7.6,1900,'ot',1,2,'Trossingen birimi, Almanya','~210 myö','Kafatası dışında neredeyse tam iskelet.','Kafa Plateosaurus\'tan. '+Y_),
 unaysaurus:D('Unaysaurus','iri',2.5,48,'ot',1,2,'Caturrita, '+R,'~225 myö','Kafatasının çoğu ve kısmi iskelet.',Y_),
 macrocollum:D('Macrocollum','iri',3.5,100,'ot',1,3,'Candelária, '+R,'~225 myö','Birlikte bulunan üç iskelet. Bilinen en eski uzun boyunlu dinozor.','Üçünün birlikte yaşadığı olası ama kesin değil. '+Y_),
 jaklapallisaurus:D('Jaklapallisaurus','iri',5,500,'ot',1,1,'Üst Maleri, Hindistan','~210 myö','Omur, kalça ve bacak parçaları.','Kafa ve boyun yorumdur. '+Y_),
 nambalia:D('Nambalia','iri',4,250,'ot',1,1,'Üst Maleri, Hindistan','~210 myö','Birkaç bireyden dağınık kemikler.','Kafa ve boyun yorumdur. '+Y_),
 coloradisaurus:D('Coloradisaurus','iri',4,250,'ot',1,2,'Los Colorados, '+A,'~213 myö','İyi korunmuş kısa ve yüksek kafatası, kısmi iskelet.',Y_),
 riojasaurus:D('Riojasaurus','iri',7,1200,'ot',0,3,'Los Colorados, '+A,'~215 myö','En az 20 örnek; ağır gövde, kalın bacaklar, ön ve arka bacak boyları yakın.','Dört ayak üstünde yürüdüğü tartışmalı; öyle gösterildi. '+Y_),
 mussaurus:D('Mussaurus','iri',6.5,1300,'ot',1,3,'Laguna Colorada, '+A,'~215-193 myö','Yumurta, yavru ve yetişkin bir arada. Yavru dört, yetişkin iki ayak üstünde yürürdü.','Yeni yaş ölçümleri onu Erken Jura\'ya koyuyor; listede olduğu için yapıldı. '+Y_),
 eucnemesaurus:D('Eucnemesaurus','iri',6,1000,'ot',1,1,'Alt Elliot, Güney Afrika','~215 myö','Güçlü uyluk kemiği, omurlar ve kalça parçaları.','Kafa ve kollar yorumdur. '+Y_),
 melanorosaurus:D('Melanorosaurus','iri',8,1500,'ot',0,2,'Alt Elliot, Güney Afrika','~215 myö','Sütun gibi dik bacaklar; ön kol yapısı dört ayak üstünde yürümeye uygun.',Y_),
 lessemsaurus:D('Lessemsaurus','iri',10,7000,'ot',0,2,'Los Colorados, '+A,'~213 myö','Uzun sırt omuru çıkıntıları. 7 tonu aşan, zamanının en iri kara hayvanlarından.','Sırttaki yüksek kabartı ve kafa yorumdur. '+Y_),
 ingentia:D('Ingentia','iri',9,6000,'ot',0,1,'Quebrada del Barro, '+A,'~210-205 myö','Boyun omurları, omuz, ön bacak, kuyruk ve ayak. Kısa ve kalın boyun omurları, hafif bükük ön bacaklar.','Kafa bilinmiyor. '+Y_),
 blikanasaurus:D('Blikanasaurus','iri',4.5,500,'ot',0,1,'Alt Elliot, Lesotho ve Güney Afrika','~215 myö','Çok kalın bir alt bacak ve ayak.','Bacak dışındaki her yer yorumdur. '+Y_),
 camelotia:D('Camelotia','iri',9.5,2500,'ot',0,1,'Westbury, İngiltere','~205 myö','Omurlar, kalça ve uyluk kemiği.','Kafa, boyun ve ön bacaklar yorumdur. '+Y_),
 pisanosaurus:D('Pisanosaurus','tar',1.2,2,'ot',1,1,'Ischigualasto, '+A,'~229 myö','Çene parçaları, eksik bacak ve omurlar.','2017\'ye kadar en eski kuş kalçalı dinozor sayılıyordu; bazı çalışmalar onu dinozor olmayan silesaurid yapıyor. Uzlaşma yok. Gaga ve duruş yorumdur.')};
Object.assign(DINO,JURA);Object.assign(GRUP,GRUP2);
// hız ve ses gövdeden hesaplanır; oyunda kullanılan tür kaydı
const H_=d=>d.iki?d.L/(d.bes==='ot'&&d.L>2.4?4.2:4.35):d.L/4.35;
export const dinoTur=(k,o={})=>{const d=DINO[k],H=H_(d),et=d.bes==='et',ge=Math.max(.15,Math.min(2.6,Math.pow(d.kg,.28)*.32)),f=Math.max(38,900/Math.pow(d.kg+1,.36));const ses=d.kg<30?{tur:'cik',f:f*1.5,s:.18+.02*ge,form:2.2,nefes:.25,tekrar:2+(d.L*7|0)%2,egri:[1,1.35,1],g:.35}:{tur:'gur',f:Math.max(40,f),s:.8+ge*.7,egri:et?[.8,1.25,.7]:[1,1.15,.8],g:.8+.1*ge,form:et?undefined:5,...(et?{tit:28,titd:.1}:{})};
 return{kalip:k,dino:1,alcak:k==='gargoyleosaurus'?.84:0,katla:k==='archaeopteryx'?.22:k==='yi'?.5:1,ceneA:et?.55:.38,koyu:d.cag===2?.75:.82,kapa:.045,olcek:1,iki:d.iki,dort:d.iki?0:1,onF:.22,bes:d.bes,her:d.grup==='erken'?1:0,el:1,yur:+Math.sqrt(1.15*H).toFixed(2),kos:+Math.sqrt((et?46:d.iki?(d.L<3?36:13):6.5)*H).toFixed(2),kg:d.kg,tip:et&&d.kg>12?'avci':et?'kucuk':d.kg<25?'kucuk':'otcul',iri:d.kg>500?1:0,yaprak:!et&&d.L>2.4?1:0,gor:et?24+H*9:undefined,guc:et?9:7,boyE:d.iki?(d.L>2.4&&!et?1.15:.95):1.55,ses,...o}};
export const DURUM=['ischigualasto','santa maria'];
