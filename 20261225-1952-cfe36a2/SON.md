# Gemini denetim raporu
25.12.2026 19:52 · sürüm `cfe36a2` · gemini-helium

**3 geçti, 8 kaldı, 0 bakılamadı**

EN KÖTÜ 10 MODEL: 1) taze_araba (2 araba kaynaşmış, teker:0) 2) taze_gitar (yumurta gibi bozuk, et:'') 3) taze_kedi (yüz/saç tamamen erimiş) 4) yeni_motor_c_telefon1 (ahize yok, ağızlık havada kopuk) 5) yeni_motor_aslan6 (yüz yana sünmüş, bacak havada) 6) yeni_motor_otobus4 (altta asfalt levhası, gövde bükük, teker:0) 7) aslan6 (hızlıda kağıt gibi ince) 8) taze_ordek (karında delik, hayalet yüz) 9) yeni_motor_kamyon2 (alt erimiş, yazı ters, şasi eğik) 10) yeni_motor_minibus5 (alt siyah çamur gibi erimiş, teker:0). GENEL SONUÇ: Arayüz, çubuk koruması, Mixamo/indirme seçenekleri, 577 hazır model, filin arka bacak yürüyüşü ve Fırlat'ın kaldırılması iyi durumda. Ancak hem Yüksek hem Hızlı fotoğraf motorları (özellikle taze_* fotoğraflarında) hâlâ ciddi erime, delik, kopuk parça, ters yazı ve yön sorunları üretiyor. Ayrıca 1b_yeni_motor'da sürekli 404 konsol hatası var ve 5_durus_04'te Kobra (2 ayrı heykel), Fok, Kedi heykeli, Mermer büst ile 5_durus_00'da Tilki/Öfkeli boğa yön/bütünlük kusurları mevcut. Bu hâliyle fotoğraf motoru ve bazı modeller onaydan KALDI.

## Şartlar
### ❌ Kaldı: 1. Yön (canlılarda gövde, boyun, baş, kuyruk düz çizgide ileri bakar mı?)
5_durus_00: Tilki ve Öfkeli boğa üstten bakışta yana kıvrık, Kırmızı japon balığı kuyruk kıvrık; 5_durus_04: Fok heykeli 9°, Kedi heykeli -9°, Mermer büst 27° yana dönük; kopek3, yeni_motor_kopek3 ve z_godot_oyna_bolumu: köpeğin başı hep yana dönük donmuş.

**Düzeltme:** Canlı baş/kuyruk hizalamasını ve 5_durus'taki eğik modelleri düzelt; yandan/çapraz bakan fotoğraftan gelen baş dönüşünü duruş pozuna sabitleme.

### ❌ Kaldı: 2. Yan duran nesne (araç, sandalye, ayakkabı, kutu eksene paralel mi?)
fincan (hızlı) eğik; yeni_motor_kamyon2 135°-225° şasi havaya yan yatmış; yeni_motor_c_telefon1 90°/270° üçgen takoz gibi yamuk; 5_durus_06 El feneri yan yatık; 4_oyun_kontrolleri_0 Buharlı lokomotif yan (90°) eksende gösteriliyor.

**Düzeltme:** Yüksek motorda araç/kutu zemin hizalamasını sabitle, fincan taban eğimini hızlı motorda düzelt, El fenerini dikleştir ve lokomotif oyun kamerasını arkaya al.

### ❌ Kaldı: 3. Bütünlük (eksik, fazla, kopuk parça veya aynı modelde iki ayrı nesne yok mu?)
taze_araba: 2 araba tek modele kaynaşmış; yeni_motor_c_telefon1 ve c_telefon1: ahize kayıp, yeni motorda ağızlık 270°'de havada kopuk; yeni_motor_c_lamba1: tepe kancası kopuk ve taban delik; yeni_motor_c_canta1: alt taban delik; taze_ordek: gövdede delik ve 270°'de hayalet yüz; yeni_motor_otobus4: altta dev delikli asfalt levhası; yeni_motor_fincan: kaşık tabak dışına kopuk; 5_durus_04: Kobra heykeli 2 ayrı kobra.

**Düzeltme:** Çoklu nesne/artık temizliğini ve ön maske onarımını güçlendir; telefon ahizesi gibi kopuk parçaları ayrı yakala veya uyar; Kobra heykelini tek modele indir.

### ❌ Kaldı: 4. Hareket (gövdeye girmeme, donuk olmama, ad-hareket uyumu, fil zıplamama ve arka bacaklar)?
5_fil_ve_kaplumbaga_oyunda ve 5_yuruyen_canlilar: Fil arka bacakları artık hareket ediyor ve Zıpla düğmesi yok (iyi). Ancak 5_yuruyen_canlilar Kaplumbağa ve 5_kosan_ve_kucuk_canlilar Tavuk yürümeleri neredeyse donuk; 1_cansiz_ve_hazir_2'de '1. çekmece açılır' seçiliyken 4 çekmece birden açık görünüyor.

**Düzeltme:** Kaplumbağa ve Tavuk yürüme genliğini artır; c_dolap1'de her çekmece klibinde yalnız ilgili çekmece açılsın.

### ❌ Kaldı: 5. Oyun denemesi (6_nesne_denemesi, her nesne kendi işini yapar, Fırlat yok)?
Fırlat düğmesi hiçbirinde yok; futbol, kılıç, bardak, lamba, gitar, koltuk, şapka, ayakkabı, el arabası, dürbün, söndürücü, aloe vera, dart, karpuz zar, saat, TV çalışıyor. Kusurlar: 6_nesne_denemesi_3 Bovling topu lobutları beyaz düz kutu ve topun içine gömülü; 4_oyun_kontrolleri_2 Pervazlı oda kapısında bakınca kamera boş çimene kaçıyor; 6_nesne_denemesi_2 Hamburger ısırığı keskin/yapay.

**Düzeltme:** Bovling lobutlarını topun önüne doğru ölçekle diz; kapı oyun modunda kamera dönüş sınırını koru; hamburger ısırığını yumuşat.

### ❌ Kaldı: 6. 5c_durus_ve_yon_olcumu.txt içindeki 74 ŞÜPHELİ satırın levhada tek tek doğrulanması
Doğru kusurlar (5_durus_04/05/09): Fok heykeli (9° dönük), Kedi heykeli (-9° dönük), Kobra heykeli (gerçekten 2 ayrı kobra), Mermer büst (27° dönük), Konserve ve süt (3 parça çoklu nesne). Adı gereği çoklu set olanlar: Ansiklopedi takımı, Lastik çizme, Süslü hançer ve kını, Yemek masası takımı, Çay takımı. Yanlış alarm (levhada düz, yuvarlak/asimetrik veya alt parça sayılmış): Özgürlük Heykeli (48°, kol pozu), Doğum günü pastası, Ahşap hoparlör/kova/piyano/masa/merdiven/radyo/çekiç, Antika meç, Arp, Balta, Basketbol potası, Beyzbol sopası, Boru lamba, Dambıl, Dart tahtası, Deri bar taburesi/evrak çantası, Desenli koltuk, Döküm soba, Dürbün, El radyosu, Eski mikrofon, Güvenlik kamerası, Kaykay, Kurbağacık anahtarı, Kırmızı ekmek kızartma makinesi, Mavi ofis koltuğu, Mektuplu şişe, Metal çalışma masası, Mikrodalga fırın (87°, panel asimetrisi), Moka demliği, Mızrak, Ocak, Ofis yazıcısı (-90°, tepsi), Okul sırası, Park bankı, Pirinç masa lambası/vazo, Satranç takımı, Savaş çekici, Silindir şapka, Siyah kuyruklu piyano, Sokak lambası, Su şişesi, Süslü gürz/çerçeve, Tahta oyuncak tren, Teyp, Ukulele, Yangın musluğu, Yatık şarap fıçısı, Yeşil berjer, Yuvarlak metal gözlük, Yuvarlak yemek masası, Çekmeceli ofis/çalışma masası, Çiçekli taç (-81°, yuvarlak), Çiçekli vazo, Çöp kutusu, Ödül kupası, Şömine saati. El feneri (5_durus_06) ayrıca yatık duruyor.

**Düzeltme:** Yön ölçümünü yuvarlak ve asimetrik eşyalarda yanlış alarm vermeyecek şekilde iyileştir; Fok, Kedi, Kobra ve Mermer büst kusurlarını gider.

### ❌ Kaldı: 7. Fotoğraf motoru Yüksek ayar (yeni_motor_*.jpg, Tripo kalitesi hedefi)?
yeni_motor_aslan6 (yüz sünmüş/bozuk, bacak havada, 225° çok ince), c_telefon1 (ahize yok, ağızlık kopuk, gövde yamuk), otobus4 (altında dev asfalt levhası, gövde bükük, teker:0), kamyon2 (alt siyah erimiş, MTC yazısı ters, şasi eğik), minibus5 (alt siyah erimiş, teker:0), fincan (kaşık kopuk), golfA (90°/270° siyah erimiş leke), c_firin1 (arka buruşuk ve yan yamuk), c_lamba1 (tepe kancası kopuk, taban delik), c_canta1 (taban delik). Kabul edilebilir: c_tac2, c_koltuk1, c_kapi2, ucak3.

**Düzeltme:** Yüksek motorun görünmeyen yüz, ince parça, araç yazısı aynalaması ve arka plan/asfalt temizleme adımlarını yeniden ele al.

### ❌ Kaldı: 8. Fotoğraf motoru Hızlı ayar (*.jpg ve taze_*.jpg)?
Taze testler başarısız: taze_araba (2 araba birleşmiş, teker:0), taze_gitar (yuvarlak yumurta gibi bozuk, et:''), taze_kedi (yüz ve saç tamamen erimiş, yanlış etiket 'oyuncak bebek'), taze_ordek (karında delik ve 270°'de hayalet yüz). Eskilerden aslan6 (90°/270° kağıt gibi ince), c_tac2 (haç kayıp), fincan (eğik ve erimiş), c_telefon1 (ahize yok).

**Düzeltme:** Çoklu nesne ve insan yüzü tanımayı düzelt; hızlı motorda ince 2B görünüm ve torna haç kaybını gider.

### ✅ Geçti: 9. Arayüz tasarımı (açılır kapanır menü, kaydırıcı çubukların kazara bozulmaması)?
0_ekranlar_0..2: Alt 5 sekme düzenli, açılır kapanır bölümler ve -/+ ile sayı kutusu var; 5_cubuk_hareket_ayari_indirme_secenekleri.txt: dikey/çapraz kaydırmada ayar değişmiyor, dokununca sıçramıyor, geri/ileri al ve sıfırla TAMAM.

### ✅ Geçti: 10. Hareket hızı ayarı, Mixamo hareket kütüphanesi ve indirme seçenekleri?
0_ekranlar_1 ve 0_ekranlar_2: 403 insan hareketi, Mixamo FBX/DAE/GLB/BVH/ZIP yükleme, hız 2x; 5_cubuk_hareket_ayari_indirme_secenekleri.txt: kol açıklığı, kırpma, tekrar, görünümsüz, FPS 24/60, kare azaltma, FBX geri yükleme ve T duruşu TAMAM; 3_kaydet_ac: 6 biçim TAMAM.

### ✅ Geçti: 11. Cansız ve hazır model çeşitliliği (kapı, dolap, taç, araba)?
1_cansiz_ve_hazir_0..2: 577 hazır model; 7_hazir_modeller ve 9_fotograftan_dolapta_kapi_cekmece_bulma: c_dolap1'de 4 çekmece, c_dolap2'de 1 kapak bulundu; 2_kapaklari_acik_c_dolap1 ve c_dolap2 görüntülerinde açılıyor.

## Görüntüler
- **taze_araba** (1/10): Hızlı ayar: fotoğrafta 2 araba var, ikisi tek modele kaynaşıp ezilmiş, teker:0.
- **aslan6** (2/10): Hızlı ayar: arka bacaklar fotoğrafta yok; 90° ve 270°'de kağıt gibi ince levha, 135°-225° kafa/yele düz ve bozuk.
- **taze_gitar** (2/10): Hızlı ayar: klasik gitar değil el/nesne fotoğrafı; model top/yumurta gibi şişkin ve tamamen uydurma, et:''.
- **taze_kedi** (2/10): Hızlı ayar: kedi değil cosplay kız ('oyuncak bebek' etiketi), yüz ve saçlar tamamen erimiş gri kütle.
- **yeni_motor_aslan6** (2/10): Yüksek ayar: arka bacak fotoğrafta yok; yüz/çene yana sünmüş köpek gibi bozulmuş, 180° ön bacak havada, 225° aşırı ince.
- **yeni_motor_c_telefon1** (2/10): Yüksek ayar: sol ahize tamamen yok, gövde yamuk üçgen takoz, 270°'de ağızlık gövdeden kopuk havada uçuyor.
- **yeni_motor_otobus4** (2/10): Yüksek ayar: altında dev delikli asfalt levhası yapışık, 90° gövde ortadan bükük, teker:0.
- **c_tac2** (3/10): Hızlı ayar: torna yüzünden tepedeki haç tamamen kaybolmuş, desen bozuk.
- **c_telefon1** (3/10): Hızlı ayar: fotoğraftaki sol ahize tamamen yok, yan ve arka kapkara.
- **fincan** (3/10): Hızlı ayar: fincan/tabak eğik, kaşık erimiş, kulp kopuk/bozuk.
- **taze_ordek** (3/10): Hızlı ayar: 0°/45°/180° gövdede delik, 270°'de ikinci hayalet yüz.
- **yeni_motor_kamyon2** (3/10): Yüksek ayar: dorse altları siyah erimiş, MTC yazısı ters (OTM gibi), 135°-225° şasi havada eğik.
- **yeni_motor_minibus5** (3/10): Yüksek ayar: ön kısım fotoğrafta yok; alt ve yanlar tamamen siyah çamur gibi erimiş, teker:0.
- **c_canta1** (4/10): Hızlı ayar: 90° ve 270°'de yanlar çadır gibi şişkin, saplar erimiş ve dikenli çıkıntılı.
- **c_firin1** (4/10): Hızlı ayar: yanlar çok ince/yamuk, arka yüz koyu mavi-mor buruşuk.
- **kopek3** (4/10): Hızlı ayar: 90°/135°'de yüz bulanık/leke, baş yana dönük donmuş.
- **minibus5** (4/10): Hızlı ayar: ön kısım fotoğrafta yok; yapay ön yüz bulanık ve erimiş.
- **yeni_motor_c_firin1** (4/10): Yüksek ayar: 90°/270° yanlar yamuk/dalgalı, arka yüz koyu ve buruşuk erimiş.
- **yeni_motor_fincan** (4/10): Yüksek ayar: kaşık tabak dışına kopuk/sarkık şerit olmuş, tabak kenarı erimiş, fincan beyaz lekeli.
- **yeni_motor_golfA** (4/10): Yüksek ayar: 90° ve 270°'de burun/yan tamamen siyah-gri erimiş leke.
- **yeni_motor_trex35** (4/10): Yüksek ayar: çok karanlık, 180°/225° sol bacak/kol erimiş ve kafa incelmiş.
- **c_araba2** (5/10): Hızlı ayar: görünmeyen ön yüz yapay çizilmiş, ön cam yamuk, arka/yan doku bulanık.
- **c_dolap1** (5/10): Hızlı ayar: 180° arka yüz mavi-gri lekeli, yan tutamaklar yamuk.
- **golfA** (5/10): Hızlı ayar: arka/yan doku bulanık ve gri lekeli.
- **heli6** (5/10): Hızlı ayar: pervaneler kırık/bükük, 90°/270° gövde dar.
- **insan4** (5/10): Hızlı ayar: tepe askı halkası sivri boynuz gibi, yan profil hafif bükük.
- **kamyon2** (5/10): Hızlı ayar: yan yazı bulanık ve bozuk, arka kapak bulanık.
- **otobus4** (5/10): Hızlı ayar: teker:0, arka yüz koyu ve bulanık.
- **trex35** (5/10): Hızlı ayar: pençe uçları koyu/eksik gibi, 270° bacaklar düz.
- **yeni_motor_c_canta1** (5/10): Yüksek ayar: 270°/315° alt taban delik/açık, saplar karışık, yan alt siyah lekeli.
- **yeni_motor_c_lamba1** (5/10): Yüksek ayar: tepe halkası kopuk ve yatay kanca gibi uzamış, 135°/180° taban delik.
- **yeni_motor_heli6** (5/10): Yüksek ayar: pervane yaprakları bükük/kopuk, alt iniş takımı erimiş.
- **yeni_motor_insan4** (5/10): Yüksek ayar: yan profiller kambur ve ince, tepe askı halkası beyaz boynuz gibi bükük.
- **yeni_motor_kopek3** (5/10): Yüksek ayar: 90° aşırı dar, 135°/180° yüz bulanık, 225°/315° sol göğüste büyük siyah delik.
- **1_cansiz_ve_hazir_2** (6/10): 4. ve 5. ekranda tost mesajları hareket adlarının üstünü kapatıyor; 4. ekranda '1. çekmece açılır' derken 4 çekmece birden açık.
- **2_kapaklari_acik_c_dolap1** (6/10): Orta çekmece kulpsuz düz kutu, yan çekmece iç kenarları çok ince.
- **5_durus_04** (6/10): Kobra heykeli 2 ayrı kobra; Fok heykeli, Kedi heykeli ve Mermer büst yana dönük; Kartal heykeli üstten yamuk.
- **6_nesne_denemesi_3** (6/10): Bovling lobutları düz beyaz kutu gibi topun içine gömülü; dart, zar, saat ve TV iyi.
- **c_dolap2** (6/10): Hızlı ayar: yan dokular dikey sünmüş ve bulanık.
- **c_gramofon1** (6/10): Hızlı ayar: kurma kolu kopuk/eksik, boru arkası düzensiz.
- **c_lamba1** (6/10): Hızlı ayar: üst halka kalınlaşmış/erimiş, taban biraz yuvarlak.
- **rex4** (6/10): Hızlı ayar: kuyrukta pembe arka plan artığı yapışık.
- **ucak3** (6/10): Hızlı ayar: 180°/225° UNITED yazısı ters ve bulanık.
- **yeni_motor_c_dolap2** (6/10): Yüksek ayar: yan yüzeyler dikey sünmüş ve bulanık, üst yanda garip kabartma.
- **yeni_motor_c_gramofon1** (6/10): Yüksek ayar: arka kol civarında gri/beyaz erimiş kütle, kurma kolu kopuk.
- **yeni_motor_rex4** (6/10): Yüksek ayar: kuyrukta pembe arka plan artığı yapışık, alt kaide kırık.
- **z_godot_oyna_bolumu** (6/10): Godot'da açılıyor ve direksiyon dönüyor ama Araba arkası bulanık, Köpek kafası hep yana dönük.
- **2_kapaklari_acik_c_dolap2** (7/10): Kapak açılıyor ama dolap içi boşluk karanlık/tek duvar gibi, üst kenar hafif kısa.
- **3_her_tur_kutuphane_0** (7/10): Eklendi tost mesajları alttaki hareket satırlarının üstüne biniyor.
- **3_her_tur_kutuphane_1** (7/10): Eklendi tost mesajları alt satırların üstünü kapatıyor; Muz ve Kedi heykeline kütüphane havada süzülme eklenmiş.
- **4_oyun_kontrolleri_0** (7/10): Buharlı lokomotif kameraya yan (90°) görünüyor; araba, motosiklet ve ekskavatör iyi.
- **4_oyun_kontrolleri_2** (7/10): Pervazlı oda kapısı 2. karede bakınca kamera boş çimene kaçmış, kapı kadrajdan çıkmış.
- **5_durus_00** (7/10): Tilki ve Öfkeli boğa üstten yana kıvrık; Kırmızı japon balığı kuyruk kıvrık.
- **5_durus_06** (7/10): El feneri yan yatık; Elektrikli süpürge hortumu karmaşık; Fotoğraf makinesi kayışı üstten taşık.
- **5_kosan_ve_kucuk_canlilar** (7/10): Fil zıplamıyor, Kaplan ve Jaguar dörtnala iyi; Tavuk yürümesi neredeyse donuk.
- **5_yuruyen_canlilar** (7/10): Fil, Kaplan, Deve ve Zürafa yürüyor; Kaplumbağa bacak hareketi çok az/donuk gibi.
- **c_kapi2** (7/10): Hızlı ayar: düz kanat kurulmuş, ön yüz arkaya birebir kopya ama temiz.
- **c_koltuk1** (7/10): Hızlı ayar: şekil ve ayaklar oldukça temiz ve sağlam.
- **yeni_motor_c_kapi2** (7/10): Yüksek ayar: düz kanat kurulmuş, ön yüz arkaya kopya ama temiz.
- **yeni_motor_c_koltuk1** (7/10): Yüksek ayar: oldukça iyi; 135°/315° arka ayak hafif incelmiş.
- **yeni_motor_ucak3** (7/10): Yüksek ayar: şekil iyi; 180°/225° UNITED yazısı ters ve bulanık.
- **0_ekranlar_0** (8/10): 2. ekranda Metin sekmesi Kalite ve ölçü açılınca üstteki açıklama satırı kesik.
- **1_cansiz_ve_hazir_1** (8/10): Düzenli; Kaplan koşu önizlemesi ve kütüphane görünümleri iyi.
- **5_durus_01** (8/10): İnsanlar ve araçlar eksene paralel; Pizza kamyoneti üstteki pizza dilimi sağa taşık.
- **5_durus_03** (8/10): Genel olarak düzgün; bazı yapılar çoklu nesne sahnesi (Saz çatılı köy evleri, Tarlada traktör).
- **5_durus_05** (8/10): Konserve ve süt 3 ayrı nesne; Sucuklu pizza çok düz/ince; Karpuzlu jöle dilimi eksik.
- **5_durus_07** (8/10): Kupa bardak kapkara; diğerleri çoğunlukla düzgün eksende.
- **6_nesne_denemesi_2** (8/10): Söndürücü, aloe vera, ev ve satranç iyi; hamburger ısırığı keskin/yapay.
- **yeni_motor_c_tac2** (8/10): Yüksek ayar: haç ve desenler iyi; yanlarda fotoğraftan gelen ince zincir artığı var.
- **0_ekranlar_1** (9/10): Temiz; çubuk, -/+, sayı kutusu, hız ve Mixamo yükleme anlaşılır.
- **0_ekranlar_2** (9/10): Aktar seçenekleri ve yüzey/ışık menüsü düzgün.
- **1_cansiz_ve_hazir_0** (9/10): Kraliyet tacı, Gotik dolap ve kategori filtresi temiz.
- **4_oyun_kontrolleri_1** (9/10): Uçak, helikopter, tekne ve köpek balığı kontrolleri ve görüntüleri iyi.
- **5_durus_02** (9/10): Uçak, heli, gemi, kapı, pencere ve dolaplar düzgün eksende.
- **5_durus_08** (9/10): Eşyalar düzgün eksende.
- **5_durus_09** (9/10): Eşyalar ve mobilyalar düzgün eksende.
- **5_fil_ve_kaplumbaga_oyunda** (9/10): Fil arka bacaklar yürüyor, Zıpla düğmesi yok, kontroller türe uygun.
- **6_nesne_denemesi_0** (9/10): Futbol, kılıç, kupa (koyu renk), lamba ve gitar düzgün çalışıyor; Fırlat yok.
- **6_nesne_denemesi_1** (9/10): Koltuk, şapka, ayakkabı, el arabası ve dürbün iyi çalışıyor; Fırlat yok.

## Ek bulgular
- **yuksek:** Yüksek kalite motoru testinde neredeyse her modelde 404 konsol hatası dönüyor. (1b_yeni_motor.txt: '[k] Failed to load resource: the server responded with a status of 404 (Not Found)' satırı aslan6, c_canta1, c_dolap2, golfA, insan4 vb. hepsinde var.)
- **yuksek:** Yeni test (taze_*) fotoğraflarında isim ile içerik uyumsuz veya çoklu nesne var; uygulama hatalı veya etiketsiz 3B üretiyor. (taze_araba (2 araba), taze_gitar (el ve yuvarlak parça, et:''), taze_kedi (kedi kulaklı kız, et:'oyuncak bebek').)
- **orta:** AZAT'ın 'Gemini ile beraber hareket etmeyi unutma' isteğine dair ara onay/danışma kanıtı verilmedi. (Görev dosyasında 23.12 15:04 notu var; yalnız son toplu denetim sunulmuş.)
- **orta:** Collada ve Three.js çoklu sürüm uyarıları var. (9b_collada_glb_geri_acma_ek_ayarlar.txt: 'THREE.WARNING: Multiple instances of Three.js being imported.' ve 'ColladaLoader: Please access animations over scene.animations now.')
- **orta:** Otobüs ve minibüslerde Yüksek motorda tekerlek bulunamadı (teker:0). (1b_yeni_motor.txt: minibus5 teker:0 (hızlıda 2 idi), otobus4 teker:0; taze_araba teker:0.)
- **dusuk:** 9c kütüphane hareketlerinde cansızlara (taç, muz, kedi heykeli) Zıplama/Zıplayıp takla atma listelenmiş. (9c_yazi_ve_kutuphane_hareketleri.txt: esya, tas, yemek satırları.)
- **dusuk:** Tost mesajları hareket listesi satırlarını kapatıyor. (1_cansiz_ve_hazir_2 (4./5. ekran) ve 3_her_tur_kutuphane_0..1.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.