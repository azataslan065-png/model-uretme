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

for(const[k,d]of Object.entries(DINO))CANLI[k]=C(d.ad,`${d.L.toString().replace('.',',')} metre · ${d.bes==='et'?'etçil':d.bes==='ot'?'otçul':'karışık beslenir'}`,`${d.yer} · ${d.zaman.replace('myö','milyon yıl önce')}`,d.kanit,d.yorum);
