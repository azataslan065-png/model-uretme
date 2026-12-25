# Gemini denetim raporu
25.12.2026 08:58 · sürüm `bec498e` · gemini-helium

**5 geçti, 7 kaldı, 0 bakılamadı**

En kötü 10 model: 1) fincan (Hızlı, 1/10) yan yatık/erimiş. 2) taze_tank (Hızlı, 1/10) gemi sanılmış, erimiş. 3) taze_gitar (Hızlı, 2/10) el insan sanılıp burkulmuş. 4) yeni_motor_aslan6 (Yüksek, 2/10) burun gaga/küp gibi fırlamış. 5) yeni_motor_minibus5 (Yüksek, 2/10) ön ve sol yüz simsiyah çürümüş. 6) yeni_motor_c_firin1/c_firin1 (3/10) yamuk ve arka yüz dalgalı lekeli. 7) yeni_motor_c_telefon1/c_telefon1 (3/10) arka yüz simsiyah+beyaz delik, ahize kayıp. 8) yeni_motor_insan4 (Yüksek, 3/10) kanca ibik, yüz silinmiş, kollar yapışık. 9) yeni_motor_fincan (Yüksek, 3/10) tabaktan kopuk kaşık artığı. 10) yeni_motor_trex35 (Yüksek, 3/10) sırtta koyu oyuk. Arayüz, çubuk koruması, hız/indirme ayarları, 577 hazır model ve 'Fırlat' düğmesinin kaldırılması geçti; ancak fotoğraf motorları, tür tanıma (taze_*), bazı oyun denemeleri (lokomotif, kapı, kılıç, el arabası, ayakkabı, dart) ve 5c şüpheli yön/çoklu parça kusurları kaldığı için genel sonuç KALDI.

## Şartlar
### ✅ Geçti: 1. Görev: Mixamo hareketleri ve kendi dosyasını yükleme
0_ekranlar_1 görüntüsünde 'Kütüphane (403)' ve 'Mixamo dosyanı yükle (FBX, DAE, GLB, BVH, ZIP)' var. 9c_yazi_ve_kutuphane_hareketleri.txt içinde 19 türde kütüphaneden ekleme geçti.

### ❌ Kaldı: 2. Görev: Görselden 3B üretim kalitesi (Yüksek ve Hızlı ayar)
yeni_motor_aslan6 burun küp/gaga gibi fırlamış; yeni_motor_minibus5 ön ve sol yüz simsiyah erimiş; yeni_motor_fincan tabaktan kopuk kaşık artığı; yeni_motor_insan4 yüz silinip kollar yapışmış, kanca ibik olmuş; yeni_motor_c_telefon1 arka simsiyah+beyaz delik, ahize kayıp; yeni_motor_trex35 180/225 derece sırtta koyu oyuk; fincan (Hızlı) yan yatık erimiş; taze_tank gemi, taze_gitar insan sanılmış; taze_caydanlik yazı her yüze kopyalanmış.

**Düzeltme:** Yüksek ve Hızlı motorlarda yüz/burun, boş arka yüz ve kopuk parça temizliğini iyileştir; el ve kesik tank gibi görsellerin tür tanımasını düzelt; kutu yüzeylerde yazının tüm yüzlere bulaşmasını engelle.

### ✅ Geçti: 3. Görev: Arayüz tasarımı, açılır kapanır menü, çubuk koruması
0_ekranlar_0, 0_ekranlar_1 ve 0_ekranlar_2 görüntülerinde açılır kapanır bölümler ve +/- düğmeleri var. 5_cubuk_hareket_ayari_indirme_secenekleri.txt içinde dikey kaydırma, çapraz hareket, dokununca sıçramama, geri/ileri al ve sayı yazma TAMAM.

### ✅ Geçti: 4. Görev: Hareket hız ayarı ve Mixamo indirme seçenekleri
0_ekranlar_1 içinde 1x hız çubuğu, 0_ekranlar_2 içinde Görünüm (Skin), FPS ve Keyframe Reduction var. 5_cubuk_hareket_ayari_indirme_secenekleri.txt ve 9b_collada_glb_geri_acma_ek_ayarlar.txt içinde 2x hız, kırpma, ayna, 24/60 kare, azaltma, T duruşlu FBX ve Collada/GLB geri açma TAMAM.

### ✅ Geçti: 5. Görev: Ek ayarlar ve iyileştirmeler
0_ekranlar_1 içinde kol açıklığı ve kırpma, 0_ekranlar_2 içinde yüzey/ışık menüsü ve karanlık/açık tema var. 9b_collada_glb_geri_acma_ek_ayarlar.txt içinde hareket birleştirme, poz sabitleme, PNG ve MP4 video TAMAM.

### ✅ Geçti: 6. Görev: Canlı ve cansız hazır detaylı modeller
1_cansiz_ve_hazir_0 içinde 577 hazır model görünüyor. 1_cansiz_ve_hazir_1 ve 1_cansiz_ve_hazir_2 içinde Kraliyet tacı, Gotik dolap, Turuncu kas arabası, Kaplan, kapı ve çekmeceli dolap mevcut. 5_durus_00..09 levhalarında canlı ve cansız modeller listelenmiş.

### ❌ Kaldı: Kural 1 - Yön (canlılarda düz çizgi ve ileri bakış)
yeni_motor_kopek3 270 derecede ve z_godot_oyna_bolumu oyun görünümünde köpek yürürken başı hâlâ yana bakıyor. 5_durus_00 içinde Dişi aslan kuyruğu hafif eğik, Kırmızı papağan başı yana dönük. 5_durus_04 içinde Fok heykeli 9 derece, Kedi heykeli -9 derece, Mermer büst 27 derece yana dönük.

**Düzeltme:** Fotoğrafta başı yana bakan canlılarda (ör. kopek3) iskelet duruşunu ileri hizala; 5_durus_04'teki eğik duran heykellerin yönünü düzelt.

### ❌ Kaldı: Kural 2 - Yan duran nesne (araç, sandalye, ayakkabı, kutu)
fincan (Hızlı) 0..315 derecelerde yan yatmış ve eğik duruyor. yeni_motor_c_firin1 ve c_firin1 90/270 derecelerde çarpık. 5_durus_06 içinde El feneri üstten eğik duruyor. 5_durus_01 içinde Pizza kamyonetinin üstündeki pizza dilimi yana taşıyor.

**Düzeltme:** fincan tabak hizalamasını ve mikrodalga perspektif/eğim düzeltmesini elden geçir; 5_durus_06 El feneri modelini eksene paralel oturt.

### ❌ Kaldı: Kural 3 - Bütünlük (eksik, kopuk, karışık parça, çift nesne)
yeni_motor_c_lamba1 45..315 derecede tepeden ve yandan boynuz gibi dikenler çıkarmış. yeni_motor_c_gramofon1 arka dirsekte beyaz erimiş topak var. yeni_motor_fincan tabaktan dışarı taşan kopuk kaşık artığı var. yeni_motor_c_tac2 arka zincir tel çıkıntı yapmış. yeni_motor_trex35 180/225 derecede sırtta oyuk var. 5_durus_04 Yol bariyeri ve koniler, 5_durus_05 Konserve ve süt (3 ayrı nesne), 5_durus_08 Süslü hançer ve kını (2 ayrı nesne) tek modelde birden fazla ayrı nesne barındırıyor.

**Düzeltme:** İnce çıkıntıları (kanca, kurma kolu, zincir) maskeleme/ağ aşamasında temizle; tek modelde ayrı duran çoklu nesne paketlerini ayır ya da etiketle.

### ❌ Kaldı: Kural 4 - Hareket ve tür uyumu (arka bacak, fil zıplaması, ad uyumu)
5_yuruyen_canlilar levhasında fil, kaplan, zürafa, deve ve kaplumbağa arka bacaklarını oynatıyor; 5_fil_ve_kaplumbaga_oyunda içinde filde zıplama yok. Ancak taze_tank gemi gibi 'Dalgada yüzme' yapıyor; taze_gitar el olduğu hâlde 67 kemikli insan hareketi almış; 5_fil_ve_kaplumbaga_oyunda filin arkadan adım 1 ortası ve sonu kareleri neredeyse aynı; 5_kosan_ve_kucuk_canlilar ördek ayakları çok az hareket ediyor.

**Düzeltme:** Fotoğraftan tanımada el ve tank gibi yanlış sınıfları düzelt; fil ve ördeğin oyun/yürüme adım genliğini artır.

### ❌ Kaldı: Kural 5 - Oyun denemesi ve Fırlat düğmesi olmaması
4_oyun_kontrolleri_0..2, 5_fil_ve_kaplumbaga_oyunda ve 6_nesne_denemesi_0..3 hiçbirinde 'Fırlat' düğmesi yok; top şutlanıyor, bardak dolup dökülüyor, lamba yanıyor. Ancak 4_oyun_kontrolleri_0 Buharlı lokomotif 2. karede 0 km/sa ve hep yandan görünüyor; 4_oyun_kontrolleri_2 Pervazlı oda kapısı 2. karede kadrajdan çıkmış; 6_nesne_denemesi_0 Altın kabzalı kılıç 'Yukarıdan vur' karesinde neredeyse hareketsiz; 6_nesne_denemesi_1 El arabasında üst kutu havada asılı ve Mor spor ayakkabı havada yürüyor; 6_nesne_denemesi_3 Dart tahtasında atılan oklar görünmüyor.

**Düzeltme:** Lokomotif ve kapı oyun kamerasını/hızını düzelt; el arabası kutu temasını ve ayakkabı zemin yüksekliğini oturt; kılıç 'Yukarıdan vur' animasyonunu ve dart oklarını görünür yap.

### ❌ Kaldı: Kural 6 - 5c_durus_ve_yon_olcumu.txt şüpheli satır kontrolü
74 şüpheli satır 5_durus_04..09 levhalarında kontrol edildi. Gerçek kusurlar: Fok heykeli (9 derece dönük), Kedi heykeli (-9 derece dönük), Kobra heykeli (2 parça/asimetrik), Mermer büst (27 derece dönük), Konserve ve süt (3 ayrı nesne), El feneri (üstten eğik), Süslü hançer ve kını (2 ayrı nesne), Ahşap/Siyah kuyruklu piyano (çoklu parça). Yanlış alarm veya doğal olanlar: Özgürlük Heykeli (-48 derece değil +48 derece meşale kolundan sapma), Doğum günü pastası (-87 derece yuvarlak), Çiçekli taç (-81 derece yuvarlak), Pirinç masa lambası (-84 derece), Çöp kutusu (-90 derece yuvarlak), Mikrodalga fırın (87 derece ama 1. kare önde), Ofis yazıcısı (-90 derece ama 1. kare önde), Çekmeceli ofis masası (-87 derece asimetrik), Lastik çizme (çift), Satranç/Yemek masası/Çay takımı (takım); kalan '2-4 ayrı parça' satırları tek nesnenin alt parçalarıdır (Ahşap hoparlör, kova, masa, merdiven, radyo, çekiç, Ansiklopedi takımı, Antika meç, Arp, Balta, Basketbol potası, Beyzbol sopası, Boru lamba, Dambıl, Dart tahtası, Deri bar taburesi, Deri evrak çantası, Desenli koltuk, Döküm soba, Dürbün, El radyosu, Eski mikrofon, Güvenlik kamerası, Kaykay, Kurbağacık anahtarı, Kırmızı ekmek kızartma makinesi, Mavi ofis koltuğu, Mektuplu şişe, Metal çalışma masası, Moka demliği, Mızrak, Ocak, Okul sırası, Park bankı, Pirinç vazo, Savaş çekici, Silindir şapka, Sokak lambası, Su şişesi, Süslü gürz, Süslü çerçeve, Tahta oyuncak tren, Teyp, Ukulele, Yangın musluğu, Yatık şarap fıçısı, Yeşil berjer, Yuvarlak metal gözlük, Yuvarlak yemek masası, Çekmeceli çalışma masası, Çiçekli vazo, Ödül kupası, Şömine saati).

**Düzeltme:** Gerçek yön ve çoklu nesne kusurları olan Fok heykeli, Kedi heykeli, Mermer büst, Kobra heykeli, Konserve ve süt, El feneri ile Süslü hançer ve kını modellerini düzelt.

## Görüntüler
- **fincan (Hizli)** (1/10): Tabak dalgalı ve yamuk, fincan yan yatmış ve erimiş pasta gibi, kaşık tanınmaz.
- **taze_tank (Hizli, gorulmemis)** (1/10): Kesik tank fotoğrafını gemi sanmış; tamamen erimiş tekne gövdesi gibi kütle.
- **yeni_motor_aslan6 (Yuksek)** (2/10): 0/90/135/180/270/315 derecede ağız/burun küp-gaga gibi fırlamış, 225 derecede gövde sosis gibi yamuk; arka bacak fotoğrafta yok.
- **yeni_motor_minibus5 (Yuksek)** (2/10): 90..270 ön ve sol yüz simsiyah çürümüş/erimiş; ön kısım ve ön tekerler fotoğrafta yok.
- **taze_gitar (Hizli, gorulmemis)** (2/10): Fotoğraf aslında insan eli; insan sanıp 67 kemikle burkmuş, 90/270 profilden yassı.
- **aslan6 (Hizli)** (3/10): 90 ve 270 derecede kağıt gibi aşırı ince, 135/180/225 derecede baş ve yele şekilsiz; arka bacak fotoğrafta yok.
- **yeni_motor_c_firin1 (Yuksek)** (3/10): Hızlı motora yönlendirilmiş; 90/270 gövde yamuk, 180/135 arka yüz koyu dalgalı lekeli.
- **c_firin1 (Hizli)** (3/10): Gövde eğri ve 180/135 arka yüz dalgalı koyu mavi-gri lekeli, ön cam bulanık.
- **yeni_motor_c_telefon1 (Yuksek)** (3/10): 135/180/225 arka yüz simsiyah düz kutu ve ortada beyaz delik; 90/270 ağızlık ince sapla havada; fotoğraftaki ahize kayıp.
- **c_telefon1 (Hizli)** (3/10): Her yönden bulanık/çamurlu, arka yüz karanlık ve ezilmiş, ahize kayıp.
- **yeni_motor_fincan (Yuksek)** (3/10): 45..270 derecelerde tabaktan dışarı taşan kopuk kanca şeklinde kaşık artığı, yan yüzde parlama lekesi.
- **yeni_motor_insan4 (Yuksek)** (3/10): Tepedeki kanca kalın ibik olmuş, yüz hatları silinmiş, kollar gövdeye yapışmış.
- **yeni_motor_trex35 (Yuksek)** (3/10): 180/225 sırtta koyu oyuk/çökük var, yüz detayı kayıp; ayak uçları fotoğrafta yok.
- **c_tac2 (Hizli)** (4/10): Torna yüzünden tepedeki haç kaybolup topuz olmuş; taç basık kutu gibi.
- **yeni_motor_kopek3 (Yuksek)** (4/10): 45/90 göğüs ve boyunda dil lekesi, 135 yüz bulanık, 270 sırt ince ve baş yana dönük.
- **kopek3 (Hizli)** (4/10): 45/90 boyunda dil lekesi, 135 baş tamamen erimiş/bulanık.
- **minibus5 (Hizli)** (4/10): 135/180 ön camlarda yeşil/gri dikey çizgiler ve alt boşluk; ön kısım fotoğrafta yok.
- **taze_caydanlik (Hizli, gorulmemis)** (4/10): Fotoğraf aslında kulübe; 'DIESEL PROPANE' yazısı arkaya ve yanlara da kopyalanıp bozulmuş.
- **c_canta1 (Hizli)** (5/10): 45/90/135/270/315 derecelerde saplar incelmiş ve köşelerde sivri diken çıkıntıları var.
- **yeni_motor_c_dolap2 (Yuksek)** (5/10): Hızlı motora yönlendirilmiş; 90/270 yan yüzler bulanık ve kabartmalı, 180 arka yüz karanlık.
- **c_dolap2 (Hizli)** (5/10): 90/270 yan yüzlerde erimiş/sürüklenmiş doku, 180 arka yüz karanlık.
- **yeni_motor_c_gramofon1 (Yuksek)** (5/10): 45..270 derecelerde arka dirsekte kurma kolundan oluşmuş beyaz/gri erimiş topak; boru arkasında yeşilimsi leke.
- **yeni_motor_c_lamba1 (Yuksek)** (5/10): 45..315 derecede tepede ve gövde yanlarında boynuz/diken çıkıntıları var.
- **yeni_motor_heli6 (Yuksek)** (5/10): 90..270 derecelerde pervane palaları yamuk/kırık; 135/225 kuyruk ve iniş takımları erimiş.
- **heli6 (Hizli)** (5/10): 135 derecede arkada fazladan kuyruk çıkıntısı var.
- **insan4 (Hizli)** (5/10): Tepedeki kanca sivri anten olmuş; yüz ve kollar Yüksek ayara göre daha ayrık.
- **yeni_motor_rex4 (Yuksek)** (5/10): Alt kaide modele dahil olmuş; 135/180 sol yüz koyu/detaysız, kuyruk ucunda pembe leke.
- **rex4 (Hizli)** (5/10): Alt kaide modele dahil, kuyruk ucu pembe lekeli ve doku kaba.
- **kamyon2 (Hizli)** (6/10): 6 teker bulunmuş; 225 arka yüz lekeli, 45 kabin tavanı basık ve beyazımsı.
- **otobus4 (Hizli)** (6/10): Hiç tekerlek bulamamış (teker:0), arka yüz bulanık.
- **trex35 (Hizli)** (6/10): Gövde ve kafa Yüksek ayara göre daha dolgun; ayak uçları fotoğrafta yok.
- **ucak3 (Hizli)** (6/10): 135/180/225 UNITED yazısı ters/bulanık, gövde hafif eğri.
- **c_dolap1 (Hizli)** (6/10): Genel kutu düzgün; 2_kapaklari_acik_c_dolap1'de kulpsuz düz orta panel de çekmece yapılmış.
- **c_gramofon1 (Hizli)** (7/10): Kurma kolu kaybolmuş ama boru arkası ve gövde daha temiz.
- **yeni_motor_c_kapi2 (Yuksek)** (7/10): Düz kanat motoru kullanmış, temiz açılıyor; kol/menteşe ve arka yüz çeşitliliği yok.
- **c_kapi2 (Hizli)** (7/10): Düz kanat motoru, temiz ama kol/menteşe detayı ve arka yüz çeşitliliği eksik.
- **golfA (Hizli)** (7/10): Genel form ve 4 teker iyi; ön/arka yüz çizim gibi ve tavan düzleşmiş.
- **yeni_motor_kamyon2 (Yuksek)** (7/10): MTC plus yazısı iki yanda da düz okunuyor; 180/225 dorse arkası hafif yamuk lekeli; 6 yerine 4 teker bulunmuş.
- **yeni_motor_otobus4 (Yuksek)** (7/10): 4 teker ve gövde iyi; 135/180/225 arka alt etekte beyazımsı yırtılma artığı var.
- **yeni_motor_ucak3 (Yuksek)** (7/10): Gövde ve kanatlar temiz; 135/180/225 sağ yanda UNITED yazısı ters/aynalı ve bulanık.
- **yeni_motor_c_canta1 (Yuksek)** (8/10): Genel form ve arka yüz iyi; 90 ve 270 derecede sap tepeleri hafif kalınlaşmış.
- **c_koltuk1 (Hizli)** (8/10): Sağlam geometri, hafif kontrast/renk farkı.
- **c_lamba1 (Hizli)** (8/10): Torna ile çok temiz ve simetrik; altıgen taban tamamen yuvarlanmış.
- **yeni_motor_c_tac2 (Yuksek)** (8/10): Haç ve kadife/mücevher dokusu çok iyi; arkada fotoğraftaki zincir tel çıkıntı olarak kalmış.
- **yeni_motor_golfA (Yuksek)** (8/10): Oranlar ve 4 teker iyi; 225/270 arka cam/bagaj hafif düzleşmiş ve bulanık.
- **yeni_motor_c_koltuk1 (Yuksek)** (9/10): 8 yönde de kollar, ayaklar ve arkalık temiz ve sağlam.

## Ek bulgular
- **yuksek:** Fotoğraftan tanıma motoru taze_tank'ı gemi, taze_gitar'ı (el) insan olarak sınıflandırıp yanlış iskelet ve hareketler bağladı. (1_tanima_ve_hareket.txt: taze_tank tur='gemi', taze_gitar tur='insan' rig='human' kemik=67.)
- **yuksek:** Yüksek ayarda kapılı eşyalar ve uzun araçlar (ağır mod yoksa) sessizce Hızlı motora düşüyor; c_dolap2 ve c_firin1 iki ayarda da aynı kusurlu sonucu verdi. (kod farkı yerel3b.js 'kutuya' satırı; 1_tanima_ve_hareket.txt ve 1b_yeni_motor.txt içinde c_dolap2 ve c_firin1 değerleri aynı.)
- **orta:** Yeni motor ve yürüyüş test çıktılarında her modelde 404 kaynak hatası görünüyor. (1b_yeni_motor.txt ve 5b_yuruyus_ve_fil_testi.txt: '[k] Failed to load resource: the server responded with a status of 404 (Not Found)'.)
- **orta:** Tekerlek algılama tutarsız: otobus4 (Hızlı) 0 teker, kamyon2 (Yüksek) 6 yerine 4 teker bulmuş. (1_tanima_ve_hareket.txt otobus4 teker:0; 1b_yeni_motor.txt kamyon2 teker:4.)
- **orta:** c_dolap1 kulpsuz orta paneli çekmece açıyor; c_dolap2 açılan kapağın içinde kayma/boşluk görünüyor. (2_kapaklari_acik_c_dolap1 ve 2_kapaklari_acik_c_dolap2.)
- **dusuk:** Godot bölümünde insan karakter klip adları hâlâ İngilizce. (4_godot.txt: insan klip=['Dance', 'Idle', 'Jump', 'Kick', 'Run', 'Walk', 'Wave'].)
- **dusuk:** Collada testinde birden fazla Three.js kopyası yüklendiği uyarısı var. (9b_collada_glb_geri_acma_ek_ayarlar.txt: 'THREE.WARNING: Multiple instances of Three.js being imported.'.)
- **dusuk:** Kütüphane testinde ağaç ve eve 'Eğik vitrin dönüşü' gibi uymayan hareketler eklenmiş. (3_her_tur_kutuphane_0 Köknar ağacı, 3_her_tur_kutuphane_1 Eski ahşap ev.)
- **dusuk:** 5_durus_04 Viktorya sokak lambası ve 5_durus_06 Dijital kol saati aşırı ince/karanlık olduğundan önizlemede seçilmiyor. (5_durus_04 ve 5_durus_06.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.