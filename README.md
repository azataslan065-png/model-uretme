# Gemini denetim raporu
02.01.2027 14:40 · sürüm `17f04ef` · gemini-4-hydrogen

**5 geçti, 8 kaldı, 1 bakılamadı**

EN KÖTÜ 10 MODEL: 1) yeni_motor_ucak3 / ucak3 (8 yön simsiyah), 2) taze_ayakkabi (dokulu küp, et=''), 3) aslan6 (kâğıt gibi ince, 135°/180° kafası yok), 4) fincan (erimiş yatık kütle), 5) yeni_motor_otobus4 (altında asfalt levhası, teker=0), 6) yeni_motor_kopek3 / kopek3 (ince gövde, kafa yana çarpık, ikinci dil/silik yüz), 7) yeni_motor_c_firin1 / c_firin1 (kama gibi ezik, altı dalgalı), 8) yeni_motor_aslan6 (ördek gagası burun, kuyruk yok), 9) yeni_motor_fincan (tabak altında yüzen kırıklar), 10) taze_motosiklet (kask mantar gibi erimiş, teker=0). GENEL SONUÇ: Arayüz, çubuk koruması, Mixamo/FBX indirme seçenekleri, kütüphane hareketleri, hazır hayvan yürüyüşü ve 20 nesneli oyun denemesi (Fırlat olmadan) geçmiş durumda. Ancak 1b_yeni_motor testi çöktü, 3_kaydet_ac testinde kopek3 klip kaybetti (SORUN 1), fotoğraftan üretimde (özellikle uçak, taze_ayakkabi, otobüs, köpek, aslan, fincan, fırın, motosiklet) ağır biçim hataları sürüyor, z_godot_oyna_bolumu'nda fotoğraftan köpek hâlâ başı yan dönük yürüyor ve 5_durus_00..09 levhalarında Mermer büst, Fok/Kedi heykeli, Öfkeli boğa, Ofis yazıcısı, Örtülü araba, Konserve ve süt, Süslü hançer ve kını, Çay takımı, Çiçekli taç yön/bütünlük kurallarından kalıyor.

## Şartlar
### ❌ Kaldı: En kötü 10 model ve genel durum: Geçti demek için bütün zorunlu kuralların sağlanması
En kötü 10 model: 1) yeni_motor_ucak3/ucak3 (tüm 8 yön simsiyah), 2) taze_ayakkabi (dokulu küp, et=''), 3) aslan6 (90°/270° kağıt gibi ince, 135°/180° kafa yok), 4) fincan (erimiş yatık kütle), 5) yeni_motor_otobus4 (altında siyah asfalt parçası, teker=0), 6) yeni_motor_kopek3/kopek3 (ince gövde, kafa çarpık, 135°/180° ikinci dil/silik yüz), 7) yeni_motor_c_firin1/c_firin1 (kama gibi ezik, altı dalgalı), 8) yeni_motor_aslan6 (ördek gagası burun, kuyruk yok), 9) yeni_motor_fincan (tabak altında yüzen kırık parçalar), 10) taze_motosiklet (kask erimiş mantar gibi, teker=0).

**Düzeltme:** Fotoğraf motorunun yan/arka derinlik tahminini, uçak/ayakkabı/fincan/otobüs kırpma ve ölçekleme hatalarını ve 1b_yeni_motor testindeki çöküşü düzelt.

### ✅ Geçti: 1. Görev: Mixamo ve kategoriye uygun hareketlerin yüklenmesi, hız ve ayarlar
0_ekranlar_1.jpg (403 kütüphane hareketi, FBX/DAE/GLB/BVH/ZIP yükleme), 9c_yazi_ve_kutuphane_hareketleri.txt (araba, tank, ikiteker, ucak, heli, gemi, tren, esya, kapili, dort, tas, dino, kus, balik, orumcek, insan, yapi, yemek, bitki için tüm kütüphane eklemeleri geçti), 5_cubuk_hareket_ayari_indirme_secenekleri.txt (hız 2x, ayna+yerinde, kol açıklığı, kırpma, tekrar anahtarı geçti).

### ❌ Kaldı: 2. Görev: Fotoğraftan 3B üretim (Yüksek ayar yeni_motor_* ve Hızlı ayar *)
1b_yeni_motor.txt (60 kez TypeError: Cannot read properties of null reading 'dataset' ve 30000ms Timeout), yeni_motor_ucak3.jpg ve ucak3.jpg (8 yön simsiyah), taze_ayakkabi.jpg (ayakkabı yerine küp, 1_tanima_ve_hareket.txt et=''), yeni_motor_otobus4.jpg (altında zemin parçası), yeni_motor_kopek3.jpg (135°/180° ikinci dil), fincan.jpg ve aslan6.jpg (erimiş/eksik kafa).

**Düzeltme:** dist/uygulama.js AC() içindeki null dataset hatasını çöz; uçak render/merkezleme, ayakkabı tanıma/biçimlendirme, otobüs zemin maskesi ve köpek/aslan kafa aynalamasını düzelt.

### ✅ Geçti: 3. Görev: Arayüz yeniden tasarımı (açılır kapanır menü, kaydırırken bozulmayan çubuklar)
0_ekranlar_0..2.jpg (açılır kapanır Vücut/Yüz/Hareket ayarları/İskelet ve kareler bölümleri, eksi/artı düğmeleri ve sayı kutusu), 5_cubuk_hareket_ayari_indirme_secenekleri.txt (dikey/çapraz kaydırmada ayar değişmez, dokununca sıçramaz, yatay/artı/sayı yazma/geri-ileri al geçti).

### ✅ Geçti: 4. Görev: Hareket hız ayarı ve Mixamo indirme seçenekleri
0_ekranlar_2.jpg (Görünüm Skin, FPS, Kare azaltma seçenekleri) ve 5_cubuk_hareket_ayari_indirme_secenekleri.txt (görünümsüz FBX 252 KB, 60 FPS > 24 FPS, azaltma küçültür, FBX geri yükleme sapma 0.0028 m, T duruşu FBX dolu ve geri yükleniyor).

### ✅ Geçti: 5. Görev: Cansız nesneler (kapı, dolap, taç, araba) ve hazır model çeşitliliği
1_cansiz_ve_hazir_0..2.jpg (577 hazır model, taç/kapı/dolap/araba kategorileri), 7_hazir_modeller_kapi_tac_dolap_araba.txt (hepsi geçti), 9_fotograftan_dolapta_kapi_cekmece_bulma.txt (c_dolap1 4 çekmece, c_dolap2 1 kapı buldu), 2_kapaklari_acik_c_dolap1.jpg ve 2_kapaklari_acik_c_dolap2.jpg.

### ❌ Kaldı: Canlı hareketleri: türe uygun hız/davranış, arka bacakların hareketi, filin zıplamaması, yırtılma olmaması
5_yuruyen_canlilar.jpg, 5_kosan_ve_kucuk_canlilar.jpg ve 5_fil_ve_kaplumbaga_oyunda.jpg görüntülerinde hazır Fil/Kaplan/Zürafa/Deve/Kaplumbağa arka bacakları hareket ediyor ve Filde zıplama yok; ancak z_godot_oyna_bolumu.jpg (3. ve 4. kare) fotoğraftan üretilen Köpek yürürken kafasını hâlâ yana/arkaya çevik tutuyor ve 5b_yuruyus_ve_fil_testi.txt içinde 404 hatası var.

**Düzeltme:** Fotoğraftan üretilen canlılarda (kopek3) kafa yönünü yürüyüş yönüyle düzelt ve 5b testindeki 404 kaynağını gider.

### ❌ Kaldı: Zorunlu Kural 1 (Yön): Duruşta gövde, boyun, baş ve kuyruğun aynı düz çizgide ileri bakması
5_durus_04.jpg içinde Mermer büst (6. sıra 2. sütun) başı 27° sağa dönük, Fok heykeli (4. sıra 2. sütun) gövde/baş 9° eğri, Kedi heykeli (5. sıra 2. sütun) -9° dönük; 5_durus_00.jpg Öfkeli boğa (7. sıra 1. sütun) üstten görünümde omurga/kuyruk eğri; kopek3/yeni_motor_kopek3 kafası yana dönük.

**Düzeltme:** Mermer büst, Fok heykeli, Kedi heykeli, Öfkeli boğa ve fotoğraftan canlı modellerin duruş yönlerini ileri eksene hizala.

### ❌ Kaldı: Zorunlu Kural 2 (Yan duran nesne): Araç, sandalye, ayakkabı, kutunun eksene paralel durması
5_durus_08.jpg içinde Ofis yazıcısı (2. sıra 1. sütun) önden görünümde 90° yan duruyor; 5_durus_09.jpg içinde Örtülü araba (9. sıra 2. sütun) önden görünümde tam yan profil veriyor (90° dönük); Çiçekli taç (8. sıra 1. sütun) -81° sapma.

**Düzeltme:** Ofis yazıcısı, Örtülü araba ve Çiçekli taç modellerinin ön yönünü +Z eksenine döndür.

### ❌ Kaldı: Zorunlu Kural 3 (Bütünlük): Eksik/fazladan/kopuk parça ve aynı modelde iki ayrı nesne olmaması
5_durus_05.jpg Konserve ve süt (4. sıra 1. sütun: 3 ayrı nesne), 5_durus_08.jpg Süslü hançer ve kını (10. sıra 3. sütun: 2 ayrı nesne yan yana), 5_durus_09.jpg Çay takımı (6. sıra 3. sütun: ayrık fincan/demlik); fotoğraftan yeni_motor_otobus4 (zemin parçası), yeni_motor_fincan (altında yüzen parçalar), yeni_motor_c_lamba1 (çıkıntılı dikenler), yeni_motor_insan4 (kafada boynuz), aslan6 (eksik kafa).

**Düzeltme:** Çoklu nesne içeren hazır modelleri tek nesneye indirge veya birleştir; fotoğraf motorundaki artık/kopuk parçaları temizle.

### ✅ Geçti: Zorunlu Kural 5 (Oyun denemesi): Her nesnenin kendi işini yapması ve Fırlat düğmesinin olmaması
6_nesne_denemesi_0..3.jpg (20 nesne: top şutlanır, kılıç kutu devirir, bardak dolup dökülür, lamba yanar, gitar nota çalar, koltuk/el arabası yük alır, şapka başa takılır, ayakkabı yürür, dürbün yakınlaştırır, söndürücü sıkar, hamburger ısırılır, aloe sulanır, satranç/dart/zar/saat/TV/bovling çalışır) ve 5_fil_ve_kaplumbaga_oyunda.jpg; hiçbirinde Fırlat düğmesi yok.

### ❌ Kaldı: Zorunlu Kural 6 (5c_durus_ve_yon_olcumu.txt): Her ŞÜPHELİ satırın levhada doğrulanması
5c_durus_ve_yon_olcumu.txt içindeki 74 ŞÜPHELİ satır 5_durus_04..09.jpg ile karşılaştırıldı: DOĞRU KUSURLAR: Fok heykeli (+9° eğri), Kedi heykeli (-9° dönük), Mermer büst (+27° baş dönük), Konserve ve süt (3 ayrı parça), Ofis yazıcısı (-90° yan dönük), Süslü hançer ve kını (2 ayrı parça), Çay takımı (ayrık parçalar), Çiçekli taç (-81° asimetrik/dönük), Moka demliği (kulp yan), Arac/eşya setleri (Yemek masası takımı, Ansiklopedi takımı, Tahta oyuncak tren ayrık parçalı). YANLIŞ ALARMLAR (tek nesne olup alt-parça veya simetri bozan kulp/düğme yüzünden işaretlenenler): Kobra heykeli, Özgürlük Heykeli (meşale kolu asimetrisi), Doğum günü pastası, Ahşap hoparlör/kova/piyano/masa/merdiven/radyo/çekiç, Antika meç, Arp, Balta, Basketbol potası, Beyzbol sopası, Boru lamba, Dambıl, Dart tahtası, Deri bar taburesi/evrak çantası, Desenli koltuk, Döküm soba, Dürbün, El feneri/radyosu, Eski mikrofon, Güvenlik kamerası, Kaykay, Kurbağacık anahtarı, Kırmızı ekmek kızartma makinesi, Lastik çizme (çift), Mavi ofis koltuğu, Mektuplu şişe, Metal çalışma masası, Mikrodalga fırın (sağdaki tuşlar yüzünden 87°), Mızrak, Ocak, Okul sırası, Park bankı, Pirinç masa lambası/vazo, Satranç takımı, Savaş çekici, Silindir şapka, Siyah kuyruklu piyano, Sokak lambası, Su şişesi, Süslü gürz/çerçeve, Teyp, Ukulele, Yangın musluğu, Yatık şarap fıçısı, Yeşil berjer, Yuvarlak metal gözlük, Yuvarlak yemek masası, Çekmeceli ofis/çalışma masası, Çiçekli vazo, Çöp kutusu, Ödül kupası, Şömine saati.

**Düzeltme:** Doğrulanmış 8 yön/bütünlük kusurunu (Mermer büst, Fok/Kedi heykeli, Ofis yazıcısı, Konserve ve süt, Süslü hançer ve kını, Çay takımı, Çiçekli taç) düzelt.

### ❌ Kaldı: Kaydet/aç, tür değiştir, dışa aktar ve Collada/GLB geri açma
9b_collada_glb_geri_acma_ek_ayarlar.txt tümü geçti ancak 3_kaydet_ac_tur_degistir_disa_aktar.txt çıktısında kopek3 için 'FARK klip 6 5' hatası vererek 'SORUN 1' ile kaldı.

**Düzeltme:** kopek3 GLB dışa/içe aktarımında kaybolan 6. hareket klibini (Otlama/Kükreme) koru.

### ❔ Bakılamadı: Her aşamanın Gemini tarafından kontrol edilmesi
Verilen test çıktıları ve görüntüler arasında Gemini denetim kaydı ya da onayı yok.

**Düzeltme:** Gemini kontrol çıktısını test raporlarına ekle.

## Görüntüler
- **yeni_motor_ucak3** (1/10): Yüksek ayar: Soldaki fotoğraf dışında sağdaki 8 açının (0°-315°) tamamı simsiyah ve boş, model hiç görünmüyor.
- **ucak3** (1/10): Hızlı ayar: Orta önizlemede küçük uçak var ancak sağdaki 8 yönün tamamı simsiyah/boş.
- **taze_ayakkabi** (1/10): Hızlı ayar (Claude görmedi): Ayakkabı fotoğrafından bağcık dokulu kapalı bir küp/kutu üretilmiş; tür tanımada et='' boş kalmış.
- **aslan6** (2/10): Hızlı ayar: 90° ve 270° açılarında gövde kağıt gibi ince; 135° ve 180° açılarında aslanın kafası ve yüzü tamamen yok/kesik; kuyruk yok (arka bacaklar fotoğrafta yok).
- **fincan** (2/10): Hızlı ayar: Fincan yana eğilip tabağın üstüne erimiş bir kütle gibi yapışmış; kulp ve kaşık 45°/90°/135° açılarında bozuk yumrulara dönüşmüş.
- **yeni_motor_otobus4** (3/10): Yüksek ayar: 90°, 135°, 180°, 225°, 270°, 315° açılarında otobüsün altında yol/asfalt kalıntısı düz levha hâlinde yapışık; teker=0.
- **yeni_motor_kopek3** (3/10): Yüksek ayar: 90° ve 270° açılarında gövde çok ince; kafa fotoğraftaki gibi yana dönük kalmış; 135° ve 180° açılarında başın görünmeyen yanından ikinci pembe dil sarkıyor; 225° ön bacaklar kesik.
- **kopek3** (3/10): Hızlı ayar: 90° ve 270° açılarında kağıt gibi ince; 135° açısında başın sol/uzak yüzü tamamen silik ve yüzsüz; z_godot_oyna_bolumu.jpg içinde yürürken kafası ters/yan dönük.
- **yeni_motor_c_firin1** (3/10): Yüksek ayar: 90°, 135°, 270° açılarında mikrodalga üçgen kama şeklinde sıkışmış; 0° ve 45° alt kenar dalgalı/erimiş; 180° arka yüz şişkin siyah kütle.
- **c_firin1** (3/10): Hızlı ayar: 90° ve 270° açılarında gövde üçgen gibi ezilmiş, ön-alt kenar erimiş, arka yüzü dalgalı.
- **yeni_motor_aslan6** (4/10): Yüksek ayar: 0°, 90°, 135°, 315° açılarında burun ördek gagası gibi öne uzamış; 225° arka görünümde kuyruk yok ve gövde erimiş (arka bacak ucu fotoğrafta yok).
- **yeni_motor_fincan** (4/10): Yüksek ayar: 45°, 90°, 135°, 180°, 225°, 270° açılarında tabağın altında havada duran kırık/erimiş çanak-kaşık parçaları var.
- **taze_motosiklet** (4/10): Hızlı ayar (Claude görmedi): Gidondaki kask tüm açılarda erimiş mantar kütlesine dönüşmüş; 90°/225°/270° ön teker ve grenaj beyaz/gri erimiş kütle; teker=0.
- **yeni_motor_minibus5** (4/10): Yüksek ayar: 135° ön yüz ezik/erimiş, 180° ve 225° yan gövdede siyah delik/leke var (ön teker köşesi fotoğrafta yok).
- **minibus5** (4/10): Hızlı ayar: 90°, 135°, 180° ön cam ve burun metalik bulanık kütle, alt kısım erimiş (ön köşe fotoğrafta yok).
- **yeni_motor_c_telefon1** (4/10): Yüksek ayar: 45°, 90°, 270° ahşap kutu dikdörtgen yerine eğik takoz biçiminde; 90°/270° ahize borusu ince sapla dışa fırlamış; 180° arka yüz siyah kütle (soldaki ahize fotoğraftan alınmamış).
- **c_tac2** (4/10): Hızlı ayar: Torna gövde tacın tepesindeki haçı tamamen yutmuş/küçük yumruya çevirmiş, kemer kabartmaları düz küreye gerilmiş.
- **heli6** (4/10): Hızlı ayar: 90°, 135°, 270° gövde yamulmuş ve buruşuk, pervaneler kırık/asimetrik, kuyruk eğri.
- **yeni_motor_c_lamba1** (5/10): Yüksek ayar: 45°-315° açılarında tepede yatay beyaz/gri çıkıntı ve gövde kubbesinin yanlarında sivri diken/artıklar oluşmuş.
- **yeni_motor_c_gramofon1** (5/10): Yüksek ayar: 90°, 135°, 180°, 225°, 270° borunun arkasında beyaz/gri erimiş kütle yapışık; kurma kolu kopuk/erimiş.
- **yeni_motor_heli6** (5/10): Yüksek ayar: 90°, 135°, 180° ana pervane uçları bükük ve fazladan çatal/çubuk oluşmuş; alt gövde pütürlü.
- **c_telefon1** (5/10): Hızlı ayar: Kutu formu yeni_motordan iyi ancak konuşma hunisi gövdeye yapışmış, arka/yan yüzeyler çamurlu.
- **yeni_motor_c_tac2** (6/10): Yüksek ayar: Tepedeki haç korunmuş fakat 90°, 135°, 180°, 225°, 270°, 315° açılarında yandan dışa uzanan ince tel/artık var, alt kenar koyu.
- **yeni_motor_insan4** (6/10): Yüksek ayar: Başın üstündeki askı halkası 45°-315° açılarında arkaya uzanan kalın bir boynuza dönüşmüş; 90°/270° yan profil biraz yassı.
- **insan4** (6/10): Hızlı ayar: Baş üstündeki askı sivri çıkıntıya dönüşmüş; 180° sırt dokusu koyu/düz.
- **c_canta1** (6/10): Hızlı ayar: 90° ve 270° yan görünümlerde çanta üst köşelerinde sivri çıkıntılar ve bozuk saplar var.
- **c_gramofon1** (6/10): Hızlı ayar: Kurma kolu eksik, borunun ağız kenarı 45° ve 225° açılarında hafif dalgalı.
- **otobus4** (6/10): Hızlı ayar: Zemin parçası yok ve bütünlük iyi ancak 90°/135° arka yüz koyu/bulanık ve teker=0.
- **golfA** (6/10): Hızlı ayar: Ön cam beyaz/puslu, 225°/270° arka cam ve kapak lekeli/bulanık.
- **kamyon2** (6/10): Hızlı ayar: 45°/90° kabin önü hafif erimiş, 225°/270° arka kapılar bulanık.
- **c_araba2** (6/10): Hızlı ayar: 135°/180° kaput ve karşı yan pencerelerde koyu dalgalı lekeler var.
- **rex4** (6/10): Hızlı ayar: Ayaklarının altındaki kaide modeliyle birlikte havada duruyor, 90°/270° biraz ince.
- **yeni_motor_trex35** (6/10): Yüksek ayar: 180° ve 225° sırt ve kuyruk ucunda beyazımsı oyuk/çukur var (ayaklar fotoğrafta yok).
- **trex35** (6/10): Hızlı ayar: 225° sırt üstü hafif sıkışık, görünmeyen yan daha koyu (ayaklar fotoğrafta yok).
- **yeni_motor_c_dolap2** (7/10): Yüksek ayar (kapili kuralı gereği hızlı motora düşüyor): Ön yüz net ama 90°, 180°, 270° yan ve arka yüzler bulanık kahverengi sıva.
- **c_dolap2** (7/10): Hızlı ayar: 90°, 180°, 270° yan/arka yüzler bulanık; 2_kapaklari_acik_c_dolap2 kapağı düzgün açılıyor.
- **c_dolap1** (7/10): Hızlı ayar: Yan ve arka yüzler soluk gri tahmin; 2_kapaklari_acik_c_dolap1 ortadaki çekmece kutusuz düz levha gibi öne çıkıyor.
- **c_lamba1** (7/10): Hızlı ayar: Bütün açılardan düzgün simetrik fener, 90°/270° cam geçişleri hafif bulanık.
- **taze_lamba** (7/10): Hızlı ayar (Claude görmedi): Simetrik ve temiz lamba, 90°/270° cam dikiş yerleri hafif bulanık.
- **yeni_motor_c_canta1** (8/10): Yüksek ayar: Sağlam kutu ve doku; yalnız 90° ve 270° açılarında sapların tepe kısmı hafif bükük.
- **yeni_motor_c_kapi2** (8/10): Yüksek ayar: Düz kanat temiz, yalnız üst kemer pervazı düz gri tahmin edilmiş ve arka yüz önü birebir aynalıyor.
- **c_kapi2** (8/10): Hızlı ayar: Kapı kanadı düzgün açılıyor, üst pervaz düz gri ve arka yüz ön dokuyu kopyalıyor.
- **yeni_motor_c_koltuk1** (8/10): Yüksek ayar: Tüm bacaklar, kolçaklar ve minder sağlam; 180° sırt arkası biraz bulanık.
- **c_koltuk1** (8/10): Hızlı ayar: Dört ayak ve kolçaklar düzgün, 180° arka yüz biraz bulanık.
- **yeni_motor_golfA** (8/10): Yüksek ayar: Tüm açılardan temiz ve gerçekçi araç formu, yalnız 180°/270° karşı yan hafif mat.
- **yeni_motor_kamyon2** (8/10): Yüksek ayar: Kabin, dorse, tekerlekler ve karşı yandaki MTC yazısı düzgün; hafif yüzey pütürü.
- **yeni_motor_rex4** (8/10): Yüksek ayar: İki bacak, kafa ve kuyruk her açıdan temiz ve hacimli; kuyruk ucundaki pembe etiket fotoğraftan kalmış.

## Ek bulgular
- **yuksek:** Yüksek kalite motorunun otomatik testi (1b_yeni_motor) onlarca JS TypeError hatası verip 30 saniye zaman aşımıyla çöktü; taze modellerin Yüksek ayar görüntüleri de bu yüzden üretilemedi. (1b_yeni_motor.txt: '[HATA] TypeError: Cannot read properties of null (reading dataset) at AC' ve 'Timeout 30000ms exceeded'.)
- **yuksek:** otobus4 ve taze_motosiklet modellerinde tekerlekler algılanmadı (teker:0), bu yüzden sürüşte tekerlek dönme hareketleri çalışmıyor. (1_tanima_ve_hareket.txt: otobus4 'teker:0' ve taze_motosiklet 'teker:0'.)
- **orta:** Örtülü araba modeli 5c ölçümünde ŞÜPHELİ olarak bile yakalanmamış ama levhada 90° yan duruyor. (5_durus_09.jpg (9. sıra 2. sütun) ve 5c_durus_ve_yon_olcumu.txt (listede yok).)
- **orta:** 5b yürüyüş testinde 404 kaynak hatası var ve Godot önizlemesinde kuş/helikopter kare hızı 5.0 FPS'ye düşmüş. (5b_yuruyus_ve_fil_testi.txt ('Failed to load resource: 404') ve 4_godot.txt ('OYNA kare hizi 5.0').)
- **orta:** Gez (şehir kurma) özelliği doku/gökyüzü indirmek için internet bağlantısı istiyor; çevrimdışı/dış servis kısıtıyla çelişebilir. (Kod farkı: kaynak/src/yerlesim (tost: 'Doku indirmek için internet gerekiyor').)
- **dusuk:** Dolap parça bulma tost bildirimi ekranın altındaki hareket düğmelerinin üstünü kapatıyor; Oda kapısı oyununda kamera bakışı kapıdan tamamen uzaklaşabiliyor. (1_cansiz_ve_hazir_2.jpg (4. ve 5. kare) ve 4_oyun_kontrolleri_2.jpg (8. kare).)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.