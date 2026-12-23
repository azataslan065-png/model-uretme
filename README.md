# Gemini denetim raporu
23.12.2026 21:53 · sürüm `bcc6f93` · gemini-helium

**6 geçti, 4 kaldı, 0 bakılamadı**

Arayüz yenilemesi, kaydırmada bozulmayan çubuklar, hız ayarı, Mixamo indirme seçenekleri, ek araçlar ve 588 hazır model sağlam ilerleme gösteriyor. Ancak denetimden geçemiyor: 9c hayvan/cansız kütüphane testi çöktü, 37 cansız fotoğraf levhasının 35'i 'GORUNTU URETILEMEDI' oldu, dolap otomatik kapak/çekmece ayırmada çift kapak ve kopuk desen hataları var, bazı canlı ve taze modellerde (taze_kaplumbaga, aslan6, kopek3, fincan, heli6, minibus5, insan4) ciddi geometri/yüz kusurları sürüyor ve dolapta yanlış tost ('Kapı olarak kuruldu.') çıkıyor.

## Şartlar
### ❌ Kaldı: Hareketlerin çoğu eksik: serbest lisanslı hareket kütüphanesi, ayarlar ve kullanıcı Mixamo dosyası yükleme ilgili nesneye eklensin
0_ekranlar_1 (Kütüphane 403, dans araması, Mixamo dosyanı yükle düğmesi) ve 5_cubuk_hareket_ayari_indirme_secenekleri.txt (kütüphaneden ekleme, ayna+yerinde, T duruşlu FBX yükleme TAMAM). Ancak 9c_yazi_ve_kutuphane_hareketleri.txt içinde hayvan ve cansız kütüphanesi testi 'human 403' sonrası 'Target page, context or browser has been closed' hatasıyla çöktü.

**Düzeltme:** harsay.mjs ve 9c testindeki çökme giderilip hayvan (dört ayaklı, dino, kuş, balık) ve cansız kütüphanelerinin sayıları ile çalışmaları baştan sona doğrulanmalı.

### ❌ Kaldı: Görsel yüklenince varsa nesne kafası, yüz vb. düzgün çizilsin; ikinci yüz/bozulma olmasın
taze_kaplumbaga 0°-315° açılarda kafa ve bacak yok, erimiş kabuk yığını; kopek3 135° açıda ve z_godot_oyna_bolumu 3. karede köpek yüzü bulanık-erimiş; aslan6 90°-135° açılarda yüz/yele şişip bozulmuş ve sol arka bacak eksik; insan4 0°-315° kafa tepesinde anten gibi çıkıntı var.

**Düzeltme:** Tek fotoğraftan canlılarda (özellikle yüz/kafa açısı ve başın arkası) doku yumuşatma/ayna sınırı iyileştirilmeli; basDuzelt seçeneğinin gerçek görüntülerle testi eklenmeli.

### ✅ Geçti: Arayüzü yeniden tasarla: açılır kapanır menü, istemeden ayar bozulmayan çubuklar
0_ekranlar_0..2 (tek göz simgeli açılır görünüm menüsü, akordeon başlıklar, çubuklarda -/+ ve sayı girişi) ve 5_cubuk_hareket_ayari_indirme_secenekleri.txt (dikey/çapraz kaydırmada ayar değişmez, sayfa 69→225 kayar, dokununca sıçramaz, geri/ileri al ve sayı yazma TAMAM).

### ✅ Geçti: Hareketler için hız ayarı verilebilir
0_ekranlar_1 3-6. kare (oynatıcıda 1x düğmesi ve Hareket ayarları içinde Hız çubuğu) ve 5_cubuk_hareket_ayari_indirme_secenekleri.txt ('TAMAM hız 2×').

### ✅ Geçti: İndirme seçenekleri için Mixamo'nun sunduğu seçenekler eklensin
0_ekranlar_2 1-2. kare (FBX, Görünüm/Skin, FPS), export.js (fbx, fbxu, dae), 5_cubuk_hareket_ayari_indirme_secenekleri.txt (gorsuz 250044, f24/f60, duzgun/degisken azaltma, T duruşlu FBX yükleme TAMAM) ve 9b_collada_glb_geri_acma_ek_ayarlar.txt (Collada geri açılıyor, sapma 0.00000).

### ✅ Geçti: Başka faydalı ayarlar varsa uygula
9b_collada_glb_geri_acma_ek_ayarlar.txt (hareket birleştirme, poz sabitleme, PNG, video mp4, GLB geri açma TAMAM) ve 0_ekranlar_0..1 (geri/ileri al, hazır yüzeyler, Godot Oyunda dene).

### ✅ Geçti: Her nesne için daha fazla hazır ve detaylı model ekle
1_cansiz_ve_hazir_0 (588 model içinde ara; Kraliyet tacı 15.976 üçgen, Gotik dolap 12.170 üçgen, Turuncu kas arabası 42.898 üçgen, kapılar, Kaplan 4.650 üçgen).

### ❌ Kaldı: Canlı ve cansız (kapı, dolap, taç, araba vb.) ikisini de detaylı incele
37 c_* cansız levhasının 35'i 'GORUNTU URETILEMEDI' (c_araba1..3, c_tac1..3, c_dolap1, c_kapi1 vb.); c_kapi2 ve c_dolap2'de 8 yön yok. 2_kapaklari_acik_c_dolap1'de üst sol çekmece yanındaki panelle yanlış birleşmiş ve horoz deseni arka duvarda kalmış; 2_kapaklari_acik_c_dolap2'de kapı açılınca arkada aynı kapının kopyası duruyor.

**Düzeltme:** Cansız fotoğraf testleri yeniden çalıştırılıp tüm levhalar üretilmeli; bulkap.js derz bölme ve parcala.js oyuk/kapak arka yüz mantığı dolap örneklerinde düzeltilmeli.

### ❌ Kaldı: Bütün ekran görüntülerini derle ve kontrol et
6_ekranlar.txt boş, c_* cansız levhalarının 35'i tamamen 'GORUNTU URETILEMEDI', c_kapi2 ve c_dolap2'de 8 yön levhası eksik.

**Düzeltme:** Eksik test/ekran çıktıları (özellikle c_* cansız grubu ve 6_ekranlar.txt) eksiksiz üretilip yeniden denetlenmeli.

### ✅ Geçti: Hesap ve sınır yok, ücretsiz, dış servis yok
Kod farkında hesap, ücret veya sınır isteyen API yok; hazir.js ücretsiz/hesapsız GitHub Pages statik dosyalarını kullanıyor.

## Görüntüler
- **c_araba1..c_telefon1 (35 levha) ** (1/10): 35 cansız levhasında (c_araba1-3, c_ayakkabi1, c_bisiklet1, c_buzdolabi1, c_canta1, c_caydan1, c_cekmece1, c_dolap1, c_dolap3, c_ev1, c_firin1, c_gemi1, c_gitar1, c_gramofon1, c_kamera1, c_kapi1, c_kitap1, c_koltuk1, c_kupa1, c_lamba1, c_masa1, c_moto1, c_radyo1, c_saat1, c_sandalye1-2, c_sandik1, c_sise1, c_suv1, c_tac1-3, c_telefon1) ortada ve sağda kırmızı 'GORUNTU URETILEMEDI' yazıyor.
- **taze_kaplumbaga** (2/10): Dört ayaklı tanınmış ama modelde belirgin kafa ve bacak yok; 90°, 135°, 270° erimiş kabuk topu, 180°-225° arkada beyaz sivri çıkıntı.
- **2_kapaklari_acik_c_dolap1** (2/10): Üst sol çekmece yanındaki orta panelle birlikte açılmış; alt soldaki horoz deseni çekmeceden kopup arka duvarda kalmış; çekmece kasaları kaba düz beyaz.
- **fincan** (3/10): 90°, 135°, 180°, 225°, 270° açılarda fincan dik değil eğik/devrilmiş duruyor; tabak altı kambur midye kabuğu gibi erimiş, kulp ve kaşık arkada erimiş.
- **heli6** (3/10): Pervane palleri neredeyse tamamen yok/kesik; kuyruk pervanesi yok ve kuyruk bomu yamulmuş (0°, 90°, 135°, 180°); iniş kızakları erimiş.
- **minibus5** (3/10): Ön yarısı tamamen kesik/kütleşmiş, ön tekerlekler yok; 135°-180° ön cam yerine bozuk sarı-gri kütük. Uygulamada tekerlek sayısı 0.
- **2_kapaklari_acik_c_dolap2** (3/10): Kapı açılınca içeride aynı oymalı kapının kopyası duruyor (gerçek boş dolap içi yok); sağ yan yüz bulanık ahşap lekesi.
- **aslan6** (4/10): 0°, 180°, 225°, 315° açılarda sol arka bacak tamamen eksik; 90° ve 135° açılarda yüz/yele yan profilde şişip bulanıklaşmış.
- **c_kapi2** (4/10): 8 yön görünümü 'GORUNTU URETILEMEDI'; orta karede kapı kenarları ve alt kısmı hafif pürüzlü düz levha.
- **c_dolap2** (4/10): 8 yön görünümü 'GORUNTU URETILEMEDI'; orta karede üstteki '26.000 üçgen' yazısı modelin tepesine yakın/biniyor.
- **insan4** (5/10): Kafa tepesinde fotoğraf kalıntısı anten/diken bütün açılarda (0°-315°) duruyor; orta Bekleme karesinde sağ kol ve el gövde içine girmiş.
- **ucak3** (5/10): 180° ve 225° açılarda gövde yazısı bulanık ve bozuk; iniş takımları erimiş, 270° motorlar asimetrik mavi leke.
- **z_godot_oyna_bolumu** (5/10): Araba 1. karede ön cam/tavan beyaz patlamış, 2. karede arka çok bulanık. Köpek 3. karede kafa/yüz ağır bulanık ve yamulmuş.
- **kopek3** (6/10): 0°, 45°, 180°-315° kürk ve gövde iyi; 90° düzleşmiş, 135° açıda kafa ve kulak bulanık-erimiş.
- **rex4** (6/10): Kafa, gövde ve ayaklar tutarlı; ancak ayak altında dikdörtgen kaide kalmış ve kuyruk ucunda pembe-beyaz çapak/arka plan kalıntısı var.
- **golfA** (7/10): 0°-45°-315° iyi; ön cam/tavan aşırı parlak beyaz (45°, 90°, 135°), arka taraf (180°, 225°, 270°) bulanık ve farlar silik.
- **kamyon2** (7/10): 0°, 45°, 180°, 315° çok iyi ve yazılar okunuyor; 225° ve 270° arka kapılar bulanık ve içe çökmüş.
- **otobus4** (7/10): 0°, 45°, 180°, 225° düzgün; 90° ve 135° arka yüz tamamen bulanık koyu leke. Uygulamada yalnız 2 teker dönüyor.
- **trex35** (7/10): Kafa, dişler ve bacaklar 0°-315° gayet tutarlı; kuyruk kısa/güdük, 270° arka kısım biraz kalın.
- **1_cansiz_ve_hazir_0..2** (7/10): Hazır modeller detaylı; 0'da arama placeholder'ı ('588 model içinde ar') ve 'Kapı ve pen...' kesik; 2'de 5. karede '1 parça bulundu.' tostu listenin üstüne biniyor.
- **taze_koltuk** (8/10): 0°-90°-270°-315° bacak ve kolçaklar temiz; 180° ve 225° arka kumaş tahmini ve üst taç oyması düzleşmiş.
- **0_ekranlar_0..2** (8/10): Arayüz düzenli; 0_ekranlar_0 2. karede üstte kesik metin, 4. karede alt yazı kesik; 0_ekranlar_2 4. karede açılır menüde 'Işık' seçenekleri kesik.

## Ek bulgular
- **yuksek:** 9c_yazi_ve_kutuphane_hareketleri.txt hayvan ve cansız kütüphanesi kontrolü sırasında tarayıcı/sayfa kapandı ve test çöktü. (9c_yazi_ve_kutuphane_hareketleri.txt: 'human 403' sonrası 'page.evaluate: Target page, context or browser has been closed'.)
- **yuksek:** 37 cansız fotoğraf levhasının 35'i hiç üretilememiş, kalan 2'sinde 8 yön görünümü yok. (c_araba1..c_telefon1 levhalarında 'GORUNTU URETILEMEDI'; c_kapi2 ve c_dolap2 sağ yarısı 'GORUNTU URETILEMEDI'.)
- **yuksek:** Fotograftan dolapta otomatik çekmece/kapak ayırma bozuk çalışıyor. (2_kapaklari_acik_c_dolap1 (orta panel çekmeceyle çıkmış, horoz deseni duvarda kalmış) ve 2_kapaklari_acik_c_dolap2 (kapı arkasında çift kapak kopyası).)
- **yuksek:** Dolap fotoğrafında yanlışlıkla 'Kapı olarak kuruldu.' mesajı çıkıyor. (8_foto_kapi_dolap.txt: c_dolap2 {et:'dolap', tost:'Kapı olarak kuruldu.'}.)
- **orta:** GLB geri açıldığında bazı hazır modellerin türü kayboluyor ve hareket sayısı değişiyor. (9b_collada_glb_geri_acma_ek_ayarlar.txt: 'Turuncu kas arabası ... tur undefined hareket 4→5', 'Gotik dolap ... tur undefined'.)
- **orta:** Test çıktısında birden çok Three.js kopyası ve eski API uyarısı var. (9b_collada_glb_geri_acma_ek_ayarlar.txt: 'THREE.WARNING: Multiple instances of Three.js being imported.' ve 'THREE.ColladaLoader: Please access animations over scene.animations now.'.)
- **orta:** Hazır model test dosyası adına rağmen yalnız dolabı test ediyor; kapı, taç ve araba yok. (7_hazir_modeller_kapi_tac_dolap_araba.txt yalnız dolap kaydet/aç satırlarını içeriyor.)
- **orta:** Bazı araç fotoğraflarında tekerlekler eksik veya hiç bulunamıyor. (1_tanima_ve_hareket.txt: minibus5 teker:0, otobus4 teker:2.)
- **orta:** Hazır modeller ve hareket kütüphanesi GitHub Pages üzerinden indirildiği için ilk kullanımda internet bağlantısı gerektiriyor (ücret/hesap yok). (kaynak/src/hazir.js (kok GitHub Pages URL) ve 'Hazır modeller için internet gerekiyor'.)
- **dusuk:** Küçük telefon ekranında arama kutusu yer tutucu metni, grup seçici ve açılır görünüm menüsü taşma/kesilme yapıyor; tost mesajı hareket satırının üstüne biniyor. (1_cansiz_ve_hazir_0 1-3. kare ('588 model içinde ar', 'Kapı ve pen...'), 1_cansiz_ve_hazir_2 5. kare ('1 parça bulundu.' tostu), 0_ekranlar_2 4. kare ('Işık' kesik).)
- **dusuk:** 3_kaydet_ac_tur_degistir_disa_aktar.txt içinde fbxu (Unity), dae, godot, lod ve usd dışa aktarma biçimleri toplu testten geçirilmemiş. (3_kaydet_ac_tur_degistir_disa_aktar.txt yalnız glb, gltf, fbx, obj, stl, usdz listeliyor.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.