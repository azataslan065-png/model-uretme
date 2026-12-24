# Gemini denetim raporu
25.12.2026 01:08 · sürüm `e4714b3` · gemini-3.8-flash

**5 geçti, 3 kaldı, 0 bakılamadı**

En kötü 10 model: 1. taze_dinozor (kopuk kafa, balık sanılıp yüzdürülmüş), 2. trex35 (bacaklar erimiş yarım gövde), 3. yeni_motor_minibus5 (ön yüz parçalanmış), 4. yeni_motor_otobus4 (delik deşik gövde, 0 teker), 5. Konserve ve süt (3 ayrı parça tek modelde), 6. c_telefon1 (ahize havada asılı kopuk), 7. fincan (kaşık eriyip yapışmış), 8. rex4 (ayaklık tahtası gövdeye yapışık), 9. otobus4 (kutu gibi basık, 0 teker), 10. c_firin1 (arkası yastık gibi şişkin). Mixamo hareketleri, hız ayarı, indirme seçenekleri, arayüz çubuk kilidi, filin zıplamaması ve nesneye özel oyun kontrolleri (bardak dökme, kılıç savurma vb.) başarıyla tamamlanmış ve testleri geçmiştir. Ancak 5c ölçümündeki eğik duran modeller (Özgürlük Heykeli 48°, Taç -81°), çoklu nesneler ve eksik fotoğraflardan üretilen modellerdeki erimeler henüz tam çözülmemiştir.

## Şartlar
### ✅ Geçti: Mixamo hareketleri, hız ayarı ve indirme seçenekleri
5_cubuk_hareket_ayari_indirme_secenekleri.txt (hız 2x, kütüphane 403 hareket, FBX/Collada/GLB dışa aktarma) ve 0_ekranlar_1.jpg

### ✅ Geçti: Arayüzün yenilenmesi ve ayar çubuklarının kazara kaymasının önlenmesi
5_cubuk_hareket_ayari_indirme_secenekleri.txt (dikey kaydırmada ayar değişmez, dokununca sıçramaz) ve 0_ekranlar_0.jpg açılır menüler

### ✅ Geçti: Cansız nesnelerin modellenmesi ve oynar parçaları (kapı, dolap, taç, araba)
9_fotograftan_dolapta_kapi_cekmece_bulma.txt (çekmece ve kapı algılama), 1_cansiz_ve_hazir_0.jpg, 2_kapaklari_acik_c_dolap1.jpg

### ✅ Geçti: Canlıların doğal temposu, filin zıplamaması, yürüyüş davranışları
5b_yuruyus_ve_fil_testi.txt (fil adım 1.9 sn, zıplama yok; kaplumbağa 3.0 sn; jaguar dörtnala 0.48 sn), 5_fil_ve_kaplumbaga_oyunda.jpg

### ✅ Geçti: Oyun kontrollerinde nesneye özel işlevler ve Fırlat düğmesinin kaldırılması
6_nesne_denemesi_0.jpg (top şutla, kılıç savur, kupa doldur/boşalt, lamba yak, gitar çal); Fırlat düğmesi bulunmuyor

### ❌ Kaldı: Yön ve duruş düzgünlüğü (canlı ve cansızların eksene paralelliği)
5c_durus_ve_yon_olcumu.txt ve 5_durus levhaları: Özgürlük Heykeli 48°, Çiçekli taç -81°, Mermer büst 27° yana eğik ve dönük duruyor

**Düzeltme:** Modellerin merkez eksen tespiti iyileştirilmeli, 5c listesindeki heykeller ve taçlar ana eksene döndürülmeli

### ❌ Kaldı: Bütünlük ve tek nesne kuralı (kopuk, fazladan parça veya birleşik modeller olmaması)
5c_durus_ve_yon_olcumu.txt: Konserve ve süt 3 parça, Yemek masası takımı 3 parça, Kobra heykeli 2 parça; yeni_motor_c_telefon1 ahize havada asılı

**Düzeltme:** Çoklu nesne içeren fotoğraflar tekil parçaya bölünmeli veya ana nesne haricindekiler elenmeli; telefon ahizesi gövdeye bağlanmalı

### ❌ Kaldı: Fotoğraftan üretimde kafa, yüz ve görünmeyen yüzlerin hatasız çizilmesi
taze_dinozor.jpg (sadece kafa var, balik teshisi koyulup yuzdurulmus), trex35.jpg (yarim govde erimis), yeni_motor_minibus5.jpg (on taraf parcalanmis)

**Düzeltme:** Eksik ve kesik fotoğraflar için gövde tamamlama veya kullanıcıya uyarı verme mekanizması getirilmeli; sınıflandırma eşiği yükseltilmeli

## Görüntüler
- **taze_dinozor** (1/10): Gövdesiz kopuk kafa; balık türü atanmış ve yüzme hareketi verilmiş.
- **trex35** (2/10): Gövdenin altı ve bacaklar tamamen erimiş ve kesik; arkası deforme.
- **yeni_motor_minibus5** (2/10): Ön ve sağ yan yüzey tamamen çökmüş, yırtılmış ve erimiş.
- **yeni_motor_otobus4** (2/10): Tekerlekler algılanamamış (0 teker), gövdenin sağ yanı ve tavanı delik deşik.
- **rex4** (3/10): Fotoğraftaki ahşap kaide/ayaklık dinozorun ayağına yapışıp model parçası olmuş.
- **c_telefon1** (3/10): Ahize gövdeden kopuk biçimde sol yanda havada asılı duruyor.
- **fincan** (3/10): Kaşık tabağa ve fincana eriyik halde yapışmış, tabak kenarları dalgalı ve basık.
- **otobus4** (3/10): Tekerlekler hiç çıkarılamamış (0 teker), kasa blok halinde duruyor.
- **c_firin1** (4/10): Mikrodalganın arka gövdesi köşeli metal yerine şişkin ve yastık gibi yuvarlatılmış.
- **aslan6** (4/10): Fotoğrafta arka bacaklar kesik olduğu için arka taraf eksik ve erimiş kalmış.
- **yeni_motor_c_telefon1** (4/10): Ahize parça olarak havada asılı duruyor ve gövdeye kordonla bağlı değil.
- **yeni_motor_fincan** (4/10): Kaşık tabağın kenarına eriyerek kaynamış ve formu bozulmuş.
- **minibus5** (4/10): Ön tekerlekler algılanamadığı için sadece 2 tekerlekli çıkarılmış.
- **golfA** (7/10): Tekerlekler ve sürüş hareketleri çalışıyor, tavan ve arka cam hafif dalgalı.
- **kopek3** (7/10): Duruş ve hareketler uyumlu, başı fotoğraftaki gibi hafif sağa eğik kalmış.
- **c_canta1** (7/10): Kulplar gövdeye yapışmadan ayrılmış, taban hafif basık.
- **c_koltuk1** (7/10): Bacaklar ve sırtlık boşlukları temiz ayrılmış.
- **kamyon2** (7/10): 6 tekerlekli yürür aksam kurulmuş, kupa köşeleri hafif erimiş.
- **ucak3** (7/10): Gövde ve kanatlar eksene oturtulmuş, kuyruk hafif asimetrik.
- **heli6** (7/10): Üst pervane ayrılmış ve dönüyor, iniş ayakları gövdeye yapışık.
- **yeni_motor_heli6** (7/10): Kuyruk pervanesi eksik, ana gövde formu başarılı.
- **taze_kamera** (7/10): Lens ve deklanşör yerleşimi oturmuş, arka ekran hafif bombeli.
- **c_kapi2** (8/10): Düzgün; pervaz ve kapı kanadı başarıyla ayrılmış, açılma hareketi verilebiliyor.
- **yeni_motor_golfA** (8/10): Hızlı motora göre yüzey kalitesi ve doku keskinliği daha yüksek, geometrisi temiz.
- **yeni_motor_kopek3** (8/10): Tüy dokusu ve duruş net, anatomik hatlar hızlı motora göre daha başarılı.
- **c_dolap1** (8/10): 4 çekmece başarıyla ayrılmış ve öne doğru açılıyor.
- **c_dolap2** (8/10): Kapak açılma ekseni ve gövde bütünlüğü temiz.
- **c_lamba1** (8/10): Dönel simetri ve cam detayları düzgün.
- **yeni_motor_c_lamba1** (8/10): Gövde ve tepe halkası temiz modellenmiş.
- **yeni_motor_c_canta1** (8/10): Deri dokusu ve dikiş yerleri temiz.
- **yeni_motor_c_koltuk1** (8/10): Ahşap kavisleri ve minder formu başarılı.
- **insan4** (8/10): 67 kemikli insan rigi eksiksiz bağlanmış, uzuv oranları düzgün.
- **yeni_motor_insan4** (8/10): Doku ve eklem ayrışması temiz.
- **yeni_motor_kamyon2** (8/10): Dorse ve kupa çizgileri belirgin, tekerlek yuvaları daha düzgün.
- **yeni_motor_ucak3** (8/10): Kanat profilleri ve United yazısı net.
- **c_gramofon1** (8/10): Boru ve gövde ayrımı başarılı, plaka yüzeyi düzgün.
- **yeni_motor_c_gramofon1** (8/10): Pirinç boru kavisleri ve dokusu temiz.
- **c_tac2** (9/10): Torna sistemi ile dairesel simetri kusursuz oturtulmuş.
- **yeni_motor_c_tac2** (9/10): Kabartmalar ve doku yerleşimi yüksek kalitede.

## Ek bulgular
- **yuksek:** 5c şüpheli listesindeki yön ve simetri sapmaları doğrulandı: Özgürlük Heykeli 48°, Mermer büst 27°, Çiçekli taç -81° eksen dışı; Konserve ve süt ile Yemek masası çok parçalı. (5c_durus_ve_yon_olcumu.txt ve 5_durus_04/05/09.jpg levhaları)
- **yuksek:** Yeni motor (yüksek ayar) çalıştığında konsolda 404 kaynak yükleme hataları veriyor. (1b_yeni_motor.txt satır 1, 6, 9, 12: [k] Failed to load resource: the server responded with a status of 404 (Not Found))
- **orta:** Fotoğrafta gövdesi olmayan baş fotoğrafları (taze_dinozor) otomatik olarak balık türüne atanıp yüzdürülüyor, tür tespiti hatalı sonuç üretiyor. (1_tanima_ve_hareket.txt: taze_dinozor tur:balik rig:balik; goruntu: taze_dinozor.jpg)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.