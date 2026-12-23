# Gemini denetim raporu
24.12.2026 00:47 · sürüm `5751023` · gemini-helium

**8 geçti, 4 kaldı, 1 bakılamadı**

Arayüz sadeleştirmesi, kaymayan ayar çubukları, 588 hazır model (özellikle taç, dolap, araçlar), Collada/Unity FBX/PNG/video dışa aktarma ve hareket kütüphanesi büyük ölçüde iyi çalışıyor. Ancak köke alınmadan önce çözülmesi gereken ciddi hatalar var: (1) Godot Oyna penceresi testte kapanmayıp ekranı kilitledi (kapandı false), (2) kaydet/aç testinde SORUN 1 çıktı, (3) taze_lamba kırık ve çift gövdeli, taze_kedi insan olduğu hâlde eşya sayıldı, (4) c_dolap1 otomatik çekmece ayırma horozlu çekmeceyi ikiye bölüp orta paneli sol çekmeceye kattı, (5) kamyon2 ve ucak3 yazıları arkada ters/ayna kaldı, (6) fincan devrik, c_firin1 kâğıt gibi ince, c_telefon1 ahizesiz, heli6 çift kuyruk artıklı ve GLB geri açılınca model türü (tur) kayboluyor. Ayrıca kol açıklığı, kırpma, tekrar ve T-duruşu dışa aktarma test edilmeli.

## Şartlar
### ❌ Kaldı: Görev 1a: Canlı ve cansız için kapsamlı hareket kütüphanesi
kutupsay.js içinde 403 insan, 33 dört ayaklı, 8 kuş, 8 dino, 6 balık, 9 örümcek ve 9c_yazi_ve_kutuphane_hareketleri.txt içinde araç/kapılı/eşya hareketleri var. Ancak app.js içinde yılana kütüphane sekmesi kapalı (kutup=u.rig!=='yilan'), 9c çıktısında yazıdan kurulan gardırop ve masa lambasına Havada süzülme ve Zıplama verilmiş, 9b çıktısında GLB geri açılınca araba ve dolapta tur alanı undefined oluyor.

**Düzeltme:** Yılana da kütüphane açılmalı, tur.js içindeki adTur fonksiyonuna mobilya ve aydınlatma kelimeleri eklenip saçma zıplama/süzülme varsayılanları kaldırılmalı, disrig.js GLB geri açarken tur bilgisini korumalı.

### ✅ Geçti: Görev 1b: Kullanıcının kendi Mixamo dosyasını yüklemesi (FBX, GLB, BVH, ZIP) ve iskelet aktarımı
0_ekranlar_1 görüntüsünde Mixamo dosyanı yükle (FBX, GLB, BVH) düğmesi görünüyor; 5_cubuk_hareket_ayari_indirme_secenekleri.txt çıktısında T duruşlu FBX yükleme geçti ([null,'@oz-my0nafoc0',3]); aktarim.js iskelet eşleme yapıyor. Not: GLB ve BVH yüklemesi test edilmemiş ve düğme yalnız insan iskeletinde açık.

### ❌ Kaldı: Görev 2: Görselden 3B üretimde kafa/yüz ve çok açılı bozulmaların giderilmesi
taze_lamba (45°-315°) kırık/havada asılı ve çift gövdeli. fincan (45°-315°) yana devrik, kulp ve kaşık erimiş. c_dolap1 (90°,180°,270°) yanlarda/arkada kopya çekmece ve horoz var, arka mavi-gri. c_firin1 (90°,270°) kâğıt gibi ince ve arka siyah yorgan dokulu. c_telefon1 ahizesi tamamen eksik. heli6 (135°) çift kuyruk/kanat artığı ve kırık pervaneli. kamyon2 (135°,180°) ve ucak3 (180°,225°) yazıları ters/ayna. aslan6 (90°,135°) ve kopek3 (135°) yüz/baş ezik veya silik. taze_kedi insan olduğu hâlde 1_tanima_ve_hareket.txt içinde esya olarak tanınmış.

**Düzeltme:** taze_lamba ve fincan gibi ayrık/eğik nesnelerde maske ve gövde bütünlüğü düzeltilmeli; bulkap ve onAyna mantığı gözden geçirilmeli; yaziKutu'nun kamyon2/ucak3 yazılarını yakalayıp minibus5 penceresini yazı sanmaması sağlanmalı; taze_kedi için insan sınıflaması iyileştirilmeli.

### ✅ Geçti: Görev 3a: Arayüzün sadeleşmesi ve açılır-kapanır menüler
0_ekranlar_0/1/2 ve 1_cansiz_ve_hazir_0 görüntülerinde ayarlar açılır-kapanır başlıklara (Vücut, Yüz, Hareket ayarları, İskelet ve kareler) ve tek görünüm menüsüne (0_ekranlar_2) toplanmış. Küçük kusur olarak 1_cansiz_ve_hazir_2 ve 3_her_tur_kutuphane_0/1 görüntülerinde tost mesajı alt satırdaki düğmelerin üstünü örtüyor.

### ✅ Geçti: Görev 3b: Çubukların yanlışlıkla kaymaması ve hassas kontrol
5_cubuk_hareket_ayari_indirme_secenekleri.txt çıktısında dikey kaydırma (69→231), çapraz dokunuş ve dokununca sıçramama geçti; geri/ileri al, + düğmesi ve sayı yazma doğrulandı. 0_ekranlar_0/1 görüntülerinde -/+ düğmeleri ve sayı giriş kutusu (178, Tamam, Sıfırla) görünüyor.

### ❔ Bakılamadı: Görev 4a: Hareket hızı ve diğer hareket ayarları
5_cubuk_hareket_ayari_indirme_secenekleri.txt çıktısında yalnız hız 2×, ayna+yerinde ve kaydet/aç kalıcılığı doğrulandı. 0_ekranlar_1 görüntüsünde Kolların gövdeden açıklığı ve Baştan kırp görünüyor ancak kol açıklığı, baştan/sondan kırpma ve tekrar anahtarının sonuçlarını doğrulayan test satırı yok.

**Düzeltme:** 5_cubuk testine kol açıklığı, baştan/sondan kırpma ve tekrarlama doğrulaması eklenmeli.

### ✅ Geçti: Görev 4b: Mixamo indirme seçenekleri (Skin, FPS, Keyframe Reduction, Pose, Collada, Unity FBX, GLB/glTF/OBJ/STL/USDZ/LOD/Godot) 
0_ekranlar_2 görüntüsünde Görünüm (Skin), FPS ve Kare azaltma var. 5_cubuk çıktısında görünümsüz, 24/60 FPS, azaltma, Unity FBX ve FBX geri yükleme geçti. 9b çıktısında Collada (.dae) sapmasız açıldı. 3_kaydet_ac çıktısında 6 biçim boyutlarıyla üretildi. Not: T duruşuyla dışa aktarma (poz:'t') ayrıca test edilmemiş.

### ✅ Geçti: Görev 5: Ek ayarlar (hareket birleştirme, poz sabitleme, PNG, video, geri/ileri al, yüz yönü düzeltme) 
9b_collada_glb_geri_acma_ek_ayarlar.txt çıktısında insan, kaplan ve Gotik dolap için hareket birleştirme, poz sabitleme, PNG resim ve video (video/mp4, 362 KB) geçti. 5_cubuk çıktısında geri/ileri al geçti. Not: Yüz yönü (basDuzelt) düğmesi kodda var ama test çıktısı yok.

### ✅ Geçti: Görev 6: Her nesne için daha fazla hazır ve detaylı model
1_cansiz_ve_hazir_0 görüntüsünde 588 hazır model görünüyor; Kraliyet tacı, Gotik dolap, Turuncu kas arabası, Kaplan ve Pervazlı oda kapısı detaylı. Küçük kusurlar: 3_her_tur_kutuphane_0 içindeki Köknar ağacı çok cılız, 3_her_tur_kutuphane_1 içindeki Muz yatay zincir gibi birleşik tuhaf, 1_cansiz_ve_hazir_1 içinde Gotik dolap içi rafsız düz kutu.

### ❌ Kaldı: Cansız nesnelerin (kapı, dolap, taç, araba) detaylı incelemesi
Hazır modeller iyi olsa da fotoğraftan üretilenlerde ciddi kusurlar var: 2_kapaklari_acik_c_dolap1 ve 9_fotograftan_dolapta_kapi_cekmece_bulma.txt çıktısında üst sol çekmece orta paneli de içine almış, alttaki horozlu çekmece ortadan ikiye bölünmüş. c_dolap2 yanlarda erimiş çıkıntılı, kapak dar açılıyor. c_tac2 haç erimiş ve yanlardan top gibi. c_araba2 ön far/ızgara çizimi kaba, ön tekerler ezik. golfA arkası çok kaba (z_godot_oyna_bolumu) ve 3_kaydet_ac çıktısı SORUN 1 verdi.

**Düzeltme:** bulkap.js çekmece/kapak ayırma mantığı c_dolap1 üzerinde düzeltilmeli, c_dolap2 yan erimesi ve araç ön/arka boyaması iyileştirilmeli, 3_kaydet_ac içindeki SORUN 1 giderilmeli.

### ❌ Kaldı: Godot (Oyna) bölümü ve türüne göre kontroller
4_oyun_kontrolleri_0/1/2 görüntülerinde türe göre kontroller düzgün görünüyor. Ancak 4_godot.txt çıktısında golfA için 'kapandı false' hatası alındı; Oyna iframe'i kapanmayıp #ur dahil tüm tıklamaları engelledi ve oyn.mjs 30 sn zaman aşımıyla çöktü. Ayrıca motosiklette gidon yerine araba direksiyonu var (4_oyun_kontrolleri_0) ve Viking teknesinin içi suyla dolmuş gibi görünüyor (4_oyun_kontrolleri_1).

**Düzeltme:** Oyna bölümünün Kapat düğmesi ve iframe kaldırma akışı düzeltilmeli; motosiklet için gidon görünümü ve gemi için taban/su yüksekliği iyileştirilmeli.

### ✅ Geçti: Hesap, sınır, ücret ve dış servis olmaması
app.js, hazir.js ve yerel3b.js kod farkında hesap, giriş, ücret veya ücretli dış servis yok. Hazır modeller ücretsiz statik adresten (hazir/) iniyor.

### ✅ Geçti: Adım adım test ve ekran görüntülerinin derlenip denetlenmesi
39 ekran ve model levhası ile 11 test çıktısı derlendi ve bu denetime sunuldu. Not: Testlerde çıkan kapandı false ve SORUN 1 hataları henüz giderilmedi.

## Görüntüler
- **taze_lamba** (1/10): Taze test ağır hata: lamba gövdesi kaide üzerinde havada asılı (kopuk) ve 45°-315° tüm açılarda yatay çubukla bağlı çift lamba gövdesi ve çift şapka üretilmiş.
- **2_kapaklari_acik_c_dolap1** (2/10): Üst sol çekmece orta paneli de yutmuş; alttaki horozlu çekmece ortadan ikiye bölünmüş ve horoz resmi arkada duvarın üstünde kalmış; çekmece yanları düz gri levha.
- **fincan** (2/10): 45°-315° her açıda fincan yaklaşık 25 derece yana devrik ve tabak dalgalı yamulmuş; kulp ve kaşık eriyip yapışmış, 180° arkadan şapka gibi görünüyor.
- **c_firin1** (3/10): 90° ve 270° yanlardan mikrodalga levha gibi aşırı ince; 135°, 180°, 225° arka yüz siyah yorgan/kapitone gibi gerçek dışı.
- **c_telefon1** (3/10): Fotoğrafın solundaki ahize tamamen kayıp; 90°-270° yanlar ve 180° arka karanlık/çamurlu; üstteki iki zil erimiş, kadran rakamları okunmuyor.
- **heli6** (3/10): Pervane palleri kırık ve yamuk (90° tek yana kıvrık parça); 135° arka-sağda çift yatay kuyruk/kanat artığı var; iniş kızakları tamamen kayıp.
- **minibus5** (3/10): Fotoğrafta kesik olan ön kısım 135° ve 180° açılarda tamamen erimiş, pencereler dikey çizgi, far ve ön tekerler yok (teker: 2).
- **aslan6** (4/10): 90° ve 135° açılarda yüz ve yele ağır ezik/bulanık; 270° arkadan aşırı ince tek çizgi gibi görünüyor; arka sağ bacak fotoğraftaki gibi eksik/kütük.
- **c_dolap1** (4/10): 90° ve 270° yanlara erimiş çekmece/kulp lekeleri bulaşmış; 180° arka yüz mavi-gri renkli ve öne ait çekmece ile horoz resmi bulanık kopyalanmış.
- **c_tac2** (4/10): Üstteki haç 45°-315° açılarda eriyip kaybolmuş; 90° ve 270° yanlar çamurlu kahverengi top gibi, alt ağız açıklığı yerine kapalı küre biçiminde.
- **kamyon2** (4/10): 135° ve 180° sol yanda MTC plus yazısı tamamen ters/ayna; 225° ve 270° arka kapılara yazı parçaları bulanık yayılmış; kırmızı tavan beyazlaşmış.
- **taze_kedi** (4/10): Taze test: gerçek insan olduğu hâlde esya olarak tanınmış, iskelet yok. 315° açıda yüz yana biraz yayılmış, 90°-270° ponponlar ve kollar sırt çantası gibi birleşmiş, beyaz kaide ayaklara yapışık.
- **ucak3** (4/10): 180° ve 225° sağ yanda UNITED yazısı ters/bulanık; 90° ve 270° dikey kuyruk eğik ve kanatlar/motorlar dengesiz, iniş takımları erimiş.
- **1_cansiz_ve_hazir_2** (5/10): 1., 4. ve 5. karelerde tost bildirimi alt sıradaki hareket düğmelerini kapatıyor; 4. karede c_dolap1 çekmeceleri hatalı bölünmüş.
- **2_kapaklari_acik_c_dolap2** (5/10): Sağ/sol yanlarda erimiş çıkıntı var; kapı açılınca üst kenarda düz ince bir yarık görünüyor ve açı oldukça dar.
- **c_araba2** (5/10): 135°, 180°, 270°, 315° açılarda ön tekerler ezik/erimiş; 180°, 225°, 270° ön far, ızgara ve plaka çizimi yapay/kaba ve camlar bulanık gri.
- **c_canta1** (5/10): 90° ve 270° yanlardan çanta dikdörtgen değil üçgen piramit gibi sivri; sap diplerinde 45°-315° her açıda sivri diken gibi çıkıntılar var.
- **c_dolap2** (5/10): 90°, 135°, 225°, 270° yanlar çamurlu/erimiş ahşap görünümünde ve üst kısımda şişkin çıkıntı var; 180° arka karanlık ve bulanık.
- **golfA** (5/10): 0°, 45°, 90°, 315° tanınır ancak camlar süt beyazı/bulanık; 180°, 225°, 270° arkada uydurulan stoplar ve boş beyaz plaka kaba ve kutu gibi.
- **kopek3** (5/10): 0°, 45°, 180°, 315° iyi; ancak 135° açıda yüz/burun tamamen silinip bulanık lekeli olmuş, 270° arkada kuyruk ve bacaklar birbirine fazla yakın.
- **z_godot_oyna_bolumu** (5/10): Kontroller ve direksiyon dönüşü düzgün; ancak golfA arkası çok kaba (düz kırmızı dikdörtgen ve boş beyaz plaka), görüntünün sağ yarısı boş siyah ve testte kapanmadı.
- **c_lamba1** (6/10): Üstteki halka/kulp 90°-315° açılarda delikli halka yerine öne eğik dolu bir boyun/çıkıntı olmuş; arka kubbe desenleri bulanık.
- **insan4** (6/10): 8 yönden oranlar temiz ve arkada çift yüz yok; ancak orta karedeki Bekleme pozunda sağ kol gövdeye fazla sokulup bükülmüş, eller bitişik ve baş tepesinde sivri çıkıntı var.
- **otobus4** (6/10): Genel form temiz ama yalnız 2 teker bulunmuş; 90° ve 135° arka yüz karanlık bulanık; 180° yan logo silik/ayna.
- **rex4** (6/10): Form ve bacaklar iyi; ancak fotoğraftaki sergileme altlığı ayaklara yapışık kalmış ve kuyruk ucunda pembe-gri yassı artık var.
- **trex35** (6/10): Baş ve ağız iyi, çift yüz yok; ancak kuyruk kısa kütük gibi, ayak bilekleri/pençeler kesik ve 90°/270° karın altı karanlık.
- **0_ekranlar_1** (7/10): Hareket listesi, arama, Mixamo yükleme ve sayı girişi temiz; 6. karede Dalga dansı pozunda karakterin dizleri ve beli biraz tuhaf bükülü.
- **0_ekranlar_2** (7/10): Aktar ve Modellerim temiz; 1-3. karelerde Dalga dansı kolu göğse yakın/garip geçiyor; 4. karede görünüm menüsü başlığın üzerine biniyor; sağ taraf siyah boş.
- **3_her_tur_kutuphane_0** (7/10): Köknar ağacı aşırı cılız çubuklardan oluşuyor; her karede tost mesajı alttaki düğmelerin üstüne biniyor.
- **3_her_tur_kutuphane_1** (7/10): Muz modeli yatay zincir gibi peş peşe birleşmiş tuhaf bir şekil; tost mesajı alttaki düğmeleri örtüyor.
- **4_oyun_kontrolleri_0** (7/10): Sarı motosiklette gidon yerine araba direksiyonu var; gökyüzündeki beyaz başlık yazıları biraz ince.
- **4_oyun_kontrolleri_1** (7/10): Viking teknesinin gövde içine su dolmuş gibi görünüyor; köpek balığı sahnesinde üst ufuk çizgisi sert kesiliyor.
- **4_oyun_kontrolleri_2** (7/10): Pervazlı oda kapısı 2. karede açıldığında kadrajdan üst kısmı taşıyor.
- **c_gramofon1** (7/10): Fotoğrafın sağındaki kurma kolu tamamen eksik; pirinç huni 135°-225° arkadan matlaşmış ve ahşap üzerindeki etiket silinmiş.
- **c_kapi2** (7/10): Düz ve kalınlığı düzgün bir kapı kanadı olmuş; ancak fotoğraf kenarındaki koyu lekeler 180° arkaya da kopyalanmış ve ayrı kapı kolu geometrisi yok.
- **0_ekranlar_0** (8/10): Genel olarak düzenli; 2. karede kaydırmadan dolayı üst satır kesik, Çizim ve Düzenle/Vücut çubukları temiz.
- **1_cansiz_ve_hazir_1** (8/10): Gotik dolap açılıyor ama içi rafsız düz kutu ve kapak kenarı kâğıt gibi ince; araba ve kaplan çok temiz; son karede kategori yazısı kesik.
- **c_koltuk1** (8/10): Dört ayak temiz ayrık ve genel form çok tutarlı; 135° ve 180° sırtlık ahşabı biraz lekeli, 45° kolçak biraz kalın.
- **1_cansiz_ve_hazir_0** (9/10): 588 hazır model listesi temiz, Kraliyet tacı ve Gotik dolap çok detaylı; 2. karede açılır menü yazısı hafif kesik (Kapı ve pen...).

## Ek bulgular
- **yuksek:** Godot Oyna penceresi testte kapanmadı ve ekranı kilitledi (4_godot.txt içinde golfA için 'kapandı false' ve ardından #ur tıklamasında iframe engeli yüzünden Timeout 30000ms hatası.)
- **yuksek:** Kaydet/aç ve tür değiştirme testinde hata bayrağı (3_kaydet_ac_tur_degistir_disa_aktar.txt sonunda 'SORUN 1' ve golfA tR değerinde 0.066 → 0.065 → 0.067 değişimi.)
- **yuksek:** Dolapta otomatik kapak/çekmece ayırma (bulkap.js) hatalı bölüyor (2_kapaklari_acik_c_dolap1 görüntüsü ve 9_fotograftan_dolapta_kapi_cekmece_bulma.txt: üst sol çekmece orta paneli de almış, alt horozlu çekmece ortadan ikiye bölünmüş.)
- **yuksek:** Taze testte lamba tamamen kırık, insan karakter eşya sanıldı (taze_lamba görüntüsünde kopuk ve çift gövde var; 1_tanima_ve_hareket.txt içinde taze_kedi 'tur:esya, et:çizgi film karakteri, kemik:1' olarak kuruldu.)
- **yuksek:** GLB geri açıldığında araç/dolap türü (tur) kayboluyor (9b_collada_glb_geri_acma_ek_ayarlar.txt içinde Turuncu kas arabası (hareket 4→5) ve Gotik dolap geri açılınca 'tur undefined' oldu; disrig.js tur bilgisini saklamıyor ve her zaman Vitrin dönüşü ekliyor.)
- **orta:** Yan yazı algılama (yaziKutu) gerçek yazıları kaçırıp pencereyi yazı sanıyor (kamyon2 ve ucak3 görüntülerinde 180°/225° yazılar ters kaldı (warn YZ tetiklenmedi); 1_tanima_ve_hareket.txt içinde minibus5 için sd:0 ile 2 yanlış kutu işaretlendi; yerel3b.js içinde gereksiz console.warn('warn YZ') kalmış.)
- **orta:** Yazıdan üretilen dolap ve lambaya havada süzülme ve zıplama hareketi veriliyor (9c_yazi_ve_kutuphane_hareketleri.txt içinde 'üç kapılı beyaz gardırop' ve 'masa lambası' için Havada süzülme ve Zıplama eklendi; tur.js adTur fonksiyonu mobilya/aydınlatmayı esya sayıyor.)
- **orta:** Yılan iskeletinde kütüphane sekmesi kapalı (app.js içinde kutup=u.rig!=='yilan' koşulu nedeniyle yılana kütüphane açılmıyor.)
- **orta:** Oyun ekranında motosiklet direksiyonu ve tekne içi su sorunu (4_oyun_kontrolleri_0 içinde Sarı motosiklet araba direksiyonu gösteriyor; 4_oyun_kontrolleri_1 içinde Viking teknesi tabanında su görünüyor.)
- **dusuk:** Tost bildirimi hareket düğmelerinin üstünü örtüyor (1_cansiz_ve_hazir_2 ve 3_her_tur_kutuphane_0/1 görüntülerinde beyaz tost kutusu alt satırdaki hareketleri kapatıyor.)
- **dusuk:** Test çıktılarında üçüncü parti uyarılar ve kullanılmayan değişken (9b çıktısında 'Multiple instances of Three.js' ve eski ColladaLoader uyarısı, 9c çıktısında GLTFExporter doku birleştirme uyarısı; app.js hareketYukle içinde kullanılmayan us değişkeni.)
- **dusuk:** AZAT'ın 'hata ortadan kalkana kadar devam' talimatına göre sürüm köke alınmaya hazır değil (4_godot.txt (kapandı false), 3_kaydet_ac (SORUN 1), taze_lamba, c_dolap1, kamyon2/ucak3 ters yazılar ve kol/kırpma/T-duruşu dışa aktarma test eksikleri açık durumda.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.