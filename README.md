# Gemini denetim raporu
25.12.2026 07:02 · sürüm `0ab5e4b` · gemini-3.6-flash

**4 geçti, 1 kaldı, 0 bakılamadı**

En kötü 10 model: taze_ayakkabi, taze_dinozor, c_telefon1, fincan, Özgürlük Heykeli, Mermer büst, Çiçekli taç, c_gramofon1, rex4, kamyon2. Arayüz yenilemesi, hız/indirme ayarları, cansız/canlı özel hareketleri ve Fırlat butonunun kaldırılması gereksinimleri başarıyla sağlanmış fakat bazı modellerde duruş açısı ve tanıma hataları bulunmaktadır.

## Şartlar
### ✅ Geçti: Mixamo hareketlerinin yüklenmesi, hız ayarı ve indirme seçeneklerinin eklenmesi
5_cubuk_hareket_ayari_indirme_secenekleri.txt (TAMAM hız 2x, TAMAM FBX/GLB/Unity indirme) ve 0_ekranlar_1.jpg

### ✅ Geçti: Arayüzün açılır kapanır menülerle yenilenmesi ve çubuk kilit koruması
5_cubuk_hareket_ayari_indirme_secenekleri.txt (TAMAM dikey kaydırmada ayar değişmez) ve 0_ekranlar_0.jpg

### ✅ Geçti: Cansız nesneler (kapı, dolap, taç, araba) ve canlılar (fil, kaplumbağa) için detaylı kontrol ve hareket uyarclaması
5b_yuruyus_ve_fil_testi.txt, 7_hazir_modeller_kapi_tac_dolap_araba.txt ve 5_fil_ve_kaplumbaga_oyunda.jpg

### ❌ Kaldı: Duruş ve yön simetrisi (Gövde, baş, boyun aynı eksende ileri bakmalı)
5c_durus_ve_yon_olcumu.txt ve 5_durus_04.jpg (Özgürlük Heykeli 48°, Mermer büst 27°, Çiçekli taç -81° yana dönük)

### ✅ Geçti: Fırlat düğmesinin kaldırılması ve nesneye özel oyun deneme kontrolleri
5d_nesne_denemeleri.txt ve 6_nesne_denemesi_0.jpg (Kılıçta Savur, Bardakta Doldur/Boşalt, Topta Şut/Yuvarla butonları mevcut)

## Görüntüler
- **taze_ayakkabi.jpg** (2/10): Ayakkabı fotoğrafından insan (çocuk) modeli üretilmiş ve human rig atanmış.
- **taze_dinozor.jpg** (3/10): Kafa ve boyun bölgesinde çift katmanlı erime ve ağ yapısında bozulma var.
- **c_telefon1.jpg** (5/10): Telefon ahizesi ana gövdeden ayrı duruyor (asıl fotoğrafta kesik durmasından kaynaklı).
- **rex4.jpg** (5/10): Modelin altındaki stant kaidesi dinozorun ayaklarına yapışık kalmış.
- **fincan.jpg** (6/10): Fincan altındaki tabak ve kaşık birleşimi arka açılarda hafif deforme görünüyor.
- **c_gramofon1.jpg** (6/10): Gramofon hunisinin arka yüzeyinde doku kayması ve hafif çift görünüm var.
- **yeni_motor_aslan6.jpg** (7/10): Model genel olarak iyi ancak arka kalça kısmında hafif doku erimesi mevcut.
- **taze_kamera.jpg** (7/10): Kamera gövdesinin arka açılardaki detayları fotoğrafta görünmediği için kütleştirilmiş.

## Ek bulgular
- **yuksek:** taze_ayakkabi etiketli görsel yanlış sınıflandırılarak insan modeli üretmiş. (1_tanima_ve_hareket.txt satır 11 (taze_ayakkabi tur:insan, rig:human))
- **yuksek:** 5c testindeki bazı heykel ve eşya modellerinde eksen hizalama sapmaları var. (5c_durus_ve_yon_olcumu.txt (Özgürlük Heykeli 48°, Mermer büst 27°, Çiçekli taç -81° yana dönük))
- **orta:** taze_dinozor modelinde kafa/boyun çeperinde doku birleşimi bozuk. (Görüntü: taze_dinozor ve 1_tanima_ve_hareket.txt)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.