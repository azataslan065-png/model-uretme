# Gemini denetim raporu
24.12.2026 20:20 · sürüm `4ab5c6d` · gemini-helium

**2 geçti, 9 kaldı, 1 bakılamadı**

EN KÖTÜ 10 MODEL: 1) taze_dinozor (1/10, bitkiler gövdeye kaynamış, bacaklar yok) 2) taze_araba (1/10, iki araba ezilip birleşmiş) 3) aslan6 (2/10, arka bacak ve kuyruk eksik, yandan kâğıt gibi) 4) fincan (2/10, yana devrik, içi düz, kaşık erimiş) 5) minibus5 (3/10, ön tekerlekler yok, ön cam erimiş) 6) c_tac2 (3/10, taç yerine kapalı yumurta gibi) 7) c_telefon1 (3/10, ahize silinmiş, çanlar erimiş) 8) c_firin1 (4/10, yanlar yamuk, arka buruşuk) 9) taze_kamera (4/10, arkada ters nonaC yazısı ve ikinci objektif) 10) trex35 (4/10, ayaklar kesik). Olumlu ilerlemeler: 577 hazır model, Mixamo/indirme ayarları, çubuk koruması, Fırlat düğmesinin tamamen kaldırılması ve fil/kaplumbağa/kaplan/zürafa arka bacak yürüyüşü çalışıyor. Ancak kritik görsel kusurlar, tost bildiriminin düğmeyi kapatması, Hamburger/Satranç/Dürbün oyun eksikleri, 5c yanlış alarmları, otobüs/lokomotif eksikleri ve 404/kemik kaybı hataları nedeniyle genel sonuç KALDI.

## Şartlar
### ❌ Kaldı: 1. Yön: gövde, boyun, baş ve kuyruk aynı düz çizgide ve ileri bakar
5_durus_04 levhasında Mermer büst üstten görünümde ~27° yana dönük, Fok heykeli ~9° eğri, Kedi heykeli asimetrik/dönük, Özgürlük Heykeli açılı. Fotoğraf modellerinden kopek3'te baş tüm açılarda ve z_godot_oyna_bolumu'nde kalıcı yana dönük (135°'de yüzün yanı boş); fincan tüm açılarda yana devrik.

**Düzeltme:** Fotoğrafta başı yana bakan canlılarda kafa yönünü gövdeye hizalayacak düzeltme ya da uyarı ekle; heykel ve fincan taban/eksen hizalamasını iyileştir.

### ❌ Kaldı: 2. Yan duran nesne: araç, sandalye, ayakkabı, kutu eksene paralel durur, öne bakar
5_durus_07 ve 5_durus_09 levhalarında Klasik erkek ayakkabısı, Kız çocuk ayakkabısı ve İş botu ön görünümde (1. kare) yana bakıyor; çift ayakkabılar (Mor spor ayakkabı, Kırmızı topuklu ayakkabı) öne bakıyor. Fotoğraf modellerinden fincan yana yatık, c_firin1 90° ve 270° açılarda yamuk.

**Düzeltme:** Tek ayakkabı hazır modellerini diğerleriyle aynı öne bakacak eksene döndür; üstten çekilmiş fincan/kutu eğim düzeltmesini güçlendir.

### ❌ Kaldı: 3. Bütünlük: eksik, fazladan, kopuk, karışmış parça veya aynı modelde iki ayrı nesne yok
taze_araba (iki araba ezilip birleşmiş, tekerlek yok), taze_dinozor (bitkiler gövdeye kaynamış, bacaklar eriyip yok olmuş), aslan6 (arka bacaklar ve kuyruk eksik, 90°/270° kâğıt gibi ince), minibus5 (ön tekerlekler eksik), c_telefon1 (soldaki ahize silinmiş), c_tac2 (taç yerine kapalı yumurta gibi, haç ezilmiş), taze_kamera (135°/180°/225° arka yüzde ters nonaC yazısı ve ikinci objektif), heli6 (pervane kopuk, iniş takımı eksik), rex4 (altlık ayaklara kaynamış), trex35 (ayaklar kesik). Hazır modellerde: Konserve ve süt (5_durus_05, 3 nesne), Yol bariyeri ve koniler (5_durus_04), Matruşka bebekler (5_durus_07), Çay takımı (5_durus_09), Karpuzlu jöle (5_durus_05, yarık dilimler), Çekmeceli dolap (5_durus_03, yandan boş), Japon dükkanı (5_durus_03, yan duvar yarım).

**Düzeltme:** Çoklu/arka planı karışık fotoğraflarda (taze_araba, taze_dinozor) üretim öncesi uyarı ver; taç gibi içi boş nesnelerde tornaKur yerine başka yöntem kullan; taze_kamera arka yüzüne ön yüz aynalamasını kapat.

### ❌ Kaldı: 4. Hareket: uzuvlar gövdeye girmez, donuk hareket olmaz, ad ile hareket uyar
Olumlu: 5_yuruyen_canlilar ve 5_fil_ve_kaplumbaga_oyunda levhalarında fil, kaplan, zürafa, deve ve kaplumbağanın hem ön hem arka bacakları hareket ediyor; fil zıplamıyor. Kusurlar: 5_kosan_ve_kucuk_canlilar'da Kaplan ve Jaguar Dörtnala %75 karesinde bacaklar karın altında çok sıkışıp üst üste yaklaşıyor; Süslü deve semer püskülleri bacakla esniyor; 1_tanima_ve_hareket.txt'de otobus4 ve taze_araba teker:0, minibus5 teker:2; 4_oyun_kontrolleri_0'da Buharlı lokomotif GÜÇ tamken 0 km/sa; insan4 bekleme pozunda kollar gövdeye sıkışık bükülü.

**Düzeltme:** Dörtnala bel bükülmesini ve bacak açıklığını ayarla; otobüs/minibüs tekerlek tespitini geliştir; lokomotif testinde fren bırakılıp hareket doğrulansın; heykel/yemek kütüphanesindeki Zıplama/Takla seçeneklerini temizle.

### ❌ Kaldı: 5. Oyun denemesi: her nesne kendi işini yapar, Fırlat düğmesi yok
Olumlu: 4_oyun_kontrolleri_0..2, 5_fil_ve_kaplumbaga_oyunda, 6_nesne_denemesi_0..3 ve z_godot_oyna_bolumu levhalarının hiçbirinde Fırlat düğmesi yok; top, kılıç, bardak, lamba, koltuk, şapka, ayakkabı, el arabası, yangın söndürücü, aloe vera, karpuz zar, çalar saat, TV ve bovling çalışıyor. Kusurlar: 6_nesne_denemesi_2'de Hamburger'de Isır basılıyken ön görüntüde hiçbir ısırık/eksilme yok; Satranç takımı Kaldır/bırak tüm tahtayı taşlar yapışık havaya eğiyor; 6_nesne_denemesi_1'de Dürbün tek dev yuvarlak maske gösteriyor; 6_nesne_denemesi_3'te Dart tahtasında oklar zor seçiliyor; 4_oyun_kontrolleri_2'de Pervazlı oda kapısı BAK döndürülünce kamera kapıdan kopup boş yeşilliğe bakıyor; Ekskavatörde kepçe/kol düğmesi yok.

**Düzeltme:** Hamburger ısırık efektini görünür yönde uygula; satrançta taş oynatma ekle; dürbün maskesini çift daire yap; kapı oyun kamerasını nesneye kilitli tut; lokomotif kamerasını ön/arka açıya al.

### ❌ Kaldı: 6. 5c_durus_ve_yon_olcumu.txt ŞÜPHELİ satırlarının levhada tek tek kontrolü
577 modelde 73 ŞÜPHELİ satır incelendi. DOĞRU: Mermer büst (5_durus_04, 27° dönük), Fok heykeli (5_durus_04, 9° eğri), Konserve ve süt (5_durus_05, 3 ayrı nesne), Çay takımı (5_durus_09, dağınık parçalar). KISMEN DOĞRU (tasarım/asimetri): Kedi heykeli, Kobra heykeli (2 parça/sarmal), Özgürlük Heykeli (meşale kolu, 5_durus_04), Döküm soba ve Eski mikrofon (5_durus_06), Çekmeceli ofis masası (5_durus_09, çekmece asimetrisi, masa düz). YANLIŞ ALARM (yuvarlak nesne veya düz duran parçalı model): Doğum günü pastası (5_durus_05), Çiçekli taç (5_durus_09), Mikrodalga fırın (5_durus_07), Ofis yazıcısı (5_durus_08) ve düz duran diğer 59 satır (Ahşap hoparlör, Ahşap kova, Ahşap kuyruklu piyano, Ahşap masa, Ahşap merdiven, Ahşap radyo, Ahşap çekiç, Ansiklopedi takımı, Antika meç, Arp, Balta, Basketbol potası, Beyzbol sopası, Boru lamba, Dambıl, Dart tahtası, Deri bar taburesi, Deri evrak çantası, Desenli koltuk, Dürbün, El feneri, El radyosu, Güvenlik kamerası, Kaykay, Kurbağacık anahtarı, Kırmızı ekmek kızartma makinesi, Lastik çizme, Mavi ofis koltuğu, Mektuplu şişe, Metal çalışma masası, Moka demliği, Mızrak, Ocak, Okul sırası, Park bankı, Pirinç masa lambası, Pirinç vazo, Satranç takımı, Savaş çekici, Silindir şapka, Siyah kuyruklu piyano, Sokak lambası, Su şişesi, Süslü gürz, Süslü hançer ve kını, Süslü çerçeve, Tahta oyuncak tren, Teyp, Ukulele, Yangın musluğu, Yatık şarap fıçısı, Yemek masası takımı, Yeşil berjer, Yuvarlak metal gözlük, Yuvarlak yemek masası, Çekmeceli çalışma masası, Çiçekli vazo, Çöp kutusu, Ödül kupası, Şömine saati). 5c listesi ayrıca fotoğraf modellerini kapsamıyor.

**Düzeltme:** 5c ölçümünde yuvarlak nesneleri ve birbirine değen alt parçaları yanlış alarmdan ayır; aynı denetimi fotoğraf modellerine de uygula.

### ❌ Kaldı: 7. Arayüz yeniden tasarımı: açılır kapanır menü ve çubuk kaydırma koruması
0_ekranlar_0..2 ve 5_cubuk_hareket_ayari_indirme_secenekleri.txt açılır kapanır bölümleri, -/+ düğmelerini ve kaydırma korumasını doğruluyor. Ancak 1_cansiz_ve_hazir_2 ve 3_her_tur_kutuphane_0..1 görüntülerinde beyaz bildirim kutusu (tost) Oyunda dene düğmesini ve Hareket başlığını kapatıyor.

**Düzeltme:** Bildirim kutusunu (tost) üstte veya altta düğmeleri kapatmayacak bir konuma taşı.

### ✅ Geçti: 8. Hareket hızı, kütüphane, Mixamo yükleme ve indirme seçenekleri
0_ekranlar_1 (Hız 1x, Modelde 24, Kütüphane 403, Mixamo FBX/DAE/GLB/BVH/ZIP yükleme), 0_ekranlar_2 (Görünüm Skin, FPS, Kare azaltma), 5_cubuk_hareket_ayari_indirme_secenekleri.txt (hız 2×, 60>24 kare, azaltma, görünümsüz ve FBX geri yükleme TAMAM).

### ✅ Geçti: 9. Her nesne için daha fazla hazır ve detaylı model (canlı ve cansız)
1_cansiz_ve_hazir_0 (577 model, Kraliyet tacı 15.976 üçgen, Gotik dolap 12.170 üçgen), 5b_yuruyus_ve_fil_testi.txt (n:577) ve 5_durus_00..09 levhaları.

### ❌ Kaldı: 10. Kaydet/aç, dışa aktarma biçimleri ve test kararlılığı
3_kaydet_ac_tur_degistir_disa_aktar.txt içinde glb/gltf/fbx/obj/stl/usdz dolu ancak kopek3 tür değişimi sonrası kemik sayısı 31'den 27'ye düşüyor; 9b_collada_glb_geri_acma_ek_ayarlar.txt içinde Turuncu kas arabası GLB geri açılışında hareket 4→5 oluyor, ayrıca Multiple instances of Three.js uyarısı var; 5b_yuruyus_ve_fil_testi.txt içinde 404 (Not Found) hatası loglanmış.

**Düzeltme:** Tür değiştirip dönünce kemik kaybını ve GLB geri açılışındaki ekstra klip üretimini düzelt; 404 veren kaynağı ve çift Three.js paketlemesini temizle.

### ❔ Bakılamadı: 11. Dış servis, hesap ve sınır olmadan ücretsiz çalışma
Sunulan test çıktılarında ağ trafiğinin tamamen yerel kaldığını veya dış servis çağrısı olmadığını doğrulayan bir ağ günlüğü yok (5b'de yalnızca 404 hatası görünüyor).

### ❌ Kaldı: 12. Tüm hataların denetimle birlikte ortadan kaldırılması
taze_dinozor, taze_araba, aslan6, fincan, c_tac2, c_telefon1, minibus5, taze_kamera modellerindeki kusurlar ile oyun denemesi, arayüz ve konsol uyarıları henüz açık.

## Görüntüler
- **taze_dinozor** (1/10): Bitkiler gövdeye kaynamış, bacaklar eriyip yok olmuş, arka açı yeşil kaya gibi.
- **taze_araba** (1/10): Fotoğraftaki iki araba birbirine yapışıp yassılaşmış, tekerlek yok.
- **aslan6** (2/10): Arka bacaklar ve kuyruk eksik; 90° ve 270° açılarda kâğıt gibi ince.
- **fincan** (2/10): Fincan tüm açılarda yana devrik, içi dolu/düz, kaşık ve kulp erimiş.
- **minibus5** (3/10): Ön tekerlekler eksik (teker:2), ön kısım havada ve ön cam erimiş çizgiler gibi.
- **c_tac2** (3/10): Taç yerine kapalı yumurta/kavanoz gibi kurulmuş, tepedeki haç ezilmiş.
- **c_telefon1** (3/10): Soldaki ayrı ahize tamamen silinmiş, çanlar erimiş, arka yüz düz karanlık kutu.
- **c_firin1** (4/10): 90° ve 270° açılarda yamuk levha gibi, arka yüz buruşuk ve koyu.
- **taze_kamera** (4/10): 135°, 180° ve 225° arka yüzde ikinci objektif kapağı ve ters nonaC yazısı var.
- **trex35** (4/10): Ayaklar/alt bacaklar kesik ve havada, kuyruk çok kısa.
- **heli6** (4/10): Ana pervane palaları kopuk/parçalı, iniş takımı eksik, ön/arka yüz erimiş.
- **kopek3** (5/10): Baş tüm açılarda ve Godot'da yana dönük; 135° açısında yüzün yanı boş/bulanık.
- **c_araba2** (5/10): 180°-270° ön yüz yapay ve bulanık çizilmiş, ön cam ve tekerlek kenarları çamurlu.
- **c_canta1** (5/10): 90° ve 270° profiller üçgen çadır gibi, sap bağlantıları tırtıklı/kopuk.
- **rex4** (5/10): Altlık/kaide ayaklara kaynamış, kuyruk ucunda pembe artık leke var.
- **ucak3** (5/10): İniş takımı erimiş, 180°/225° yazılar silik, kanat ve motor bağlantıları dalgalı.
- **6_nesne_denemesi_2** (5/10): Hamburger'de Isır görünmüyor; satranç tüm tahtayı taşlar yapışık eğiyor.
- **c_dolap1** (6/10): Çekmeceler açılıyor (2_kapaklari_acik_c_dolap1), ancak yan ve arka yüzde silik kulp/horoz gölgesi var.
- **c_dolap2** (6/10): Kapak açılıyor, ancak yan yüzler çok bulanık ve üst kısımda şişkin leke var.
- **c_lamba1** (6/10): Torna yüzünden köşeli gövde yuvarlaklaşmış, üst askı halkası kalın şişe boynu gibi.
- **golfA** (6/10): Biçim ve 4 teker iyi; ön/arka camlar bulanık gri ve arka stoplar düz çizim.
- **otobus4** (6/10): Gövde temiz ama tekerlekler bulunamadı (teker:0), arka yüz karanlık ve bulanık.
- **5_kosan_ve_kucuk_canlilar** (6/10): Fil koşarken zıplamıyor; kaplan ve jaguar dörtnala %75'te bacaklar karın altında çok sıkışık.
- **4_oyun_kontrolleri_0** (6/10): Araba ve motosiklet iyi; lokomotif yan açı ve 0 km/sa, ekskavatörde kol düğmesi yok.
- **4_oyun_kontrolleri_2** (6/10): İnsan, köpek, ördek iyi; kapıda BAK hareketiyle kamera boş yeşilliğe dönüyor.
- **6_nesne_denemesi_1** (6/10): Koltuk, şapka, ayakkabı, el arabası iyi; dürbün tek dev yuvarlak maske.
- **1_cansiz_ve_hazir_2** (6/10): Dolap/çekmece tanıma çalışıyor ancak tost bildirimi Oyunda dene düğmesini kapatıyor.
- **z_godot_oyna_bolumu** (6/10): Arabanın arka yüzü bulanık; köpek ileri giderken başı yana dönük.
- **c_gramofon1** (7/10): Genel biçim ve boru iyi, ancak yan kurma kolu eksik.
- **c_kapi2** (7/10): Kanat düzgün açılıyor, arka yüz önün birebir aynası; bildirim kutusu düğmeyi kapatıyor.
- **insan4** (7/10): İskelet ve oranlar temiz; bekleme pozunda kollar gövdeye sıkışık bükülüyor.
- **kamyon2** (7/10): MTC yazısı dört açıdan okunaklı ve 6 tekerlek var; kabin tavanı patlak, arka kapak bulanık.
- **5_yuruyen_canlilar** (7/10): Fil, kaplan, zürafa, deve ve kaplumbağanın arka bacakları çalışıyor; deve püskülleri hafif esniyor.
- **6_nesne_denemesi_3** (7/10): Zar, saat, TV ve bovling iyi; dart tahtasında oklar zor seçiliyor.
- **3_her_tur_kutuphane_0** (7/10): Tost bildirimi düğmelerin üstüne biniyor; kütüphane hareket ekleme çalışıyor.
- **3_her_tur_kutuphane_1** (7/10): Tost bildirimi düğmelerin üstüne biniyor; taç/heykel/muz için zıplama gibi seçenekler var.
- **c_koltuk1** (8/10): 4 ayak ayrı ve sağlam, kolçaklar düzgün; yan açılarda hafif doku yumuşaması.
- **taze_koltuk** (8/10): Genel geometri ve bacaklar başarılı; arka minderde hafif doku dağılması.
- **5_fil_ve_kaplumbaga_oyunda** (8/10): Zıpla ve Fırlat yok, türe özel düğmeler ve arka bacak yürüyüşü düzgün.
- **4_oyun_kontrolleri_1** (8/10): Uçak, helikopter, gemi ve köpek balığı kontrolleri ve hareketleri uyumlu.
- **6_nesne_denemesi_0** (8/10): Top, kılıç, bardak, lamba, gitar çalışıyor ve Fırlat yok; bardak içi mor/düz.

## Ek bulgular
- **yuksek:** Beyaz bildirim kutusu (tost) Oyunda dene düğmesini kapatıyor. (1_cansiz_ve_hazir_2, 3_her_tur_kutuphane_0 ve 3_her_tur_kutuphane_1 görüntülerinde bildirim kutusu Hareket başlığı ve Oyunda dene düğmesinin doğrudan üstüne biniyor.)
- **orta:** Kütüphane süzgeç etiketi cansız ve hayvanlarda İnsan / robot olarak görünüyor. (9c_yazi_ve_kutuphane_hareketleri.txt içinde esya, dort, tas, dino, kus, balik, orumcek, yapi, yemek, bitki satırlarında İnsan / robot yazıyor.)
- **orta:** Test sırasında 404 kaynağı ve çift Three.js uyarısı var. (5b_yuruyus_ve_fil_testi.txt: Failed to load resource 404; 9b_collada_glb_geri_acma_ek_ayarlar.txt: Multiple instances of Three.js being imported.)
- **orta:** Bazı hazır modeller siyah önizleme zemininde neredeyse görünmüyor. (5_durus_00 Cehennem kurdu, 5_durus_04 Viktorya sokak lambası ve T-Rex iskeleti, 5_durus_07 Kupa bardak ve Klavye, 5_durus_08 Oyun kumandası.)
- **dusuk:** GLB ve tür değiştirme sonrası kemik/hareket sayısı tutarsız. (3_kaydet_ac_tur_degistir_disa_aktar.txt: kopek3 kemik 31→27; 9b_collada_glb_geri_acma_ek_ayarlar.txt: Turuncu kas arabası hareket 4→5.)
- **dusuk:** Kaydedilen renk/ad ve iç etiket uyumsuzluğu. (Mor spor ayakkabı (6_nesne_denemesi_1, 5_durus_07) açık pembe görünüyor; 4_godot.txt içinde Yavru köpek ham klip adları Otlama, Kükreme (arayüzde Havlama, Koklama).)
- **dusuk:** Üret ekranında kaydırma ve Çizim sekmesinde küçük kırpılma var. (0_ekranlar_0 2. karede üst metin satırı yarım kesik, 4. karede Çizmeye başla düğmesi altında kırpılmış öğe görünüyor.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.