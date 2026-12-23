# Gemini denetim raporu
24.12.2026 02:26 · sürüm `0444245` · gemini-helium

**6 geçti, 3 kaldı, 2 bakılamadı**

Arayüz yeniden tasarımı, istemeden kaymayan çubuklar, hareket hızı/kütüphanesi (403 insan + canlı/cansız), Mixamo uyumlu FBX/Unity/Collada indirme seçenekleri, 588 hazır model ve Godot türe özel kontrolleri iyi çalışıyor; sayfa hatası yok. Ancak fotoğraftan 3B üretim ve otomatik parça bulmada AZAT'ın telefonda hemen fark edeceği ciddi kusurlar sürüyor: aslan6 ve taze_kopek'te çift yüz, taze_tank'ta çift namlu, kamyon2'de ters aynalanmış yazı, c_dolap1'de ortadan kesilen horoz çizimi, c_dolap2'de oymayı kesen kapak, c_tac2'de ezilmiş haçlı yumurta taç, c_lamba1'de yuvarlağa dönmüş fener, fincan/c_telefon1/c_canta1/taze_motosiklet'te ağır erime ve parça kayıpları. Ayrıca gerçek telefon testi eksik.

## Şartlar
### ✅ Geçti: Mixamo hareketleri ve uygun ayarlar (serbest kütüphane + kendi Mixamo dosyasını yükleme olarak) ilgili nesnelere eklensin
0_ekranlar_1 (Modelde 24, Kütüphane 403, Mixamo dosyanı yükle FBX/GLB/BVH, Hız/Kol açıklığı/Kırpma); 5_cubuk_... (kütüphaneden ekleme, hız 2×, ayna+yerinde, T duruşlu FBX yükleme TAMAM); 9c_... (tüm araç, eşya ve canlı türlerinde kütüphane ekleme geçti); kutupsay.js (human 403, dort 33, kus 8, dino 8, balik 6, orumcek 9).

### ❌ Kaldı: Görsel yüklenince nesne kafası, yüzü vb. yanlış ya da çift çizilmesin
aslan6 (180° ve 135°): başın arka/sol yanına (yeleye) ikinci yüz (göz, burun, ağız) çizilmiş. taze_kopek (180°, 225°, 135°): köpeğin kafasının arkasında ikinci bir yüz var, sol kulak boynuz gibi yana uzamış. kopek3 (135°) ve z_godot_oyna_bolumu (3. kare): yüzün yan tarafı eriyip boş/bulanık lekeye dönmüş. taze_tank (0°–315°): tek namlu boynuz gibi çift namluya kopyalanmış.

**Düzeltme:** yerel3b.js içindeki baş aynalama kontrolü (kafaDuzlem/bas) yele ve arka açıdaki çift yüzü yakalayamıyor; tekKuyruk tanktaki çift namluyu temizleyemiyor. Bu örneklerle yeniden ayarlanmalı.

### ✅ Geçti: Arayüz yeniden tasarlansın: göze batmayan açılır kapanır menü ve istemeden ayar bozmayan çubuklar
0_ekranlar_0/1/2: üst sağdaki araçlar tek göz simgesinde (#bGor) iki sütunlu açılır menüde toplanmış (0_ekranlar_2, 4. kare); bölümler akordiyon (Vücut, Yüz, Hareket ayarları, İskelet ve kareler); çubuklarda −/+ düğmesi ve dokununca sayı yazma kutusu var (0_ekranlar_1, 1. kare). 5_cubuk_...: dikey/çapraz kaydırmada ayar değişmez, dokununca sıçramaz, geri/ileri al TAMAM.

### ✅ Geçti: Hareketler için hız ayarı ve Mixamo indirme seçenekleri eklensin
0_ekranlar_1 (1× düğmesi ve Hız çubuğu 0,25–3×); 0_ekranlar_2 (FBX, Görünüm/Skin, FPS, Kare azaltma); 5_cubuk_... (hız 2×, görünümsüz 250KB, 60fps>24fps, düzgün/değişken azaltma, Unity zip, T duruşu TAMAM); 9b_... (Collada .dae sapma 0.00000).

### ✅ Geçti: Faydalı ek ayarlar ve özellikler uygulansın
9b_...: hareket birleştirme, pozu sabit modele çevirme, GLB geri açmada iskelet/hareket koruma (%0 üçgen farkı), PNG/video çekme TAMAM. 4_oyun_kontrolleri_0/1/2: türe özel oyun kontrolleri (direksiyon, gidon, vites R/D, paletler, dümen, denizaltı) ve hazır yüzeyler (1_cansiz_ve_hazir_0) çalışıyor.

### ✅ Geçti: Her nesne için daha fazla hazır ve detaylı model eklensin
1_cansiz_ve_hazir_0 (588 modelde ara; Kraliyet tacı 15.976 üçgen, Gotik dolap 12.170 üçgen ve 4 açılır kapak); 3_her_tur_kutuphane_0/1 (19 farklı türden yüksek üçgenli hazır model açılıp hareket ediyor); 7_hazir_... (dolap kaydet/aç TAMAM).

### ❌ Kaldı: Canlı ve cansız nesneler (kapı, dolap, taç, araba vb.) detaylı incelenip sorunsuz çalışsın
Hazır modeller ve fotoğraftan c_kapi2 ile c_koltuk1 iyi; ancak c_dolap1 (2_kapaklari_acik_c_dolap1) alttaki horozlu geniş çekmeceyi ortadan ikiye bölmüş, yanlara hayali kulp çıkmış. c_dolap2 (2_kapaklari_acik_c_dolap2) kapıyı sekizgen oymanın ortasından kesmiş. c_tac2 yumurta/kubbe gibi kapanıp üst haçı ezmiş. c_lamba1 köşeli feneri yuvarlak şişeye çevirmiş. fincan yamuk erimiş, kaşık damla olmuş. c_telefon1 ahizesi ve zilleri yok olmuş. c_canta1 sapları dikenli, yanı üçgen. kamyon2 (135°, 180°) MTC plus yazısı ters aynalanmış. minibus5 ön tekerleri yok (teker: 2). taze_motosiklet kaskı erimiş mantar olmuş.

**Düzeltme:** bulkap.js derz kesimi desenli geniş çekmece ve kemerli çerçeveyi bozuyor; torna.js haçlı taç ve köşeli fenerde yanlış şekil üretiyor; yaziKutu kamyon2 üzerindeki yazıyı ters çevirmekten koruyamıyor.

### ✅ Geçti: Hesap ve sınır yok, ücretsiz, dış servis yok, sayfa hatası yok
2_hatalar.txt boş (sayfa hatası yok); 1_tanima_ve_hareket.txt ve 8_foto_... tümünde 'sayfa hatası yok'. Kod farkında ücretli dış servis, hesap veya sınır yok; hazır modeller aynı GitHub Pages adresinden (hazir.js) iniyor.

### ❔ Bakılamadı: Gerçek telefonda performans, FPS, bellek ve 485 MB motor indirme kararlılığı
Tüm testler masaüstü/CI ortamında koşulmuş; Godot çıktısında kare hızı 5–6 fps (yazılım çizimi). Gerçek telefon ölçümü ve ekran görüntüsü yok.

**Düzeltme:** En az bir orta seviye Android telefonda fotoğraf->3B, hazır model açma ve Godot oyunu denenip FPS/bellek kaydedilmeli.

### ❌ Kaldı: Bütün görsel ve işlevsel hatalar ortadan kalkana kadar düzeltme ve Gemini kontrolüyle ilerleme
aslan6, taze_kopek, taze_tank, taze_at, taze_motosiklet, kamyon2, c_dolap1, c_dolap2, c_tac2, c_lamba1, c_telefon1, c_canta1, c_firin1, fincan ve z_godot_oyna_bolumu (Köpek) görüntülerinde belirgin kusurlar sürüyor.

### ❔ Bakılamadı: Köke yalnız AZAT'ın onayıyla alma
Ekran görüntülerinin üstünde 'TEST SÜRÜMÜ' bandı görünüyor ancak git dal/birleştirme durumu paylaşılmadı.

## Görüntüler
- **taze_at** (2/10): Çizim fotoğrafı olduğu için model bembeyaz ve 90°/270° açılarında kağıt gibi dümdüz çıkmış; at üzerindeki asker tanımsız çıkıntıya dönmüş. Tür etiketi boş, dört ayaklı hareketi uymuyor.
- **taze_tank** (2/10): Tek namlu ayna gibi ikiye kopyalanıp boynuz gibi çift V-namlu olmuş (0°–315°). Ön paletin üstündeki müze bilgi tabelası pembe-beyaz blok olarak modele yapışmış.
- **c_tac2** (3/10): Açık ve sivri uçlu taç kapalı yumurta/kutu gibi kubbeye dönmüş; tepedeki dik haç küçük bir çıkıntıya ezilmiş, kenar taşları yuvarlak şeride erimiş.
- **c_telefon1** (3/10): Soldaki ayrı ahize tamamen kaybolmuş (arkada ufak çıkıntı kalmış). Üstteki iki pirinç zil kutuya eriyip ezilmiş; kadran rakamları bulanık, arka (180°) kapkara.
- **fincan** (3/10): Fincan yana yatık ve erimiş; kulp topak olmuş, metal kaşık tabakta iki cıva damlasına dönmüş. Tabak dalgalı, kahve yüzeyi eğik kapak gibi duruyor (180°–270°).
- **taze_kopek** (3/10): Yalnız baş ve ön patiler var (gövde yok). 180° ve 225° açılarında kafanın arkasında açıkça ikinci bir yüz çizilmiş; sol kulak boynuz gibi yatay uzamış.
- **2_kapaklari_acik_c_dolap2** (4/10): Kapı üst kemeri gövdede bırakıp sekizgen oymanın ortasından yatay kesilerek açılıyor; gerçek kapak sınırına uymuyor.
- **aslan6** (4/10): Fotoğraftaki kesik arka bacak modelde de güdük. 180° ve 135° açılarında başın sol/arka yanındaki yeleye ikinci bir aslan yüzü (göz, burun, açık ağız) çizilmiş; 90° yüz dar ve bulanık.
- **c_canta1** (4/10): İnce saplar kırık/dikenli çubuklara dönüşmüş (45°, 90°, 135°, 270°). Yandan (90°, 270°) çanta keskin üçgen çadır gibi şişmiş, köşelerden boynuz gibi çıkıntılar sarkıyor.
- **c_firin1** (4/10): Yandan (90°, 270°) kutu yamuk/baskı kama gibi; ön düğmeler ve cam bulanık/dalgalı. Arka (180°) koyu mavi-gri kapitone leke. Kapak açma hareketi yok.
- **minibus5** (4/10): Fotoğrafta ön teker kesik/gölgede olduğu için modelde ön tekerler hiç yok (teker: 2), araç arkada dengede duruyor. Uydurulan ön yüz (135°, 180°) erimiş ve bulanık.
- **taze_motosiklet** (4/10): Gidondaki kask tüm açılarda erimiş beyaz mantar/bulut gibi tepeye yapışmış; 270° ön yüz bulanık ve tekerlekler dönmüyor (teker: 0).
- **2_kapaklari_acik_c_dolap1** (5/10): 5 çekmece açılıyor ancak alttaki tek geniş horozlu çekmeceyi ikiye bölmüş, horoz resmi ortadan kesilmiş. Üst orta süs paneli de boş çekmece gibi açılıyor.
- **c_dolap2** (5/10): Ön yüz güzel ama yan yüzlerde (90°, 135°, 225°, 270°) bulanık dikey esneme ve üstte yüz/kulak gibi eriyik bir çıkıntı var; arka (180°) çok koyu.
- **c_lamba1** (5/10): Köşeli/altıgen fener torna ile yuvarlak şişeye çevrilmiş; tepedeki delikli oymalar düz koniye boyanmış, cam paneller silindir üstünde gerilmiş, ayaklar kaybolmuş.
- **heli6** (5/10): Üst pervane palaları eğri ve kırık görünümde; kuyruk pervanesi kayıp. 90° arkada dikey çıkıntı, 135° kuyruk kanat gibi genişlemiş. 180° yazısı ters/bulanık.
- **kamyon2** (5/10): 0° ve 315° yüzünde MTC plus okunaklı ama öbür yanda (135°, 180°) yazı tamamen ters aynalanmış. Arka dorse (225°, 270°) bulanık mavi-gri, ön cam çamurlu kırmızı.
- **kopek3** (5/10): Fotoğraf yönü iyi ama 135° açısında yüzün sol tarafı eriyip boş/bulanık bej lekeye dönüşmüş; 90° bakış dar ve yamuk.
- **z_godot_oyna_bolumu** (5/10): Arabanın arkası (1. ve 2. kare) bulanık, stoplar düz dikdörtgen ve plaka boş beyaz. 3. karede Köpek kafasının sol/arka yanındaki erimiş boşluk çok göze batıyor.
- **1_cansiz_ve_hazir_2** (6/10): Kapı açılışı temiz. Çekmeceli dolapta horozlu çekmece ikiye bölünmüş, koyu dolapta kapak oymanın ortasından kesilmiş. Tost kutuları modellerin üstünü kapatıyor.
- **c_araba2** (6/10): Arka (0°, 45°) güzel ve plaka okunuyor. Tahmin edilen ön yüz (180°, 225°, 270°) düz boyalı dikdörtgen far/ızgara/boş plaka gibi yapay; 135° ve 270° jantlar eriyik.
- **c_dolap1** (6/10): Ön yüz temiz ama yanlara (90°, 270°) gri eriyik kulp lekeleri uydurulmuş. Arka (180°) soluk mavi-gri ve horoz motifi hayalet gibi bulanık.
- **trex35** (6/10): Baş ve doku iyi ama fotoğraftaki gibi alt bacaklar/ayaklar yok, gövde havada asılı duruyor.
- **ucak3** (6/10): 0° ve 45° güzel. Öbür yanda (180°, 225°) UNITED yazısı ve gövde lekeli/bulanık; iniş takımları eriyip yok olmuş, 270° burun ve kanatlar dengesiz.
- **3_her_tur_kutuphane_0** (7/10): Türe özel hareketler çalışıyor ancak her karede beyaz tost kutusu modelin üstünü kapatıyor. Köknar ağacı çok cılız ve yapraksız çubuklar gibi görünüyor.
- **3_her_tur_kutuphane_1** (7/10): Ördek, akrep, lokomotif, uçak ve ev iyi; Muz modeli bir salkımın yanında yan yana dizilmiş kopuk muzlar gibi tuhaf duruyor.
- **4_oyun_kontrolleri_1** (7/10): Viking teknesinin içinde su dolmamış, çok iyi. Uçak ve helikopter havalanıyor. Köpek balığı 7. karede iki yeşil yosun konisi gövdesinin yanından içine giriyor.
- **c_gramofon1** (7/10): Huni ve ahşap gövde 8 açıda düzgün. Sağ yandaki çevirme kolu tamamen kaybolmuş, huninin arkası (135°, 180°) fotoğrafa göre mat.
- **golfA** (7/10): Genel biçim ve yanlar düzgün. Ön cam ve tavan fazla beyaz/bulanık (45°, 90°); arka (225°) farlar ve boş beyaz plaka yapay dikdörtgen.
- **insan4** (7/10): 8 açıda gövde temiz. Bekleme karesinde sağ kol bele/kalçaya fazla yakın ve sert bükülerek biraz doğal olmayan duruş vermiş; tepedeki metal parça kalın damla çıkıntısı olmuş.
- **otobus4** (7/10): Kasa ve cam hatları net; 135° arka yüzü çok karanlık ve bulanık. Tekerlekler ayrılmadığı için (teker: 0) dönmüyor.
- **rex4** (7/10): Alt kaide ve gövde 8 açıda iyi korunmuş. Kuyruk ucunda fotoğraftan gelen pembe-beyaz düz kanat benzeri artık var; küçük ön kollar neredeyse kaybolmuş.
- **0_ekranlar_0** (8/10): Genel yerleşim temiz; 2. karede (Metin) kaydırınca üstteki açıklama satırı yarım kesilmiş, 4. karede (Çizim) beyaz alan altında küçük bir çizgi/kırpma görünüyor.
- **0_ekranlar_2** (8/10): Açılır Görünüm/Işık menüsü düzenli. 1. ve 2. karede Aktar sekmesinin Hareketler ve Kare azaltma alanları alt düğmenin arkasında kalıp kesiliyor.
- **1_cansiz_ve_hazir_0** (8/10): Kraliyet tacı ve Gotik dolap detaylı. 2. karede açılır liste 'Kapı ve pen...' şeklinde kesilmiş, 3. karede taç aramasında şövalye miğferi de gelmiş.
- **1_cansiz_ve_hazir_1** (8/10): Gotik dolap kapağı içi raflı düzgün açılıyor, araba ve kaplan iyi. 6. karede 'Ayarlanabili...' yazısı kesik.
- **4_oyun_kontrolleri_0** (8/10): Araba direksiyonu, motosiklet gidonu ve ekskavatör paletleri iyi. Lokomotif karesinde (6. kare) güç yukarıdayken fren de turuncu/basılı, hız 0 km/s.
- **4_oyun_kontrolleri_2** (8/10): Adam koşusu, köpek, ördek ve kapı açılışı temiz; kontroller okunaklı.
- **c_kapi2** (8/10): Düz kanatlı kapı 8 açıda net ve ince; kemerli üst korunmuş, açılışı düzgün. Yalnız altta fotoğraftan gelen koyu leke duruyor.
- **c_koltuk1** (8/10): 4 ayak, kolçaklar ve sırtlık 8 açıda belirgin ve dengeli; arka yüzde (180°) hafif kalınlık/koyuluk farkı var.
- **0_ekranlar_1** (9/10): Çubuklar, sayı yazma kutusu (Tamam/Sıfırla), Hareket ayarları ve Kütüphane (403) sade ve anlaşılır.

## Ek bulgular
- **yuksek:** c_firin1 mikrodalga (kapili) olarak tanındığı hâlde kapak açma hareketi yok, yalnız Duruş ve Vitrin dönüşü geliyor. (1_tanima_ve_hareket.txt: c_firin1 ... tur:kapili et:mikrodalga ... Duruş, Vitrin dönüşü7,0 sn)
- **yuksek:** taze_at gibi çizim/illüstrasyon ve tek karede kesik canlılar (taze_kopek, trex35) tanınıp bozuk 3B model üretiliyor; kullanıcıya uyarı verilmiyor. (taze_at (kağıt gibi ince, 'et':'', dort iskeleti), taze_kopek (gövdesiz, çift yüzlü), trex35 (ayaksız).)
- **orta:** yilan türüne hareket kütüphanesi sekmesi kapatılmış; yalnız yerleşik 11 yeni hareket (canli.js) var. (kaynak/src/app.js: const nes=u.rig==='ozel',kutup=u.rig!=='yilan')
- **orta:** Otomatik parça bulma testi yalnız kutu koordinatlarını yazıyor; desenin veya kemerli çerçevenin yanlış yerden kesildiğini yakalamıyor. (9_fotograftan_dolapta_kapi_cekmece_bulma.txt ve 2_kapaklari_acik_c_dolap1 / c_dolap2 görüntüleri.)
- **orta:** Tost bildirimleri (#tost) ekranın üst kısmında 3B modelin tam üstüne biniyor. (kaynak/src/index.html: #tost top:calc(96px + env(safe-area-inset-top)); 1_cansiz_ve_hazir_2 ve 3_her_tur_kutuphane_0/1 görüntüleri.)
- **dusuk:** Kendi hareket dosyasını yükleme (hareketYukle) zip içindeki .gltf dosyalarını ve dışa aktarılan .dae dosyalarını kabul etmiyor. (kaynak/src/app.js: accept='.fbx,.glb,.gltf,.bvh,.zip' ve zip regex /\.(fbx|glb|bvh)$/i.)
- **dusuk:** 9b testi sırasında Three.js çoklu kopya uyarısı ve ColladaLoader uyarıları düşmüş; ayrıca PNG/video çıktılarının görüntüsü raporlanmamış. (9b_collada_glb_geri_acma_ek_ayarlar.txt: Multiple instances of Three.js, TAMAM resim "".)
- **dusuk:** Hazır model kitaplığındaki 588 modelin büyük çoğunluğu test çıktısında yok; 9c testinde birçok türün kategori adı yerine 'İnsan / robot' yazılmış (test scriptinin yanlış select okuması ihtimali). (7_hazir_modeller_kapi_tac_dolap_araba.txt (yalnız dolap), 9c_yazi_ve_kutuphane_hareketleri.txt.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.