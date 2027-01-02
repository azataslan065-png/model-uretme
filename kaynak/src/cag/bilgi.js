import{DINO}from'./dinolar.js';
// Kanıt defteri: her kayıtta fosil kanıtı ile tasarım yorumu ayrı
export const KAYNAK=[
 ['Martínez ve ark. 2012, Journal of Vertebrate Paleontology','Ischigualasto omurgalı ardışıklığı; 848 örnek, 26 tür','https://doi.org/10.1080/02724634.2013.818546'],
 ['Desojo ve ark. 2020, Scientific Reports','Ischigualasto biriminin yaşı: 230,2-221,4 milyon yıl','https://www.nature.com/articles/s41598-020-67854-1'],
 ['Dal Corso ve ark. 2020, Science Advances','Karniyen Yağışlı Dönemi: 234-232 milyon yıl, dört yağış artışı','https://pmc.ncbi.nlm.nih.gov/articles/PMC7494334'],
 ['Bernardi ve ark. 2018, Nature Communications','Dinozor izleri tam bu yağışlı dönemde yaygınlaşır','https://www.nature.com/articles/s41467-018-03996-1'],
 ['Ash ve Creber 2000, Palaeontology','Araucarioxylon: düz tek gövde, dallar dipten tepeye düzensiz; bugünkü arokaryaya benzemez','https://palass.org/publications/palaeontology-journal/archive/43/1/article_pp15-28'],
 ['ABD Ulusal Park Servisi, Petrified Forest','Chinle bitki ve hayvan fosilleri listesi','https://www.nps.gov/pefo/learn/nature/plant-megafossils.htm'],
 ['Percival ve ark. 2017, PNAS','Yok oluş sırasında art arda gelen dev lav püskürmeleri','https://pmc.ncbi.nlm.nih.gov/articles/PMC5544315'],
 ['MIT News 2013','Yaklaşık 201,5 milyon yıl önce canlı türlerinin yaklaşık yüzde 76\'sı yok oldu','https://news.mit.edu/2013/volcanic-eruptions-triggered-end-triassic-extinction-0321'],
 ['Whiteside ve ark. 2010 (EurekAlert özeti)','Bitki türlerinin yarısı kayboldu; ilk lavlarla birlikte eğrelti sporları arttı','https://www.eurekalert.org/news-releases/723878'],
 ['Schoch ve Seegis 2016, Palaeobio Palaeoenv','Trossingen Plateosaurus yatağı: kırmızı taşkın ovası çamurtaşı','https://link.springer.com/article/10.1007/s12549-014-0166-8']];
const C=(ad,alt,yer,kanit,yorum)=>({ad,alt,yer,kanit,yorum});
export const CANLI={
 eoraptor:C('Eoraptor','Küçük erken dinozor','Ischigualasto, Arjantin · ~231 milyon yıl','Neredeyse tam iskelet. Boyu yaklaşık 1-1,3 metre, iki ayak üstünde yürür. Dişlerinin bir kısmı et, bir kısmı bitki yemeye uygun.','Çizgili desen, ses ve avlanma biçimi.'),
 herrerasaurus:C('Herrerasaurus','Erken etçil dinozor','Ischigualasto, Arjantin · ~231 milyon yıl','Çok sayıda iskelet; bu birimde en sık bulunan dinozor. Uzun alçak kafatası, kavrayan eller. Boyu 3-6 metre.','Renkler, pusu davranışı, dişleri kısmen açıkta gösteren dudak.'),
 saurosuchus:C('Saurosuchus','Dinozor değil, timsah soyundan dev avcı','Ischigualasto, Arjantin · ~231 milyon yıl','5-7 metre. Dik bacaklar, derin kafatası, sırtta çift sıra kemik plaka. Bulunduğu yerin en büyük etçili.','Renkler, yürüyüş temposu ve avını izleme biçimi.'),
 hyperodapedon:C('Hyperodapedon','Gagalı otçul sürüngen (rinkozor)','Ischigualasto ve Santa Maria · ~233-229 milyon yıl','Bu birimlerin en bol fosillerinden. Geniş kafa, öğüten diş sıraları, kazmaya uygun arka ayaklar.','Sırttaki dikenler, sürü hâlinde gezmesi, renk.'),
 ischigualastia:C('Ischigualastia','İri, gagalı otçul; memeli akrabası','Ischigualasto, Arjantin · ~231 milyon yıl','Dişsiz gagalı dikinodont. Uzun dişi yoktur, boyu 3 metreye yaklaşır.','Derinin kırışık dokusu ve renk.'),
 exaeretodon:C('Exaeretodon','Memelilere yakın otçul kinodont','Ischigualasto, Arjantin · ~230 milyon yıl','Çok bol fosil. Öğütücü yanak dişleri, güçlü çene; boyu yaklaşık 1,8 metre.','Kıl örtüsü kanıtlı değil, yakın akrabalara bakılarak eklendi.'),
 devamfibi:C('Dev amfibi','Yassı kafalı temnospondil','Ischigualasto · Promastodonsaurus','Bu birimde iri amfibi kafatası parçaları var.','Beden, daha iyi bilinen Metoposaurus akrabalarından uyarlandı.'),
 camposaurus:C('Camposaurus benzeri','Küçük erken teropod','Placerias Quarry, Arizona · ~220 milyon yıl','Yalnız bacak ve ayak bileği kemikleri bulundu.','Bedenin geri kalanı yakın akrabası Coelophysis\'ten uyarlandı.'),
 postosuchus:C('Postosuchus','Dinozor değil, iki ayaklı timsah akrabası','Chinle ve Dockum · ~225-210 milyon yıl','4-5 metre. Kısa ön ayaklar ve kalça oranları iki ayak üstünde yürüdüğünü destekler. Birimin en iri kara avcılarından.','Renk, iz sürme davranışı.'),
 fitozor:C('Smilosuchus','Timsaha benzeyen fitozor','Chinle, Arizona · ~222-217 milyon yıl','Burun delikleri burnun ucunda değil, gözlerin önünde ve yüksektedir. Dev kafatası, kemik plakalı sırt. 6 metreye ulaşır.','Suda pusu, renk.'),
 aetozor:C('Desmatosuchus','Zırhlı, dikenli otçul (aetozor)','Chinle, Arizona · ~225-219 milyon yıl','Sırtı kemik plakalarla kaplı, omuzda yaklaşık 45 santimlik geriye kıvrık diken, kepçe gibi kazan burun. 4,5 metre.','Renk, küçük gruplar hâlinde gezmesi.'),
 placerias:C('Placerias','İri dikinodont; memeli akrabası','Placerias Quarry, Arizona · ~220 milyon yıl','Tek yatakta en az kırk birey. Yaklaşık 2,7-3,5 metre, fil gibi kalın bacaklar, çeneden çıkan iki çıkıntı.','Sürü davranışı olası ama kesin değil; renk ve seyrek kıl yorumdur.'),
 metoposaurus:C('Anaschisma','Dev yassı amfibi (metoposaurid)','Chinle, Arizona · ~225-215 milyon yıl','3 metreye ulaşır. Yassı kafa, öne yakın ve yukarı bakan gözler, zayıf bacaklar.','Renk, dipte bekleyip ağzını aniden açması.'),
 hesperosuchus:C('Hesperosuchus','İnce bacaklı küçük timsah akrabası','Chinle, Arizona · ~220-215 milyon yıl','Yaklaşık 1,2-1,5 metre. Uzun ince bacaklar kara hayatına ve hızlı koşuya uygun.','Renk, kaçış davranışı.'),
 procompsognathus:C('Procompsognathus','Küçük teropod','Löwenstein birimi, Almanya · ~210 milyon yıl','Ezilmiş tek iskelet; boyu yaklaşık 1 metre.','Kafası tartışmalı olduğu için yakın akrabalardan uyarlandı; renk yorumdur.'),
 plateosaurus:C('Plateosaurus','İri otçul dinozor','Trossingen, Almanya · ~211-206 milyon yıl','Yüzden fazla birey. 5-10 metre; el yapısı iki ayak üstünde yürüdüğünü gösterir. Batağa saplanmış iskeletler var.','Sürü hâlinde gezmesi kesin değil; renk ve ses yorumdur.'),
 liliensternus:C('Liliensternus','Dönemin iri teropodu','Trossingen birimi, Almanya · ~210 milyon yıl','İki eksik iskelet; en az 5 metre.','Eksik kafa ve eller yakın akrabalardan; renk yorumdur.'),
 proganochelys:C('Proganochelys','İlk kaplumbağalardan','Trossingen, Almanya · ~210 milyon yıl','Tam kabuk, dikenli boyun ve kuyruk; kafasını kabuğuna çekemez. Dişsiz gaga, damakta dişçikler. Yaklaşık 1 metre.','Renk, yürüyüş temposu.'),
 eudimorphodon:C('Eudimorphodon','İlk pterozorlardan','Alpler, kuzey İtalya · ~215-205 milyon yıl','Yaklaşık 1 metre kanat açıklığı, çok uçlu dişler, uzun kuyruk. Midesinde balık pulları bulundu.','Bu göl üstünde görünmesi: fosilleri kıyı çökellerindendir. Renk ve kürk yorumdur.'),
 morganucodon:C('Morganucodon benzeri','Fare boyunda ilk memelimsi','Avrupa ve Kuzey Amerika · ~205-200 milyon yıl','Çok sayıda diş ve çene; gövde yaklaşık 10 santimetre.','Kürk, gece etkinliği ve renk yakın memelilere bakılarak eklendi.'),
 grallator:C('Grallator izini bırakan','Küçük teropod','Newark ve Hartford havzaları · ~201,5 milyon yıl','Bedeni bilinmiyor; bol üç parmaklı ayak izi var. İz boyu küçük bir teropodu gösterir.','Bedenin tamamı yakın akrabalardan uyarlandı.'),
 semionotus:C('Semionotus','Kalın pullu göl balığı','Newark havzası gölleri · ~205-200 milyon yıl','Göl tortullarında binlerce örnek.','Renk, sürü düzeni.'),
 songec:C('Son fitozorlar','Triyas sonuyla birlikte yok oldular','Newark havzası · ~202 milyon yıl','Doğu Kuzey Amerika\'dan diş ve kafatası parçaları var; Jura\'da izleri kesilir.','Beden, Smilosuchus\'tan uyarlandı.'),
 yusufcuk:C('Yusufçuk akrabası','Böcek','Birçok Triyas birimi','Kanat izleri, iri gözlü yırtıcı böceklerin yaygın olduğunu gösterir.','Renk ve uçuş biçimi.')};
export const BITKI=[
 C('Araucarioxylon','Dev kozalaklı','Chinle','Gövdeler 60 metreye yaklaşan boyu, tek düz gövdeyi ve düzensiz dalları gösterir.','Yaprakların biçimi: gövdeyle birlikte yaprak bulunmadı, aynı birimdeki pul yapraklı sürgünler kullanıldı.'),
 C('Dicroidium','Çatal yapraklı tohumlu bitki','Güney Pangea','Ischigualasto bölgesinin en yaygın yaprak fosillerinden; yaprağı ikiye çatallanır.','Çalı ve küçük ağaç boyu.'),
 C('Neocalamites ve Equisetites','Atkuyrukları','Bütün duraklar','Boğumlu gövdeler ve halka dizilişli yapraklar su kıyısı çökellerinde.','Kümelerin sıklığı.'),
 C('Cladophlebis, Clathropteris','Eğreltiler','Bütün duraklar','Bol yaprak fosili. Yok oluşta eğrelti sporları artar.','Yer örtüsünün sıklığı.'),
 C('Baiera','Ginkgo akrabası','Chinle ve Avrupa','Derin yarıklı yelpaze yapraklar.','Ağacın genel biçimi.'),
 C('Zamites, sikaslar','Bennettit ve sikaslar','Bütün duraklar','Sert tüysü yapraklar, kısa gövde parçaları.','Yaprakların gövdedeki düzeni.'),
 C('Çimen ve çiçek yok','','Bütün duraklar','Triyas kayalarında çimen ya da kesin çiçekli bitki fosili yok.','Zemindeki boşluklar bu yüzden eğrelti, yosun ve döküntüyle doldu.')];
export const YER={
 g1:C('Güneybatı Pangea','~233-231 milyon yıl','Santa Maria (Brezilya) ve Ischigualasto (Arjantin)','Kıvrımlı nehir, taşkın ovası ve kül katmanları kayalarda görülür. Yağışlı dönem 234-232 milyon yıl arasıdır.','Hayvanların çoğu yağışlı dönemin hemen sonrasındandır; giriş sahnesi ikisini bir araya getirir. Arazinin biçimi yorumdur.'),
 g2:C('Batı Pangea','~220 milyon yıl','Chinle birimi, Arizona','Ekvatora yakın, mevsimlik yağışlı nehir ovası; alacalı çamurtaşları ve taşlaşmış ağaçlar.','Kırgıbayırlar bugünkü aşınmadan esinlendi, o zaman daha alçak olabilirdi.'),
 g3:C('Orta Pangea','~210 milyon yıl','Trossingen ve Löwenstein birimleri, Almanya','Kırmızı çamur ovası, kireç yumruları, kuruyup çatlayan toprak.','Gölün yeri ve büyüklüğü.'),
 g4:C('Yarılan kıta','~201,5 milyon yıl','Newark ve Hartford havzaları, ABD','Üst üste bazalt akıntıları, göl tortulları, kömürleşmiş odun, eğrelti sporu artışı.','Lavın göle bu kadar yakın görünmesi ve külün yoğunluğu.')};

// ---- ÇAĞ PAKETİ 2: JURA
const ALM='Solnhofen, Almanya · ~150 milyon yıl',MOR='Morrison, Kuzey Amerika · ~155-148 milyon yıl',KAY='Kayenta, Arizona · ~184 milyon yıl',SHA='Aşağı Shaximiao, Çin · ~168-161 milyon yıl';
const JEK={
 sarahsaurus:C('Sarahsaurus','Uzun boyunlu otçul',KAY,'Birkaç kısmi iskelet; güçlü pençeli el.','Beden, yakın akrabası Massospondylus\'tan uyarlandı; renk yorumdur.'),
 kayentatherium:C('Kayentatherium','Memelilere çok yakın otçul',KAY,'İskeletler ve bir annenin yanında en az 38 yavru. Öğütücü yanak dişleri, kemirici gibi ön dişler.','Beden Exaeretodon modelinden uyarlandı; kıl ve renk yorumdur.'),
 kayentachelys:C('Kayentachelys','Erken kaplumbağa',KAY,'Bu birimde en bol bulunan omurgalılardan; çok sayıda kabuk ve kafatası.','Beden Proganochelys modelinden uyarlandı, gerçek kabuğu daha düzdür.'),
 kayentasuchus:C('Kayentasuchus','Karada koşan küçük timsah akrabası',KAY,'Kısmi iskelet; ince uzun bacaklar.','Beden Hesperosuchus modelinden uyarlandı; renk yorumdur.'),
 rhamphinion:C('Rhamphinion','Erken pterozor',KAY,'Yalnız kafatası parçaları.','Bedenin tamamı yakın akrabalardan uyarlandı.'),
 dinnetherium:C('Dinnetherium','Fare boyunda ilk memelilerden',KAY,'Çene ve dişler.','Beden yakın akrabası Morganucodon\'dan uyarlandı; gece gezmesi tahmindir.'),
 yangzig:C('Yangchuanosaurus zigongensis','Dönemin iri avcısı',SHA,'Dört kısmi iskelet. Yukarı katmandaki akrabasından daha küçüktür.','Beden iri akrabasından küçültüldü; renk yorumdur.'),
 angustina:C('Angustinaripterus','Uzun, yassı burunlu pterozor',SHA,'Kafatası; kanat açıklığı yaklaşık 1,6 metre tahmin edilir.','Gövde ve kanat Rhamphorhynchus\'tan uyarlandı.'),
 sunosuchus:C('Sunosuchus','Timsah akrabası',SHA,'Kafatası ve iskelet parçaları; yarı suda yaşayan avcı.','Renk, pusu davranışı.'),
 sinobrachyops:C('Sinobrachyops','Geç kalmış dev amfibi',SHA,'Tek kafatası. Grubunun son üyelerinden.','Beden Metoposaurus modelinden uyarlandı.'),
 bienotheroides:C('Bienotheroides','Memelilere çok yakın küçük otçul',SHA,'Kafatasları ve kısmi iskelet.','Beden Exaeretodon modelinden küçültüldü; kıl ve renk yorumdur.'),
 lepidotes:C('Lepidotes','Kalın pullu balık','Jura gölleri ve denizleri','Kalın, parlak pullar ve ezici dişler; 2 metreyi bulan türleri var.','Renk, sürü düzeni.'),
 rhamphorhynchus:C('Rhamphorhynchus','Uzun kuyruklu pterozor',ALM,'Yüzü aşkın fosil. Öne çıkan iğne dişler, kuyruk ucunda eşkenar dörtgen kanatçık; midesinde balık bulunan örnekler var.','Renk, uçuş sıklığı.'),
 pterodactylus:C('Pterodactylus','Kısa kuyruklu pterozor',ALM,'Adı konan ilk pterozor. Uzun boyun ve gaga, kısa kuyruk.','Renk ve sürü hâlinde uçması.'),
 ihtiyozor:C('Aegirosaurus','İhtiyozor; balık biçimli deniz sürüngeni',ALM,'Deri izleriyle birlikte iskelet: hilal kuyruk, yüzgeçler. Boyu 2 metreye yaklaşır.','Lagüne bu kadar yaklaşması; asıl yeri açık denizdi. Renk.'),
 pleziyozor:C('Pleziyozor','Uzun boyunlu deniz sürüngeni','Avrupa denizleri · Geç Jura','Kriptoklidid iskeletleri İngiltere\'de boldur: dört kürek, uzun boyun.','Bu adaların kıyısında gösterilmesi yorumdur. Renk.'),
 ammonit:C('Ammonit','Kabuklu, kollu yumuşakça',ALM,'Kabukları ve çene kapakları çok bol.','Yumuşak beden çok az bilinir; kol sayısı ve renk yorumdur.'),
 timsahj:C('Amphicotylus','Timsah akrabası (goniofolidid)',MOR,'Kafatasları ve iskeletler. Göl ve nehirlerde yaşardı.','Renk, pusu davranışı, kuraklıkta tek göle toplanması.'),
 harpactognathus:C('Harpactognathus','İri, ibikli pterozor',MOR,'Yalnız burun parçası; kanat açıklığı 2,5 metre tahmin edilir.','Bedenin tamamı akrabalardan uyarlandı, ibik eklenmedi.'),
 docodon:C('Docodon','Fare boyunda memeli akrabası',MOR,'Çeneler ve dişler; karmaşık öğütücü dişler.','Beden Morganucodon\'dan uyarlandı.')};
for(const k in JEK){JEK[k].cag=2;CANLI[k]=JEK[k]}
export const BITKI2=[
 C('Arokarya ve pul yapraklı kozalaklılar','Ana orman ağaçları','Bütün Jura durakları','Kozalak, sürgün ve taşlaşmış gövdeler; Morrison\'da iri gövdeler bulunur.','Ağaçların genel biçimi ve sıklığı.'),
 C('Ginkgo ve Baiera','Ginkgolar','Shaximiao, Morrison','Yelpaze ve yarık yapraklar boldur.','Ağacın boyu.'),
 C('Bennettitler ve sikaslar','Kısa gövdeli, tüysü yapraklı','Bütün Jura durakları','Cycadella gibi kısa fıçı gövdeler ve çok sayıda yaprak.','Yaprakların gövdedeki düzeni.'),
 C('Coniopteris, Cladophlebis, ağaç eğreltileri','Eğreltiler','Shaximiao, Kayenta, Morrison','Bol yaprak fosili; açık alanların yer örtüsü.','Örtünün sıklığı.'),
 C('Equisetum','Atkuyrukları','Nehir ve göl kıyıları','Boğumlu gövdeler.','Kümelerin yeri.'),
 C('Brachyphyllum çalıları','Kısa, kuraklığa dayanıklı kozalaklılar','Solnhofen','Adalardan gelen bitkilerin çoğu alçak, pul yapraklı çalılardır; iri ağaç izi yok denecek kadar az.','Çalıların dağılımı.'),
 C('Çimen ve çiçek yok','','Bütün Jura durakları','Jura kayalarında çimen yok; çiçekli bitki iddiaları tartışmalıdır.','Zemindeki boşluklar eğrelti, kum ve döküntüyle doldu.')];
export const YER2={
 j1:C('Kayenta nehirleri','~184 milyon yıl','Kayenta birimi, Arizona','Kırmızı silt ve kum taşıyan mevsimlik nehirler; yakında dev kumullar. Tortunun yaşı 183,7 ± 2,7 milyon yıl ölçüldü.','Tepelerin biçimi. Yok oluştan sonraki ilk 15 milyon yıl burada gösterilmez.'),
 j2:C('Shaximiao gölleri','~168-161 milyon yıl','Dashanpu, Zigong, Çin','Göl ve nehir tortulları, taşlaşmış odun; yüzlerce iskeletin sürüklendiği yataklar.','Yatağın yaşı tartışmalı: bazı ölçümler Geç Jura\'nın başını gösterir. Gölün biçimi yorumdur.'),
 j3:C('Solnhofen adaları','~150 milyon yıl','Bavyera, Almanya','Sığ, tuzlu lagünler ve alçak adalar. Çok ince taneli kireçtaşı tüyleri ve zarları sakladı.','Adanın biçimi. Canlılar fosil yatağında birlikte bulunur, kıyıda bu kadar yakın yaşadıkları kesin değildir.'),
 j4:C('Morrison ovası','~155-148 milyon yıl','Batı ABD','Uçsuz taşkın ovası, göletler, nehir boyu ağaçlar; yağış mevsimlikti.','Bitki sıklığı: ovanın ne kadar kurak olduğu tartışılır.'),
 j5:C('Kuruyan ova','Jura\'nın son yılları','Morrison birimi','Ulusal Park Servisi, bu yatakta en az üç ağır kuraklığın ve ardından taşkınların izini bildirir. Camarasaurus dişleri mevsimlik göçü gösterir.','Kuraklığın Jura\'nın sonuna bağlanması ve bütün sürülerin tek göçte toplanması tasarım yorumudur. Jura sonunda Triyas\'taki gibi büyük bir kitlesel yok oluş yoktur.')};
export const KAYNAK2=[
 ['Marsh ve Rowe 2020, Journal of Paleontology','Dilophosaurus\'un ayrıntılı incelemesi; Kayenta birimi','https://www.cambridge.org/core/product/39C2921EDC6E951AC9F94A22158CA4E5/core-reader'],
 ['Li ve ark. 2011, Volumina Jurassica','Shaximiao birimi dinozor toplulukları','https://vjs.pgi.gov.pl/article/download/26567/18275'],
 ['Kaliforniya Üniversitesi Paleontoloji Müzesi','Solnhofen kireçtaşı: sığ deniz ve adalar','https://ucmp.berkeley.edu/mesozoic/jurassic/solnhofen.html'],
 ['Turner ve Peterson 2004, Sedimentary Geology','Morrison ekosisteminin yeniden kurulması: kuru iklim, mevsimlik sel','https://pubs.usgs.gov/publication/70027121'],
 ['ABD Ulusal Park Servisi, Dinosaur National Monument','Morrison: bitkiler, hayvanlar ve en az üç ağır kuraklık','https://www.nps.gov/dino/learn/nature/morrison-formation.htm'],
 ['Tennant ve ark. 2017, Biological Reviews','Jura-Kretase geçişi: kitlesel yok oluş değil, uzun süren değişim','https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6849608/'],
 ['Tennant ve ark. 2016, Nature Communications','Deniz seviyesi ve Jura-Kretase çeşitliliği','https://www.nature.com/articles/ncomms12737/']];
for(const[k,d]of Object.entries(DINO))CANLI[k]=C(d.ad,`${d.L.toString().replace('.',',')} metre · ${d.bes==='et'?'etçil':d.bes==='ot'?'otçul':'karışık beslenir'}`,`${d.yer} · ${d.zaman.replace('myö','milyon yıl önce')}`,d.kanit,d.yorum);
for(const k in DINO)if(DINO[k].cag===2)CANLI[k].cag=2;
