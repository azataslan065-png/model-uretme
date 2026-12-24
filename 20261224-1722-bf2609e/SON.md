# Gemini denetim raporu
24.12.2026 17:22 · sürüm `bf2609e` · gemini-helium

**5 geçti, 8 kaldı, 2 bakılamadı**

GENEL KARAR: KALDI. En kötü 10 model: 1) taze_dinozor (erimış halka/kaos), 2) taze_tank (metal parça çizme sanıldı, ince levha), 3) fincan (yatık, kulp/kaşık erimiş, kahve taşıyor), 4) minibus5 (ön teker yok, ön pencereler diş gibi uzamış), 5) c_tac2 (haç kayıp, kapalı kutu), 6) Satranç takımı (oyunda Kaldır/bırak 90° dikey çeviriyor), 7) c_telefon1 (ahize kayıp, arka kömür), 8) Kaplan (dörtnala arka bacak/karın yırtılıyor), 9) heli6 (pervane kırık, iniş takımı yok), 10) taze_caydanlik (DIESEL PROPANE yazısı arkada tekrarlı ve yanlara sızmış). Olumlu yanlar: Fırlat düğmesi kaldırılmış, Mixamo/hız/indirme seçenekleri ve 577 hazır model çalışıyor, aslan6 da çift yüz sorunu çözülmüş, kamyon2 yazıları iki yanda düzgün, taze_koltuk çok temiz. Ancak fotoğraf kalite sorunları, donuk kuş/dinozor yürümeleri, Kaplan yırtılması, Fil bilek yamulması, Dambıl ve heykel yön kusurları, oyun denemesi hataları (Hamburger, Dart, Kupa, Bovling, Satranç) ve tost çakışması nedeniyle sürüm geçemez.

## Şartlar
### ❌ Kaldı: 1. Yön (duruşta gövde, boyun, baş, kuyruk düz çizgide ve ileri bakar)
5_durus_00 levhasında Dişi aslan kuyruğu yana kıvrık, Tilki kuyruğu sağa/sola eğik, koyu T-Rex ve Öfkeli boğa üstten hafif bükük; 5_durus_04 levhasında Fok heykeli kıvrık, Mermer büst başı ~27° yana dönük, Peçeli baykuş heykeli ~45° çapraz duruyor.

**Düzeltme:** Duruş yön düzeltmesi sadece hayvanın ilk açısını değil, kuyruk/baş eğriliğini ve heykel eksenlerini de denetlemeli; eğik hazır modeller düzeltilmeli veya çıkarılmalı.

### ❌ Kaldı: 2. Yan duran nesne (araç, sandalye, ayakkabı, kutu eksene paralel durur)
5_durus_06 ve 5c_durus_ve_yon_olcumu.txt içinde Dambıl üstten bakışta -45° çapraz duruyor; fincan tüm açılarda (45°-270°) belirgin yatık; c_firin1 yan açılarda (90°, 270°) eğik kama biçiminde. Diğer araç/dolap/sandalyelerin çoğu eksene paralel.

**Düzeltme:** Dambıl gibi eğik hazır modeller Y ekseninde 45° düzeltilmeli; fincan için taban/ağız düzlemi yataylama ve mikrodalga için yan duvar dikleştirme güçlendirilmeli.

### ❌ Kaldı: 3. Bütünlük (eksik, fazladan, kopuk, karışmış parça ve tek modelde iki nesne)
Fotoğraftan: aslan6 (arka sağ bacak ve kuyruk eksik), c_telefon1 (ahize kayıp), c_gramofon1 (kurma kolu kayıp), minibus5 (ön tekerler eksik), rex4 (kaide ve pembe artık yapışık), trex35 (ayaklar kesik), insan4 (kafada anten gibi artık), heli6 (kırık pervane, iniş takımı yok), taze_dinozor (gövde-kafa-bacak erimiş halka), taze_koltuk (alt çıta kopuk), c_canta1 (kulpta sivri çıkıntı), c_lamba1 (askı halkası erimiş), c_tac2 (haç kayıp, kapalı kutu). Hazır: Yol bariyeri ve koniler (5_durus_04), Konserve ve süt (5_durus_05), Çay takımı (5_durus_09), Süslü hançer ve kını (5_durus_08) çoklu nesne içeriyor.

**Düzeltme:** Torna sadece kapalı dönel cisimlere (taç ve fener hariç) uygulanmalı; maske onarımı ahize gibi ana parçaları silmemeli; çoklu set içeren hazır modeller ayrıştırılmalı veya set diye etiketlenmeli.

### ❌ Kaldı: 4. Hareket (gövdeye girme yok, donuk hareket yok, ad ile hareket uyumlu)
5_kosan_ve_kucuk_canlilar levhasında Kaplan Dörtnala %0-%75 karelerinde arka bacaklar ve karın ağır yırtılıyor/katlanıyor, Jaguar Dörtnala %75 te bacaklar gövdeye gömülüyor; Tavuk Yürüme, Yeşilbaş ördek Yürüme ve Kükreyen T-Rex Yürüme %0-%75 kareleri neredeyse tamamen donuk. 5_yuruyen_canlilar da Zürafa adımları çok küçük ve sert.

**Düzeltme:** Kaplan ve Jaguar arka bacak/kalça deri ağırlıkları yeniden bağlanmalı; kuş ve dinozor yürüme kliplerinde bacak eklem açıları gözle görülür hâle getirilmeli.

### ❌ Kaldı: 5. Oyun denemesi (her nesne kendi işini yapar, ilgisiz düğme ve Fırlat yok)
Hiçbir test levhasında (4_oyun_kontrolleri_*, 5_fil_ve_kaplumbaga_oyunda, 6_nesne_denemesi_*, z_godot_oyna_bolumu) Fırlat düğmesi yok (olumlu). Fakat 6_nesne_denemesi_2 de Satranç takımı Kaldır/bırak basılınca 90° dikey duvara dönüyor ve Hamburger Isır düğmesi hiçbir değişim göstermiyor; 6_nesne_denemesi_3 te Dart tahtası Ok at ta ok görünmüyor, Çalar saat Alarm tepkisiz, Karpuz zar yere gömülü, Bovling topu üzerinde ilgisiz Zıplat/Şut düğmeleri var; 6_nesne_denemesi_0 da Kupa bardak eğilince sıvı akmıyor; 6_nesne_denemesi_1 de Dürbün tek yuvarlak delik gibi ve Mor spor ayakkabı iki ayağı birlikte kaldırıyor; 4_oyun_kontrolleri_2 de ördek blokların üstünde duruyor, 4_oyun_kontrolleri_0 da lokomotif 0 km/h.

**Düzeltme:** Satranç Kaldır/bırak dönüş ekseni düzeltilmeli; Hamburger ısırık, Dart okları, Kupa dökülme ve Saat titreşimi görünür yapılmalı; Bovling topundan Zıplat/Şut kaldırılıp yuvarlama odaklı yapılmalı.

### ✅ Geçti: 6. 5c_durus_ve_yon_olcumu.txt içindeki her ŞÜPHELİ satırı levhada doğrula
75 şüpheli satırın tamamı 5_durus_04..09 levhalarında kontrol edildi. Gerçek kusur/çoklu parça (10 adet): Fok heykeli (DOĞRU, kıvrık), Kedi heykeli (DOĞRU, kuyruk/gövde asimetrik), Mermer büst (DOĞRU, baş ~27° dönük), Peçeli baykuş heykeli (DOĞRU, ~45° çapraz), Özgürlük Heykeli (DOĞRU, kol/meşale asimetrisinden ~48°), Dambıl (DOĞRU, -45° çapraz), Konserve ve süt (DOĞRU, 3 ayrı nesne), Çay takımı (DOĞRU, dağınık fincan/çaydanlık), Süslü hançer ve kını (KISMEN DOĞRU, 2 ayrı parça ama düz duruyor), Yemek masası takımı (KISMEN DOĞRU, masa+sandalye seti ama düz hizalı). Yanlış alarm (65 adet, levhada düz/bütün, yalnız alt ağ veya en-boy yüzünden işaretli): Kobra heykeli, Doğum günü pastası, Ahşap hoparlör, Ahşap kova, Ahşap kuyruklu piyano, Ahşap masa, Ahşap merdiven, Ahşap radyo, Ahşap çekiç, Ansiklopedi takımı, Antika meç, Arp, Balta, Basketbol potası, Beyzbol sopası, Boru lamba, Dart tahtası, Deri bar taburesi, Deri evrak çantası, Desenli koltuk, Döküm soba, Dürbün, El feneri, El radyosu, Eski mikrofon, Güvenlik kamerası, Kaykay, Kurbağacık anahtarı, Kırmızı ekmek kızartma makinesi, Lastik çizme, Mavi ofis koltuğu, Mektuplu şişe, Metal çalışma masası, Mikrodalga fırın, Moka demliği, Mızrak, Ocak, Ofis yazıcısı, Okul sırası, Park bankı, Pirinç masa lambası, Pirinç vazo, Satranç takımı, Savaş çekici, Silindir şapka, Siyah kuyruklu piyano, Sokak lambası, Su şişesi, Süslü gürz, Süslü çerçeve, Tahta oyuncak tren, Teyp, Ukulele, Yangın musluğu, Yatık şarap fıçısı, Yeşil berjer, Yuvarlak metal gözlük, Yuvarlak yemek masası, Çekmeceli ofis masası, Çekmeceli çalışma masası, Çiçekli taç, Çiçekli vazo, Çöp kutusu, Ödül kupası, Şömine saati.

### ✅ Geçti: 1. Görev: Hareket kütüphanesi ve Mixamo dosya yükleme
0_ekranlar_1 de Kütüphane (403) ve Mixamo dosyanı yükle (FBX, DAE, GLB, BVH, ZIP) görünüyor; 5_cubuk_hareket_ayari_indirme_secenekleri.txt te kütüphaneden ekleme ve T duruşlu FBX yükleme geçti; 9c ve 3_her_tur_kutuphane_0/1 canlı/cansız türlerde çalışıyor.

### ❌ Kaldı: 2. Görev: Fotoğraftan modelde kafa, yüz ve şekil kalitesi
aslan6 arkada çift yüz sorununu gidermiş (olumlu), ancak kopek3 (45°/90° yüz ve dil bozuk, aşırı yassı), taze_dinozor (erimış kaos), taze_tank (çizme sanıldı), taze_caydanlik (DIESEL PROPANE yazısı arkada tekrarlı ve yanlara sızmış), fincan, c_tac2, c_lamba1 ve minibus5 ciddi biçim/doku kusurları taşıyor.

**Düzeltme:** Canlı profil/ön oranları genişletilmeli, kutu benzeri eşyalarda yazı yan/arka yüze sızdırılmamalı, torna ve tanıma eşikleri sıkılaştırılmalı.

### ✅ Geçti: 3. Görev: Arayüz tasarımı (açılır kapanır menü, kazara ayar bozulmaması)
0_ekranlar_0/1/2 de açılır kapanır bölümler ve -/+ düğmeleri mevcut; 5_cubuk_hareket_ayari_indirme_secenekleri.txt te dikey ve çapraz kaydırma, dokunma sıçraması, geri/ileri al ve sıfırlama testleri geçti.

### ✅ Geçti: 4. Görev: Hız ayarı ve Mixamo indirme seçenekleri
0_ekranlar_1 de hız ayarı, 0_ekranlar_2 de Skin, FPS, Keyframe Reduction görünüyor; 5_cubuk_hareket_ayari_indirme_secenekleri.txt te hız 2x, ayna+yerinde, kol açıklığı, kırpma, görünümsüz/60fps/azaltma boyut farkları ve T duruşlu FBX dışa aktarma geçti; 9b de Collada/GLB geri açma sapması 0.00000.

### ✅ Geçti: 6. Görev: Her nesne için daha fazla hazır ve detaylı model
1_cansiz_ve_hazir_0 ve 5_durus_00..09 levhalarında canlı ve cansız 577 hazır model mevcut.

### ❌ Kaldı: AZAT 24.12 03:08: Türlere özel yürüyüş, hız, davranış, duruş
kaynak/src/turler.js eklendi ve Fil zıplamıyor, Deve rahvan adımlıyor; ancak 5_kosan_ve_kucuk_canlilar da Tavuk, Yeşilbaş ördek ve Kükreyen T-Rex yürüme hareketi donuk, Kaplan dörtnala bozuk, 5_yuruyen_canlilar da Zürafa adımları çok sert.

**Düzeltme:** Donuk kalan kuş/dinozor klipleri ve yırtılan kedigil dörtnala klipleri gerçek karelerle doğrulanarak düzeltilmeli.

### ❌ Kaldı: AZAT 24.12 03:31: Fil arka bacak hareketi, ön sağ ayak yırtılması ve tüm modeller
5_yuruyen_canlilar da Fil arka bacakları artık hareket ediyor ve Fil zıplamıyor; ancak 5_fil_ve_kaplumbaga_oyunda adım 1 sonu karesinde arka sağ ayak bileği yamuk/kanca gibi bükülüyor, 5_yuruyen_canlilar 45° karelerinde ön sağ diz sıkışmış görünüyor ve Kaplan dörtnala ağır yırtılıyor.

**Düzeltme:** Fil ayak bileği ve ön sağ diz ağırlıkları yumuşatılmalı; Kaplan/Jaguar arka bacak eklem ve deri ağırlıkları gözden geçirilmeli.

### ❔ Bakılamadı: AZAT 24.12 14:46: Sola bakan canlı hep sola bakıyor sorunu
Test edilen aslan6, kopek3, rex4, trex35 ve taze_dinozor içinde sola bakan sağlam bir hayvan fotoğrafı yok; yalnız bakış düzeltme kodu ve karışık yönlü levhalar mevcut olduğundan bu iddia tek başına kanıtlanamadı.

**Düzeltme:** Sonraki teste yalnızca sola bakan ve 3/4 açılı yeni (taze_) canlı fotoğrafları eklenmeli.

### ❔ Bakılamadı: Hesap/sınır yok, ücretsiz, dış servis yok, köke yalnız AZAT onayıyla
Verilen test çıktıları ve kesik kod farkında ağ/servis taraması veya köke birleştirme onay kaydı yer almıyor.

## Görüntüler
- **taze_dinozor** (1/10): Gövde, kafa, bacak ve av birbirine eriyip halka/kaos olmuş; 270° de kuyruk yana kıvrık.
- **taze_tank** (1/10): Metal parça yanlışlıkla çizme sanılmış; delikli, yamuk ince bir levha.
- **c_tac2** (2/10): Açık taç ve tepedeki haç kaybolmuş; ortasında dikiş izi olan kapalı kutuya dönmüş.
- **fincan** (2/10): Tüm açılarda eğik/yatık; kulp ve kaşık eriyip yapışmış, kahve 180°/225° de taşıyor.
- **minibus5** (2/10): Ön tekerlekler yok, alt kısım kesik/havada; ön yüzde pencereler diş gibi aşağı uzamış.
- **6_nesne_denemesi_2** (3/10): Satranç takımı Kaldır/bırak basınca 90° dikey duvara dönüyor; Hamburger Isır hiçbir değişim yapmıyor; Aloe vera su damlaları zor seçiliyor.
- **6_nesne_denemesi_3** (3/10): Dart tahtası Ok at ta ok görünmüyor; Çalar saat Alarm tepkisiz; Karpuz zar yere gömülü; Bovling topunda ilgisiz Zıplat/Şut düğmeleri var.
- **c_telefon1** (3/10): Fotoğraftaki ahize tamamen kayıp; yan/arka kapkara kömür blok, üst ziller ve ağızlık ezilmiş.
- **heli6** (3/10): Ana pervane kırık/eğri, iniş takımları eksik/erimiş, 90°/270° gövde bozuk.
- **5_kosan_ve_kucuk_canlilar** (4/10): Kaplan Dörtnala ağır yırtılıyor/katlanıyor; Jaguar %75 sıkışıyor; Tavuk, Ördek ve Kükreyen T-Rex yürüme kareleri donuk.
- **rex4** (4/10): Dikdörtgen kaide ayağa yapışık, kuyruk ucunda pembe artık duruyor, bir ayak havada.
- **taze_caydanlik** (4/10): Gerçek fotoğraf DIESEL PROPANE kulübesi; yazı arkada tekrarlı ve yan duvarlara sızıp uzamış.
- **trex35** (4/10): Ayaklar kesik/havada, kuyruk aşırı kısa, kollar erimiş, baş gövdeye göre dev.
- **5_fil_ve_kaplumbaga_oyunda** (5/10): Fil adım 1 sonu karesinde arka sağ ayak bileği yamulmuş/kanca gibi bükülmüş; Kaplumbağa bacak adımları çok kısıtlı.
- **aslan6** (5/10): Arkada çift yüz yok (olumlu); ancak arka sağ bacak ve kuyruk eksik, 90°/270° profil kağıt gibi ince.
- **c_canta1** (5/10): Kulplar dalgalı ve bağlantı yerlerinde sivri çıkıntılar var; 90°/270° profil üçgen kama.
- **c_firin1** (5/10): 90°/270° yan duvarlar eğik kama gibi; arka yüz kapkara, dalgalı ve lekeli.
- **c_lamba1** (5/10): Köşeli fener torna ile yuvarlak şişeye dönmüş; tepedeki askı halkası erimiş.
- **insan4** (5/10): Baş üstündeki artık anten gibi modellenmiş; 90°/270° profil çok yassı, beklemede kollar dalgalı.
- **kopek3** (5/10): 45°/90° de yüz ve pembe dil yana yamulmuş; gövde aşırı dar, önden bacaklar yapışık gibi.
- **5_durus_00** (6/10): Dişi aslan ve Tilki kuyrukları eğik; Cehennem kurdu, Öfkeli boğa, T-Rex aşırı karanlık ve hafif kıvrık.
- **5_durus_04** (6/10): Fok heykeli, Mermer büst, Peçeli baykuş ve Özgürlük Heykeli eğik/asimetrik; Yol bariyeri çoklu nesne; sokak lambası ve çam/köknar aşırı silik.
- **5_durus_06** (6/10): Dambıl üstten bakışta -45° çapraz duruyor; Dijital kol saati yandan çizgi kadar ince.
- **5_yuruyen_canlilar** (6/10): Fil arka bacakları çalışıyor ancak 45° ön sağ diz sıkışık; Zürafa adımları çok küçük ve sert; Deve iyi.
- **6_nesne_denemesi_0** (6/10): Futbol/Lamba/Gitar çalışıyor (lambada görünür alev yok); Kılıç aşırı ince/silik; Kupa bardak eğilince sıvı dökülmüyor.
- **6_nesne_denemesi_1** (6/10): Koltuk ve Şapka iyi; Ayakkabı iki tek birlikte kalkıyor; Dürbün çift değil tek yuvarlak delik gibi.
- **c_gramofon1** (6/10): Boru formu iyi; fotoğraftaki kurma kolu tamamen kayıp, boru arkası mat/koyu.
- **otobus4** (6/10): Gövde temiz; tekerlekler algılanamadı (teker:0), arka yüz karanlık.
- **ucak3** (6/10): 180°/225° de UNITED yazısı ters/bulanık; 270° de kanatlar ve tekerlekler eğri.
- **1_cansiz_ve_hazir_2** (7/10): Tost mesajları (Kapı olarak kuruldu, 4 parça bulundu) Oyunda dene düğmesini kapatıyor.
- **3_her_tur_kutuphane_0** (7/10): Tost kutuları Hareket başlığını ve Oyunda dene düğmesini kapatıyor; Köknar ağacı çok cılız.
- **3_her_tur_kutuphane_1** (7/10): Tost kutuları başlık/düğmeyi kapatıyor; kedi heykeli ve muz için Havada süzülme eklenmiş.
- **4_oyun_kontrolleri_0** (7/10): Araba, motosiklet ve ekskavatör iyi; Buharlı lokomotif güç verildiği hâlde 0 km/h görünüyor.
- **4_oyun_kontrolleri_1** (7/10): Uçak, helikopter ve köpekbalığı iyi; Viking teknesinde hız birimi km/s (tutarsız).
- **4_oyun_kontrolleri_2** (7/10): Adam ve köpek iyi; Yeşilbaş ördek Uç/kon anında renkli blokların üstüne oturuyor, kapı sağ karede kadraj dışı.
- **5_durus_05** (7/10): Konserve ve süt tek modelde çoklu ayrı nesne; çoğu eşya ve yiyecek düz.
- **5_durus_09** (7/10): Çay takımı tek modelde dağınık çoklu parça; kalanlar eksene paralel.
- **c_araba2** (7/10): Genel biçim iyi; plaka bulanık, görünmeyen ön yüz çizimli/yamalı ve ön sol tekerlek ezik.
- **c_dolap1** (7/10): Ön yüz temiz; yanlarda erimiş kulp lekeleri ve arkada bulanık horoz izi var.
- **c_dolap2** (7/10): Ön yüz çok iyi; yanlar bulanık ve üst kısımda yumrular var, arka karanlık.
- **c_kapi2** (7/10): Düz kanat ve pervaz düzgün açılıyor; ancak kapı kolu/rölyef yok ve kemer kenarı köşeli.
- **0_ekranlar_2** (8/10): Aktarma ve ışık menüsü temiz; sağda siyah boş alan var (test kırpması).
- **1_cansiz_ve_hazir_0** (8/10): 577 hazır model ve taç/dolap düzenleme iyi görünüyor.
- **1_cansiz_ve_hazir_1** (8/10): Dolap, araba, kaplan hareketleri temiz çalışıyor.
- **2_kapaklari_acik_c_dolap1** (8/10): 4 çekmece düzgün açılıyor; yan yüzde erimiş kulp izi kalmış.
- **2_kapaklari_acik_c_dolap2** (8/10): Kapak düzgün açılıyor; üst pervaz kenarında hafif çakışma var.
- **5_durus_01** (8/10): Araçlar ve insanlar çoğunlukla düz; Pizza kamyoneti tepesinde asimetrik dilim, Goblin sopası yana taşıyor.
- **5_durus_03** (8/10): Kapı, pencere ve yapılar eksene paralel ve temiz.
- **5_durus_07** (8/10): Modellerin çoğu eksene paralel ve düzgün; Kupa bardak çok koyu.
- **5_durus_08** (8/10): Hançer ve kını 2 ayrı parça (düz); Sokak lambası çok karanlık ve ince.
- **c_koltuk1** (8/10): Tüm açılardan bacaklar ve gövde bütün; sırtlık kenarları hafif dalgalı.
- **golfA** (8/10): Biçim ve profil başarılı; ön cam süt gibi puslu, arka farlar boyalı.
- **kamyon2** (8/10): MTC plus yazısı iki yanda da düzgün okunuyor; arka kapı koyu ve bulanık.
- **taze_koltuk** (8/10): Geometri ve 8 yön gayet iyi; ön alt süs çıtası hafif kopuk/asimetrik.
- **z_godot_oyna_bolumu** (8/10): Araba ve köpek Godot oynama sahnesi temiz; Fırlat düğmesi yok.
- **0_ekranlar_0** (9/10): Temiz ve düzenli; alt sekme geçişleri okunaklı.
- **0_ekranlar_1** (9/10): Açılır kapanır hareket ayarları ve kütüphane düzenli.
- **5_durus_02** (9/10): Tank, uçak, gemi, dolap ve kapılar eksene paralel ve düzenli.

## Ek bulgular
- **yuksek:** Tost bildirimleri Hareket başlığını ve Oyunda dene düğmesini kapatıyor. (1_cansiz_ve_hazir_2, 3_her_tur_kutuphane_0 ve 3_her_tur_kutuphane_1 ekran görüntülerinde beyaz tost kutusu üst orta düğmenin üstüne biniyor.)
- **yuksek:** Test çıktılarında 404 kaynak hatası ve çoklu Three.js uyarısı var. (5b_yuruyus_ve_fil_testi.txt satır 1: 404 (Not Found); 9b_collada_glb_geri_acma_ek_ayarlar.txt: Multiple instances of Three.js being imported.)
- **orta:** Taze test dosya adları içerikle uyuşmuyor ve taze_tank yanlış etiketlendi. (taze_caydanlik gerçekte DIESEL PROPANE kulübesi; taze_tank gerçekte metal parça ama 1_tanima_ve_hareket.txt te çizme olarak etiketlenmiş.)
- **orta:** Bazı araç fotoğraflarında tekerlek algılama eksik veya sıfır. (1_tanima_ve_hareket.txt: otobus4 teker:0 (ayırt edilemedi), minibus5 teker:2.)
- **orta:** Gemi hız birimi diğer araçlarla tutarsız ve yanlış. (4_oyun_kontrolleri_1 Viking teknesi km/s gösteriyor; araba, motosiklet ve uçak km/h kullanıyor.)
- **orta:** Bazı hazır modeller önizleme ve duruş levhalarında aşırı karanlık ya da çok seyrek. (5_durus_00 Cehennem kurdu/Öfkeli boğa/T-Rex, 5_durus_04 Viktorya sokak lambası/Köknar ağacı/Çam ağacı/Ada ağacı, 5_durus_07 Kupa bardak, 5_durus_08 Sokak lambası.)
- **dusuk:** Hazır Yangın söndürücü kaidesinde yabancı (Korece) yazı var; Gaz lambasında cam içi alev görünmüyor. (6_nesne_denemesi_2 Yangın söndürücü ve 6_nesne_denemesi_0 Gaz lambası.)
- **dusuk:** Kütüphane tür filtrelemesi yalnız özet sayılarla gösterilmiş, her türün tüm listesi sınanmamış. (9c_yazi_ve_kutuphane_hareketleri.txt içinde her türden tek örnek var; Kütüphane (403) filtre çıktısı yok.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.