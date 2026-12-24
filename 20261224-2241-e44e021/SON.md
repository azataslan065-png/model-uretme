# Gemini denetim raporu
24.12.2026 22:41 · sürüm `e44e021` · gemini-helium

**4 geçti, 8 kaldı, 1 bakılamadı**

EN KÖTÜ 10 MODEL: 1) yeni_motor_taze_kopek (1/10, yatan erimiş kahverengi yavru köpek yığını); 2) yeni_motor_heli6 (1/10, çift kabinli erimiş helikopter kaosu); 3) taze_at (1/10, ince kağıt levha, hayvan sanıldı); 4) yeni_motor_aslan6 (2/10, ördek gagalı yüz, yapışık ön bacaklar); 5) yeni_motor_c_kapi2 (2/10, kapı yerine içi boş kalın taş kutu); 6) yeni_motor_insan4 (2/10, yapışık mumya uzuvlar, başta boynuz); 7) taze_dinozor (2/10, balık sanılıp yüzme verildi); 8) taze_ucak (2/10, ezilmiş enkaz, savaş uçağı sanıldı); 9) taze_kopek (3/10, Hızlı ayarda karnından sarkan 5. bacak); 10) kopek3 / yeni_motor_kopek3 (3-4/10, baş kalıcı yana dönük ve bir tarafı boş bulanık leke; oyunda da böyle yürüyor). — GENEL DURUM: Hareket kütüphanesi (403 insan + türe özel hareketler), hız/kırpma/ayna/kol açıklığı, Mixamo uyumlu FBX/DAE/GLB/OBJ/STL/USDZ indirme, çubuk korumaları, Fırlat düğmesinin kaldırılması ve nesneye özel oyun denemelerinin büyük bölümü (top, kılıç, bardak, lamba, gitar, dürbün, söndürücü, hamburger, dart, zar, saat, TV) başarıyla çalışıyor. Fil artık zıplamıyor ve dört ayaklıların arka bacakları yürüyor. Ancak fotoğraf motoru (özellikle Claude'un önceden görmediği taze_köpek/taze_at/taze_dinozor/taze_uçak ve yüksek ayardaki heli6/aslan6/kapi2/insan4) hâlâ ciddi kusurlu; Kapı/Dolap açılışındaki boş sahne, otobüsün dönmeyen tekerleri, filin oyunda birbirine değen arka bacakları ve kapkara bazı hazır modeller düzeltilmeden iş geçmiş sayılmaz.

## Şartlar
### ✅ Geçti: 1. Görev: Hareketlerin tamamlanması, Mixamo uyumlu hareket kütüphanesi ve yükleme
0_ekranlar_1 (Modelde 24, Kütüphane 403, Mixamo dosya yükle: FBX, DAE, GLB, BVH, ZIP), 3_her_tur_kutuphane_0 ve 3_her_tur_kutuphane_1 (tüm canlı/cansız türlere hareket ekleme çalışıyor), 5_cubuk_hareket_ayari_indirme_secenekleri.txt (T duruşlu FBX yükleme TAMAM), 9c_yazi_ve_kutuphane_hareketleri.txt (hepsi geçti).

### ❌ Kaldı: 2. Görev: Fotoğraftan 3B model üretimi (Yüksek ayar: yeni_motor_* ve Hızlı ayar: <ad>.jpg)
Yüksek ayar: yeni_motor_taze_kopek (ayakta beyaz köpek yerine yatan erimiş kahverengi yavru oldu), yeni_motor_heli6 (çift kabinli erimiş enkaz), yeni_motor_aslan6 (yüz yana ördek gagası gibi uzadı, ön bacaklar yapıştı), yeni_motor_c_kapi2 (düz kapı yerine içi boş kalın taş kutu), yeni_motor_insan4 (kol/bacak mumya gibi yapışık, başta bükük boynuz), yeni_motor_fincan (kaşık tabağın altından sarkan dokunaç oldu), yeni_motor_kopek3 (135° ve 180° yüz boş bulanık leke). Hızlı ayar: taze_at (ince kağıt levha), taze_dinozor (balık sanıldı), taze_ucak (ezilmiş enkaz), taze_kopek (5. bacak sarktı), aslan6 (90°/270° kağıt gibi ince), kopek3 (135° yüz boş leke), fincan (yamuk ve kulpsuz).

**Düzeltme:** Yüksek motorda çok yönlü tutarlılığı ve uzuv ayrımını düzelt; kapı, lamba, taç için yeni motor devredeyken kanatKur ve tornaKur devre dışı bırakılmasın (kaynak/src/yerel3b.js); fotoğrafta görünmeyen arka/yan yüzlerde başı ileri doğrultup iki yanı ayrı oluştur; kesik portre ve çizimleri tür olarak doğru ayırt et.

### ❌ Kaldı: 3. Görev: Arayüz yeniden tasarımı (açılır kapanır menü, çubukların istemeden bozulmaması)
5_cubuk_hareket_ayari_indirme_secenekleri.txt (dikey kaydırma, çapraz dokunma, dokununca sıçramama, geri/ileri al, + düğmesi, sayı yazma hepsi TAMAM) ve 0_ekranlar_0/1/2 düzenli; ANCAK 1_cansiz_ve_hazir_2 ilk 3 karede (Kapı ve Dolap ilk açıldığında) 3B sahne tamamen boş karanlık görünüyor ve aynı levhanın son 2 karesi ile 3_her_tur_kutuphane_0/1 levhalarında beyaz bildirim balonu (4 parça bulundu, modele eklendi vb.) hareket listesinin satırlarını kapatıyor.

**Düzeltme:** Kapı/Dolap açılınca ilk karede modelin sahnede hemen görünmesini sağla ve alt bildirim balonlarını liste satırlarını örtmeyecek konuma taşı.

### ✅ Geçti: 4. Görev: Hareket hız ayarı ve Mixamo indirme seçenekleri
0_ekranlar_1 (1x hız çubuğu), 0_ekranlar_2 (Görünüm/Skin, FPS, Kare azaltma seçenekleri), 5_cubuk_hareket_ayari_indirme_secenekleri.txt (hız 2×, görünümsüz çok küçük, 60 kare 24 kareden büyük, azaltma küçültür, FBX geri yükleme, T duruşu dosyası dolu: hepsi geçti), 3_kaydet_ac_tur_degistir_disa_aktar.txt (glb, gltf, fbx, obj, stl, usdz dolu), 9b_collada_glb_geri_acma_ek_ayarlar.txt (DAE/GLB/PNG/MP4 TAMAM).

### ✅ Geçti: 5. Görev: Ek faydalı ayarlar (ayna, yerinde, kol açıklığı, kırpma, birleştirme, poz sabitleme)
5_cubuk_hareket_ayari_indirme_secenekleri.txt (ayna+yerinde, kol açıklığı, baştan/sondan kırpma, tekrar anahtarı, ayarları sıfırla TAMAM), 9b_collada_glb_geri_acma_ek_ayarlar.txt (birleştirme, kaydet/aç, poz sabitleme TAMAM).

### ❌ Kaldı: 6. Görev: Her nesne için daha fazla hazır ve detaylı model (canlı ve cansız)
577 hazır model var ve Kraliyet tacı, Gotik dolap, Turuncu kas arabası gibi modeller kaliteli (1_cansiz_ve_hazir_0/1). ANCAK 5_durus_04 (Viktorya sokak lambası kapkara görünmez, T-Rex iskeleti aşırı karanlık, Ada/Köknar/Çam ağaçları neredeyse yapraksız cılız dal), 5_durus_07 (Kupa bardak kapkara), 5_durus_08 (Mızrak, Savaş çekici, Sokak lambası, Süslü gürz karanlık/çok ince), 5_durus_01 (Pizza kamyoneti üstten dev pizza dilimi biçimli, Kamyon dorsesi ve Yeşil şehir otobüsü düz tek renk kutu).

**Düzeltme:** Kapalı siyah malzemeli (Viktorya sokak lambası, Kupa bardak, T-Rex iskeleti) modelleri aydınlık materyalle düzelt, çok seyrek ağaçları daha dolgun yapraklı modellerle değiştir veya düzelt.

### ❌ Kaldı: Canlıların kendine özgü hareketleri, hızları, arka bacaklar, yırtılma ve filin zıplamaması
Olumlu: 5_yuruyen_canlilar (Fil, Kaplan, Zürafa, Süslü deve rahvan yürüyüş, Kaplumbağa arka bacakları hareket ediyor), 5_kosan_ve_kucuk_canlilar (Fil koşarken zıplamıyor, en az bir ayak yerde; Kaplan ve Jaguar dörtnala dinamik), 5_fil_ve_kaplumbaga_oyunda (Filde zıplama düğmesi yok; Hortum kaldırma, Hortumla yeme, Hızlan var). Olumsuz: 5_fil_ve_kaplumbaga_oyunda (Fil adım 1 ortası/sonu arka bacaklar kuyruk altında birbirine çok yaklaşıp üst üste biniyor/sıkışıyor); 1_tanima_ve_hareket.txt (taze_dinozor balık sanılıp Yüzme aldı; taze_at at üstünde asker çizimi olduğu halde Otlama/Kükreme aldı); 4_oyun_kontrolleri_2 ve z_godot_oyna_bolumu (kopek3 yüzü yana dönük ve bir tarafı boş bulanık leke).

**Düzeltme:** Filin oyundaki yürüyüşünde arka bacakları birbirine yaklaşmayacak şekilde ayır; dinozor portresini balık olarak sınıflandırma.

### ❌ Kaldı: 1. Kural - Yön: duruşta gövde/boyun/baş/kuyruk düz çizgi ve ileri bakış (5_durus_*.jpg ve 5c doğrulaması)
Hazır hayvanların çoğu (5_durus_00) düz ve simetrik; ANCAK 5_durus_04 Mermer büst (27° yana dönük: doğru), Fok heykeli (9° kıvrık: doğru), Kedi heykeli (-9° baş/kuyruk yana kıvrık: doğru). Ayrıca 5c_durus_ve_yon_olcumu.txt 74 ŞÜPHELİ satırı levhada kontrol edildi: GERÇEK ayrı parça/duruş olanlar: Konserve ve süt (5_durus_05, 3 ayrı nesne: doğru), Mermer büst (27°: doğru), Fok heykeli (9°: doğru), Kedi heykeli (-9°: doğru), Süslü hançer ve kını (5_durus_08, 2 ayrı parça: doğru), Çay takımı (5_durus_09, çok parçalı takım: doğru), Özgürlük Heykeli (48° asimetrik poz/kol: doğru). YANLIŞ ALARM (düz duran ama en>boy veya bağlı alt parça yüzünden ŞÜPHELİ çıkanlar): Kobra heykeli (yuvarlak kaidede bütün), Doğum günü pastası (düzgün yuvarlak), Ahşap merdiven (-90° ama öne düz bakıyor), Ahşap çekiç (-90° ama düz), Arp (-90° ama öne düz), Döküm soba (-24° boru/kulp asimetrisi), Eski mikrofon (-18° kablo), Kurbağacık anahtarı (-90° dik düz), Mektuplu şişe (-90° dik yuvarlak), Mikrodalga fırın (87° ama öne düz bakıyor), Ofis yazıcısı (-90° ama öne düz), Pirinç masa lambası (-84° ama öne düz), Yemek masası takımı (-90° dikdörtgen düz), Çekmeceli ofis masası (-87° ama öne düz), Çiçekli taç (-81° yuvarlak düz), Çöp kutusu (-90° dik silindir). Ayrıca şu 50 eşya levhada birleşik ve düz duruyor (alt ağlar ayrı parça sayılmış): Ahşap hoparlör, Ahşap kova, Ahşap kuyruklu piyano, Ahşap masa, Ahşap radyo, Ansiklopedi takımı, Antika meç, Balta, Basketbol potası, Beyzbol sopası, Boru lamba, Dambıl, Dart tahtası, Deri bar taburesi, Deri evrak çantası, Desenli koltuk, Dürbün, El feneri, El radyosu, Güvenlik kamerası, Kaykay, Kırmızı ekmek kızartma makinesi, Lastik çizme, Mavi ofis koltuğu, Metal çalışma masası, Moka demliği, Mızrak, Ocak, Okul sırası, Park bankı, Pirinç vazo, Satranç takımı, Savaş çekici, Silindir şapka, Siyah kuyruklu piyano, Sokak lambası, Su şişesi, Süslü gürz, Süslü çerçeve, Tahta oyuncak tren, Teyp, Ukulele, Yangın musluğu, Yatık şarap fıçısı, Yeşil berjer, Yuvarlak metal gözlük, Yuvarlak yemek masası, Çekmeceli çalışma masası, Çiçekli vazo, Ödül kupası, Şömine saati.

**Düzeltme:** Mermer büst ve fotoğraf motorundan gelen kopek3 gibi yana dönük başları düzelt; 5c ölçümünde eni boyundan geniş simetrik eşyalarda -90° ve bağlı alt ağlarda ayrı parça yanlış alarmlarını temizle.

### ✅ Geçti: 2. Kural - Yan duran nesne: araç, sandalye, ayakkabı, kutu eksene paralel
5_durus_01 (araçlar, motosikletler, bisikletler, trenler), 5_durus_02/03 (dolaplar, kapılar, pencereler, binalar), 5_durus_05..09 (sandalyeler, koltuklar, yataklar, ayakkabılar, kutular, masalar) tamamı eksene paralel ve önü öne bakar. (Not: fotoğraftan Hızlı ayarla üretilen fincan yamuktur; bu 2. Görev altında kaldı sayıldı.)

### ❌ Kaldı: 3. Kural - Bütünlük: eksik, fazladan, kopuk, karışmış parça veya iki ayrı nesne olmaması
Fotoğraf motorunda ağır kusurlar: yeni_motor_heli6 (çift kabinli erimiş enkaz), yeni_motor_taze_kopek (biçimsiz yatan kahverengi köpek yığını), yeni_motor_aslan6 (ördek gagalı yüz, yapışık ön bacaklar), yeni_motor_insan4 (yapışık uzuvlar, bükük boynuz), yeni_motor_fincan (tabak altı dokunaç kaşık), yeni_motor_c_lamba1 (yatay dikenler), yeni_motor_c_tac2 (havada tel ve kırmızı top), taze_kopek (5. bacak), taze_ucak (ezilmiş enkaz ve askı dikenleri), c_telefon1 (ahize kayıp). Hazır modellerde birden çok ayrı nesne içeren sahneler: Konserve ve süt (5_durus_05), Yol bariyeri ve koniler (5_durus_04), Matruşka bebekler (5_durus_07), Tarlada traktör sahnesi (5_durus_03), Çay takımı (5_durus_09).

**Düzeltme:** Fotoğraf motorundaki çift/kopuk/erimiş parçaları ve gereksiz sarkan artıkları gider; hazır kütüphanede çok parçalı sahneleri tek nesne ölçütüne göre gözden geçir.

### ❌ Kaldı: 4. Kural - Hareket: gövdeye girmeme, donuk hareket olmaması, ad ile hareket uyumu
1_tanima_ve_hareket.txt ve 1b_yeni_motor.txt (otobus4 teker: 0, kemik: 1 — sürüşte tekerler dönmüyor; taze_dinozor balık hareketleri aldı), 5_fil_ve_kaplumbaga_oyunda (Fil arka bacaklar adım 1 sonu iç içe biniyor), 4_oyun_kontrolleri_0 (Buharlı lokomotif GÜÇ yüksekken 0 km/sa görünüyor çünkü FREN de basılı), 4_oyun_kontrolleri_2 (Adam koşarken sol bacak arkada saklanıp tek bacak gibi görünüyor; Pervazlı oda kapısı son karede kamera kapıdan tamamen boş çimene dönmüş), 6_nesne_denemesi_1 (Mor spor ayakkabı havada süzülüyor ve rengi pembe), 6_nesne_denemesi_3 (Bovling topu havada duran beyaz dikdörtgen blokların içinden geçiyor).

**Düzeltme:** otobus4 teker algılamasını düzelt, fil arka bacak açıklığını artır, ayakkabıyı yere oturt, bovling lobutlarını gerçek lobut şeklinde zemine koy, kapı oyununda kamerayı kapıya kilitli tut.

### ❌ Kaldı: 5. Kural - Oyun denemesi: her nesne kendi işini yapar, Fırlat düğmesi olmamalı (6_nesne_denemesi_*.jpg)
Olumlu: hiçbir görüntüde (4_oyun_kontrolleri_0..2, 5_fil_ve_kaplumbaga_oyunda, 6_nesne_denemesi_0..3) Fırlat düğmesi yok; futbol topu şut/zıplat, kılıç savurma/kutuları devirme, kupa doldur/boşalt/eğme, gaz lambası gece/yakma, gitar notalar, dürbün yakınlaşma, yangın söndürücü köpük, hamburger ısırma, aloe vera sula/rüzgar, dart ok atma, karpuz zar atma, çalar saat alarm, eski TV açma çalışıyor. Olumsuz: 6_nesne_denemesi_1 (Mor spor ayakkabı pembe görünüyor ve adım sonunda havada uçuyor), 6_nesne_denemesi_3 (Bovling topu kutu şekilli havada beyaz lobutların içine giriyor), 6_nesne_denemesi_2 (Eski ahşap ev yalnız Gece/gündüz ve Eğil/kalk sunuyor, eve özel kapı/ışık yok; Satranç takımı taş oynatmak yerine tüm tahtayı havaya kaldırıyor), 6_nesne_denemesi_0 (Kupa bardak kapkara).

**Düzeltme:** Ayakkabı adımında zemine temas sağla, bovling lobutlarını düzelt, eve ve satranç takımına daha anlamlı etkileşim ekle, kupa bardak malzemesini aydınlat.

### ❔ Bakılamadı: Gemini ile birlikte adım adım denetim ve kontrol
Test çıktıları ve kod farkında Gemini ile ortak ilerleme sürecini doğrulayan somut bir kayıt yok.

## Görüntüler
- **yeni_motor_taze_kopek** (1/10): Yüksek ayar: tam felaket. Ayakta duran beyaz labrador yerine 0°-135° arası biçimsiz beyaz yığın, 180°-270° arası yerde yatan koyu kahverengi yüzlü erimiş yavru köpek çıktı.
- **yeni_motor_heli6** (1/10): Yüksek ayar: tam kaos. 90°-315° açılarda çift kabinli, erimiş, kırık pervaneli ve birbirine karışmış helikopter enkazı oluştu.
- **taze_at** (1/10): Hızlı ayar: at üstünde asker çizimi 90°/270° açıda kağıt gibi ince düz levha oldu ve dört ayaklı hayvan (Otlama, Kükreme) sanıldı.
- **yeni_motor_aslan6** (2/10): Yüksek ayar: yüz yana doğru ördek gagası gibi uzamış (0°, 90°, 270°, 315°), ön bacaklar 45°'de birbirine yapışmış, arka yüz bulanık. Arka sağ bacak fotoğrafta yok.
- **yeni_motor_c_kapi2** (2/10): Yüksek ayar: yeni motor kanatKur'u devre dışı bıraktığı için düz kapı yerine içi boş, üstü açık, kalın erimiş taş kutu çıktı (90°-270°).
- **yeni_motor_insan4** (2/10): Yüksek ayar: kollar gövdeye, bacaklar birbirine mumya gibi yapışmış; kafasındaki metal halka 90°-315° açıda arkaya kıvrık bükük boynuza dönüşmüş.
- **taze_dinozor** (2/10): Hızlı ayar: yalnızca baş ve boyun olan dinozor portresi balık sanılıp Yüzme/Hızlı yüzme hareketleri aldı; boyun kökü kuyruk gibi şişmiş, burun 45°/90° yumru.
- **taze_ucak** (2/10): Hızlı ayar: küçük pervaneli uçak savaş uçağı sanıldı; kanatlar ve gövde ezilmiş, tekerlekler erimiş, altta askı ipleri diken gibi sarkıyor.
- **aslan6** (3/10): Hızlı ayar: 0° yüzü fotoğrafa benziyor ama 90° ve 270°'de kağıt kadar yassı, 180° arka yüzü tamamen düz boş levha. Arka sağ bacak fotoğrafta yok.
- **taze_kopek** (3/10): Hızlı ayar: fotoğraftaki karın altı beyaz boşluk 0° ve 180° açıda gövdeden sarkan 5. bacak/diken olmuş, arka bacaklar 270°'de bozuk.
- **kopek3** (3/10): Hızlı ayar: baş kalıcı yana dönük, 135°'de yüz tamamen silik bulanık leke, 90°'de dil yana kaymış; Godot oyun ekranında da (z_godot_oyna_bolumu) yüzsüz görünüyor.
- **fincan** (3/10): Hızlı ayar: fincan ezilip yassılaşmış, kulp kaybolmuş, kaşık erimiş ve bütün tabak 45°-270° açılarda yana devrik duruyor.
- **c_telefon1** (3/10): Hızlı ayar: fotoğrafta solda duran ayrı ahize tamamen kaybolmuş, ağızlık düz leke olmuş, gövde düz karanlık tuğla.
- **yeni_motor_kopek3** (4/10): Yüksek ayar: baş kalıcı sağa/yana dönük; 90° burun erimiş, 135° ve 180° görünmeyen yüz tarafı tamamen boş bulanık kahverengi leke.
- **yeni_motor_fincan** (4/10): Yüksek ayar: fincan dik duruyor ama kaşık kopup tabağın altından sarkan beyaz/kahverengi dokunaçlara dönüşmüş (45°-270°), fincan yanı lekeli.
- **yeni_motor_c_firin1** (4/10): Yüksek ayar (hızlıya düşmüş): 90°/270° profil yamuk ve alt kenar ezik, arka yüz (135°-225°) koyu buruşuk yorgan gibi tümsekli, tuş yazıları bulanık.
- **c_firin1** (4/10): Hızlı ayar: yamuk yan profil ve koyu buruşuk arka yüz, ön panel yazıları bulanık.
- **yeni_motor_c_telefon1** (4/10): Yüksek ayar: ahize ayrı korunmuş ama 180° arka yüz kapkara boş küp, 90°/270° yan profil üçgen kama gibi, ağızlık ince sapta garip duruyor.
- **yeni_motor_c_lamba1** (5/10): Yüksek ayar: üst halka ve alt kubbe kenarında yanlara çıkan sivri yatay çıkıntılar/dikenler var (45°-315°), arka cam oymaları bulanık.
- **yeni_motor_c_tac2** (5/10): Yüksek ayar: haç korunmuş ama fotoğraftaki artık zincirden 135°-315° açılarda havaya uzanan tel ve kubbede yana yapışık kırmızı top oluşmuş.
- **yeni_motor_minibus5** (5/10): Yüksek ayar: arka plaka okunaklı ama ön yüz (90°-180°) far/cam yerine bulanık dikey gümüş çizgilerden ibaret. Ön teker fotoğrafta yok.
- **minibus5** (5/10): Hızlı ayar: ön yüz (90°-180°) bulanık dikey çizgiler halinde uydurulmuş, far ve cam yok. Ön teker fotoğrafta yok.
- **yeni_motor_rex4** (5/10): Yüksek ayar: 0° güzel ama görünmeyen yüz (135°-225°) göz/diş/çizgi olmadan düz karanlık çamur; kuyruk ucunda pembe artık var.
- **yeni_motor_trex35** (5/10): Yüksek ayar: görünmeyen taraf (135°-225°) göz/diş/desen olmadan düz bulanık çamur. Alt bacak uçları fotoğrafta yok.
- **yeni_motor_c_dolap2** (6/10): Yüksek ayar (hızlıya düşmüş): ön yüz net ama yan yüzeylerde (90°-270°) ön süslemeden sünmüş ahşap lekeler var, arka karanlık.
- **c_dolap2** (6/10): Hızlı ayar: ön yüz güzel; 2_kapaklari_acik_c_dolap2'de kapak açılınca iç kısım oyuk değil düz ahşap kopyası, yanlar lekeli.
- **yeni_motor_c_gramofon1** (6/10): Yüksek ayar: boru şekli iyi ama kol (krank) tamamen kayıp, 90°-270° arası kol tabanında beyaz erimiş topak var, pirinç parlaklığı mat.
- **c_gramofon1** (6/10): Hızlı ayar: krank kolu kayıp, boru içi mat/düz ama yeni_motor'daki beyaz erimiş topak yok.
- **c_canta1** (6/10): Hızlı ayar: 90°/270° açıda profil üçgen kama gibi, askı dipleri sivri dikenli ve pürüzlü.
- **c_tac2** (6/10): Hızlı ayar (tornaKur): doku temiz ama tepedeki altın haç ezilip yok olmuş; taç kapalı mücevher kutusu gibi görünüyor.
- **heli6** (6/10): Hızlı ayar: yeni_motor'a göre çok daha iyi tek gövde; pervaneler kaba/eğik, arka tarafta yazı bozuk.
- **insan4** (6/10): Hızlı ayar: uzuvlar ayrı ve hareketli; ancak baştaki halka sivri soğan antene dönüşmüş, yan profil dizleri hafif ters.
- **ucak3** (6/10): Hızlı ayar: uçak silüeti düzgün ama görünmeyen taraftaki (180°/225°) UNITED yazısı bulanık mavi leke, kanatlar 90°/270° hafif eğik.
- **yeni_motor_otobus4** (7/10): Yüksek ayar: görsel çok iyi ve net, arka koyu; ANCAK teker: 0 tespit edildiği için sürüşte tekerlekler hiç dönmüyor.
- **otobus4** (7/10): Hızlı ayar: görsel net, arka koyu; teker: 0 uyarısı çıkıyor ve tekerlekler dönmüyor.
- **yeni_motor_ucak3** (7/10): Yüksek ayar: gövde ve kanatlar çok simetrik; 135°-225° görünmeyen tarafta UNITED yazısı bulanık mavi leke, iniş takımları kısmen erimiş.
- **golfA** (7/10): Hızlı ayar: biçim ve 4 teker temiz, arka stoplar okunaklı; tavan ve ızgara dokusu hafif lekeli.
- **rex4** (7/10): Hızlı ayar: ayna sayesinde görünmeyen yüzde de diş/göz/desen sağlam; kuyruk ucundaki pembe artık duruyor.
- **trex35** (7/10): Hızlı ayar: ayna sayesinde iki yan da detaylı ve canlı; alt bacaklar fotoğrafta yok.
- **c_dolap1** (7/10): Hızlı ayar: 4 çekmece doğru bulunuyor ve açılıyor (2_kapaklari_acik_c_dolap1); üst orta çekmecede kulp yok ve yanlarda önden sızan leke izleri var.
- **yeni_motor_c_canta1** (8/10): Yüksek ayar: doku ve biçim temiz; 90°/270° açıda sapların üst kavisi hafif kalın/dalgalı ve taban koyu gölgeli.
- **yeni_motor_c_koltuk1** (8/10): Yüksek ayar: 4 ayak ve oyma sırt tüm açılarda temiz ayrı; arka ahşap hafif koyu, sağ kolçak ucu çok hafif eğri.
- **c_koltuk1** (8/10): Hızlı ayar: 4 ayak, kolçak ve oyma sırt düzgün; arka ahşap tonu fotoğrafa yakın.
- **c_kapi2** (8/10): Hızlı ayar (kanatKur): çerçevesiyle açılıp kapanan temiz kapı; yalnız arka yüz ön yüzün birebir kopyası.
- **c_lamba1** (8/10): Hızlı ayar (tornaKur): pürüzsüz ve parlak cam/oyma doku; altıgen yerine yuvarlak silindir oldu ve üst halka dolu topuz.
- **yeni_motor_golfA** (8/10): Yüksek ayar: 4 teker, far, stop ve genel gövde çok temiz; ön/arka cam hafif buzlu beyaz.
- **yeni_motor_kamyon2** (8/10): Yüksek ayar: 6 teker, kırmızı kabin ve okunaklı MTC yazısı temiz; arka dorse kapıları (225°/270°) koyu ve bulanık.
- **kamyon2** (8/10): Hızlı ayar: 6 teker ve iki yanda düz okunaklı MTC yazısı iyi; arka kapı koyu ve bulanık.
- **c_araba2** (8/10): Hızlı ayar: 4 teker ve arka plaka/stoplar düzgün; ön cam ve far çevresi hafif bulanık.

## Ek bulgular
- **yuksek:** Yüksek motorda kanatKur ve tornaKur devre dışı bırakılıyor (kaynak/src/yerel3b.js: 'if(!ym&&...)' koşulu yüzünden yüksek ayarda kapı (yeni_motor_c_kapi2), lamba (yeni_motor_c_lamba1) ve taç (yeni_motor_c_tac2) çok daha kötü sonuç verdi; Hızlı ayardaki kanatKur ve tornaKur çok daha temizdi.)
- **yuksek:** Kapı ve Dolap ilk açılışında sahne tamamen boş görünüyor (1_cansiz_ve_hazir_2 levhasının 1. (Kapı) ve 3. (Dolap) karelerinde model ekranda hiç yok, yalnız Vitrin dönüşü veya parça arama çalıştıktan sonra görünüyor.)
- **yuksek:** Bildiğimiz testte 404 ağ hataları ve çift Three.js uyarısı var (1b_yeni_motor.txt ve 5b_yuruyus_ve_fil_testi.txt çıktılarında tekrarlanan '[k] Failed to load resource: 404 (Not Found)' satırları; 9b_collada_glb_geri_acma_ek_ayarlar.txt içinde 'THREE.WARNING: Multiple instances of Three.js being imported.')
- **orta:** Yüksek ayarda dolap ve fırın aslında hızlı motora düşüyor (1b_yeni_motor.txt ve kaynak/src/yerel3b.js (kutuya=ym&&(tn?.tur==='kapili'||...)): c_dolap2 ve c_firin1 aynı değerlerle eski kutu motora düştü; kullanıcı Yüksek seçtiğini sanıyor ama aynı çıktı geliyor.)
- **orta:** Bildirim balonları hareket listesinin üzerine biniyor (1_cansiz_ve_hazir_2 (4 parça bulundu, 1 parça bulundu) ve 3_her_tur_kutuphane_0/1 levhalarında beyaz bildirim balonları liste satırlarını kapatıyor.)
- **orta:** Otobüste 0 tekerlek algılanıyor, dönme yok (1_tanima_ve_hareket.txt ve 1b_yeni_motor.txt (otobus4: teker:0, kemik:1); ekranda 'Tekerlekler bu fotoğrafta ayırt edilemedi' uyarısı.)
- **orta:** Hazır bazı eşyalar ve ağaçlar aşırı karanlık veya cılız (5_durus_04 (Viktorya sokak lambası kapkara görünmez, T-Rex iskeleti aşırı koyu, Ada/Köknar/Çam ağaçları yapraksız cılız), 5_durus_07 (Kupa bardak kapkara), 5_durus_08 (Mızrak/Savaş çekici/Sokak lambası çok karanlık).)
- **dusuk:** Oyun denemelerinde renk/fizik ufak uyumsuzlukları (6_nesne_denemesi_1 (Mor spor ayakkabı pembe renkli ve adım sonunda havada; El arabası yükü adım 1'de yüksekte duruyor), 6_nesne_denemesi_3 (Bovling topu havada beyaz blok lobutların içine giriyor), 4_oyun_kontrolleri_2 (Pervazlı oda kapısı kamerası son karede kapıdan uzaklaştı).)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.