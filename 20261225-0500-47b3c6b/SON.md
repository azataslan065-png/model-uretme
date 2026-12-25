# Gemini denetim raporu
25.12.2026 05:00 · sürüm `47b3c6b` · gemini-4-hydrogen

**3 geçti, 9 kaldı, 0 bakılamadı**

EN KOTU 10 MODEL: 1) taze_dinozor (tamamen erimis kaos), 2) aslan6 / yeni_motor_aslan6 (hizlida kagit gibi ince ve kafasiz, yuksekte burnu kutu gibi uzamis), 3) taze_kamera (arkada ikinci lens ve ters Canon yazisi), 4) fincan / yeni_motor_fincan (hizlida tabaga erimis, yuksekte tabak altinda kopuk parca), 5) taze_robot (matkap sanilmis, tek kol ve birlesik bacak), 6) yeni_motor_c_gramofon1 (arkada beyaz topak, kol kayip), 7) yeni_motor_minibus5 (sol yan simsiyah leke, on cam erimis), 8) yeni_motor_c_firin1 (yamuk kama gibi arka yuz), 9) yeni_motor_c_lamba1 (tepede ve yanlarda sivri cikintilar), 10) c_tac2 / yeni_motor_insan4 (hizlida haci silinip kavanoz olmus; yuksekte tepedeki ip boynuz gibi). Arayuz, Mixamo kutuphane/indirme secenekleri ve hazir hayvan yuruyusleri (fil dahil) iyi calisiyor; ancak foto-3B kalitesi, taze modeller, 5_durus_04..06 yonelimleri, birkac oyun denemesi (Karpuz zar, Satranc takimi, Kilic) ve konsol hatasi nedeniyle denetim KALDI.

## Şartlar
### ❌ Kaldı: 1. Yon: Canli durusunda govde, boyun, bas ve kuyruk duz cizgide ileri bakar (5_durus_*.jpg on, yan, ust)
5_durus_04 levhasinda Fok heykeli (+9 derece), Kedi heykeli (-9 derece) ve Mermer bust (+27 derece) yana donuk. Ayrica yeni_motor_kopek3 (0, 45, 90 derece) ve kopek3 modellerinde kopegin basi govde eksenine gore saga donuk kaliyor. 5_durus_00 ve 5_durus_01 canlilari ise duz hizada.

**Düzeltme:** Bas ve govde yonelim eksenini Fok heykeli, Kedi heykeli, Mermer bust ve kopek3 foto modelinde sifirla.

### ❌ Kaldı: 2. Yan duran nesne: Arac, sandalye, ayakkabi, kutu eksene paralel durur ve yan yatmaz
5_durus_01..03 ve 07'deki araclar, koltuklar ve ayakkabilar paralel. Ancak 5_durus_05'te Ahsap merdiven yan donuk (-90), 5_durus_06'da Dokum soba (-24) ile Eski mikrofon (-18) acili ve El feneri yan yatik (-90), 5_durus_08'de Testere yan yatik duruyor.

**Düzeltme:** Ahsap merdiven, Dokum soba, Eski mikrofon, El feneri ve Testere hazir modellerinin kok rotasyonunu duzelt.

### ❌ Kaldı: 3. Butunluk: Eksik, fazladan, kopuk ya da karismis parca ve ayni modelde iki ayri nesne olmaz
yeni_motor_fincan (90-225 derece): tabak altinda kopuk yuzen parca var. yeni_motor_c_gramofon1 (90-225): arkada erimis beyaz topak ve kayip kol. yeni_motor_c_lamba1 (45-315): tepede ve yanda sivri cikintilar. yeni_motor_aslan6: kutu gibi uzamis burun. yeni_motor_insan4: tepedeki aski boynuza donusmus, eller kalcaya yapisik. taze_dinozor: tamamen erimis bozuk kutle. taze_kamera (135-225): arkada ikinci lens ve ters Canon yazisi. taze_robot: tek kol ve birlesik bacak. aslan6: kagit gibi ince, kafasiz. 5_durus_04 Yol bariyeri ve koniler, 5_durus_05 Konserve ve sut, Donut tepsisi, 5_durus_08 Suslu hancer ve kini, 5_durus_09 Cay takimi tek modelde birden fazla ayri nesne iceriyor.

**Düzeltme:** Arka yuz doku/geometri uretimindeki ayna/cikinti hatalarini gider; coklu nesneleri ayri modellere bol.

### ❌ Kaldı: 4. Hareket: Bacak/kuyruk govdeye girmez, donuk hareket olmaz, ad ile hareket ve tur temposu uyar, fil ziplamaz
5_yuruyen_canlilar, 5_kosan_ve_kucuk_canlilar ve 5_fil_ve_kaplumbaga_oyunda levhalarinda Fil (yurume 1.9 sn, kosu 1.0 sn, ziplama yok), Kaplan, Zurafa, Deve, Kaplumbaga, Tavuk ve Ordek bacaklari temiz hareket ediyor. Ancak 1_tanima_ve_hareket.txt'de otobus4 (Hizli motor) teker:0 oldugundan suruste teker donmuyor; taze_robot 'matkap' sanildigi icin yalniz Vitrin donusu almis.

**Düzeltme:** Hizli motorda otobus4 teker algilamasini ve taze_robot icin tanit/insan siniflandirmasini duzelt.

### ❌ Kaldı: 5. Oyun denemesi: Her nesne kendi isini yapar, ilgisiz/ise yaramayan dugme ve Firlat dugmesi olmaz (6_nesne_denemesi_*)
6_nesne_denemesi_0..3 ve 4_oyun_kontrolleri_0..2'de Firlat dugmesi yok; 17 nesne (top, bardak, lamba, gitar, koltuk, sapka, ayakkabi, el arabasi, durbun, sondurucu, hamburger, aloe vera, dart, saat, tv, bovling) calisiyor. Fakat 6_nesne_denemesi_2'de Satranc takimi 'Kaldir / birak' dugmesi sadece tahtayi havaya kaldirip egiyor (tas hareketi yok); 6_nesne_denemesi_3'te Karpuz zar atildiktan sonra yariya kadar zemine gomuluyor; 6_nesne_denemesi_0'da Altin kabzali kilic sahnede neredeyse gorunmuyor.

**Düzeltme:** Karpuz zar zemin carpisma yuksekligini, Altin kabzali kilic olcek/gorunurlugunu ve Satranc takimi etkilesimini duzelt.

### ❌ Kaldı: 6. 5c_durus_ve_yon_olcumu.txt icindeki her SUPHELI satirin levhada tek tek dogrulanmasi
74 SUPHELI satirdan gercek kusurlar: Fok heykeli (9), Kedi heykeli (-9), Mermer bust (27), Dokum soba (-24), Eski mikrofon (-18), Ahsap merdiven (-90 yan donuk), Konserve ve sut (3 ayri nesne), Suslu hancer ve kini (2 ayri nesne), Cay takimi (2+ ayri nesne), Satranc takimi (2 parca), Yemek masasi takimi (3 parca), Ansiklopedi takimi (3 parca). Yanlis alarmlar (levhada duz duruyor, simetri/alt-mesh kaynakli): Kobra heykeli, Ozgurluk Heykeli, Dogum gunu pastasi, Ahsap hoparlor/kova/piyano/masa/radyo/cekic, Antika mec, Arp, Balta, Basketbol potasi, Beyzbol sopasi, Boru lamba, Dambil, Dart tahtasi, Deri bar taburesi/evrak cantasi, Desenli koltuk, Durbun, El feneri (duz degil, yan yatik), El radyosu, Guvenlik kamerasi, Kaykay, Kurbagacik anahtari, Kirmizi ekmek kizartma makinesi, Lastik cizme, Mavi ofis koltugu, Mektuplu sise, Metal calisma masasi, Mikrodalga firin, Moka demligi, Mizrak, Ocak, Ofis yazicisi, Okul sirasi, Park banki, Pirinc masa lambasi/vazo, Savas cekici, Silindir sapka, Siyah kuyruklu piyano, Sokak lambasi, Su sisesi, Suslu gurz/cerceve, Tahta oyuncak tren, Teyp, Ukulele, Yangin muslugu, Yatik sarap ficisi, Yesil berjer, Yuvarlak metal gozluk, Yuvarlak yemek masasi, Cekmeceli ofis/calisma masasi, Cicekli tac, Cicekli vazo, Cop kutusu, Odul kupasi, Somine saati.

**Düzeltme:** Gercek durus ve coklu-nesne kusurlarini duzelt; 5c olcumunde yuvarlak/simetrik nesne esiklerini iyilestir.

### ✅ Geçti: Gorev 1: Mixamo hareketleri, serbest kutuphane ve kullanicinin Mixamo dosyasi yuklemesi
0_ekranlar_1'de 'Kutuphane (403)' ve 'Mixamo dosyani yukle (FBX, DAE, GLB, BVH, ZIP)' goruluyor; 3_her_tur_kutuphane_0..1 ve 9c_yazi_ve_kutuphane_hareketleri.txt'de 18 ture uygun hareketler eklendi; 5_cubuk_hareket_ayari_indirme_secenekleri.txt T-durusu FBX yuklemesi TAMAM.

### ❌ Kaldı: Gorev 2: Gorselden uretimde kafa, yuz ve Tripo kalitesinde model cikarma (Yuksek ve Hizli ayar)
Yuksek ayarda yeni_motor_c_koltuk1, yeni_motor_c_canta1, yeni_motor_golfA, yeni_motor_kamyon2 iyi; ancak yeni_motor_aslan6 (uzamis burun), yeni_motor_fincan (kopuk parca), yeni_motor_c_gramofon1 (erimis beyaz topak), yeni_motor_c_lamba1 (sivri cikintilar), yeni_motor_minibus5 (siyah leke/erimis on), yeni_motor_c_firin1 (yamuk arka), yeni_motor_insan4 (boynuz/yapisik el) kusurlu. Hizli ayarda aslan6, fincan, c_tac2, taze_dinozor ve taze_kamera ciddi bozuk.

**Düzeltme:** Yuksek motorda yan/arka yuz tamamlama ve ince parca ayristirmayi, Hizli motorda yan profil ve torna istisnalarini duzelt.

### ✅ Geçti: Gorev 3: Arayuz tasarimi, acilir kapanir menu ve kaydirmada bozulmayan ayar cubuklari
0_ekranlar_0..2'de acilir kapanir bolumler, sayi girisi (Tamam/Sifirla) ve +/- butonlari goruluyor; 5_cubuk_hareket_ayari_indirme_secenekleri.txt'de dikey/capraz kaydirma ve dokunma testleri TAMAM (69->230).

### ✅ Geçti: Gorev 4: Hareket hiz ayari ve Mixamo indirme secenekleri (Gorunum/Skin, FPS, Kare azaltma)
0_ekranlar_1..2'de hiz 1x, kol acikligi, bastan/sondan kirpma, FBX Gorunum/FPS/Kare azaltma secenekleri mevcut; 5_cubuk_hareket_ayari_indirme_secenekleri.txt'de gorsuz, 24/60 FPS, azaltma ve FBX geri yukleme TAMAM.

### ❌ Kaldı: Gorev 6 ve Cansizlar: Hazir ve fotograftan kapi, dolap, tac, araba detayli incelemesi
577 hazir model ve c_dolap1/2, c_kapi2 parca acilimlari calisiyor (2_kapaklari_acik_c_dolap1/2, 9_fotograftan_dolapta_kapi_cekmece_bulma.txt). Ancak 2_kapaklari_acik_c_dolap1'de kulpsuz orta ust panel de cekmece yapilmis, c_tac2 (Hizli) haci kaybedip kavanoz olmus, yeni_motor_c_firin1 yamuk, c_araba2 on tampon/farlar ezilmis.

**Düzeltme:** Cekmece bolumlemesinde kulpsuz orta paneli ayirt et, c_tac2 icin torna kisitini kaldir.

### ❌ Kaldı: Test ve Hata Kontrolu: Tum testlerde sifir sayfa/konsol hatasi
1b_yeni_motor.txt sonunda '[HATA] TypeError: Cannot set properties of null (setting textContent) at uygulama.js:4725:5249' ve cok sayida '404 (Not Found)' ile 'Failed to fetch' kayitli.

**Düzeltme:** uygulama.js:4725 konumundaki null DOM referansini ve 404 donen kaynak adreslerini duzelt.

## Görüntüler
- **taze_dinozor** (1/10): 90-270 derecede tamamen erimis, sisik ve taninmaz bir kutle; bacaklar uzayip kopmus.
- **aslan6** (1/10): Hizli ayar: 90 ve 270 derecede kagit gibi ince, 135-225 derecede kafasi yok/kesik.
- **taze_kamera** (2/10): 135-225 derecede kameranin arkasina ikinci bir lens kapagi ve ters/ikiz Canon yazisi basilmis.
- **fincan** (2/10): Hizli ayar: Fincan yana egilip tabagin icine erimis, kasik topak olmus.
- **yeni_motor_minibus5** (3/10): Fotoda on teker kesik olsa da 135 derece on cam erimis ve 180-270 derece sol yan simsiyah leke.
- **yeni_motor_c_gramofon1** (3/10): 90-225 derecede yan/arkada erimis buyuk beyaz topak var, kurma kolu kayip, huni ici lekeli.
- **yeni_motor_fincan** (3/10): 90-225 derecede tabagin altinda/yaninda kopuk yuzen hilal seklinde kirik parca var, kasik erimis.
- **yeni_motor_aslan6** (3/10): Fotoda sol arka bacak kesik olsa da modelin burnu 0/90/135/315 derecede kutu gibi one uzamis, arka yuz silik.
- **taze_robot** (3/10): Matkap sanilip esya sinifina konmus; 90-315 derecede tek kollu, bacaklar ve kirmizi ayaklar tek kutlede birlesik.
- **c_tac2** (3/10): Hizli ayar: Torna yuzunden ustteki hac tamamen silinmis, tac yerine kapali kavanoz gibi olmus.
- **c_firin1** (3/10): Hizli ayar: 90 ve 270 derecede cok ince ve egik, arka yuz kapitone gibi dalgali.
- **minibus5** (3/10): Hizli ayar: 90-180 derecede on ve sol yan camlar eriyip yesil-gri bulamaca donmus.
- **yeni_motor_insan4** (4/10): Tepedeki asma ipi kalin boynuza donusmus, eller uyluga yapisik, profil yassi ve bel arkasi siyah seritli.
- **yeni_motor_c_lamba1** (4/10): 45-315 derecede tepede beyaz yatay sivri cikinti ve yanlarda ince cikintilar var, metal doku erimis.
- **yeni_motor_c_firin1** (4/10): 90-270 derecede govde ince ve yamuk kama seklinde, 180 derece arka yuz dalgali koyu yastik gibi.
- **kopek3** (4/10): Hizli ayar: 90 derecede cok dar, 135 derecede yuzun gorunmeyen tarafi kahverengi leke, bas yana donuk.
- **yeni_motor_heli6** (5/10): 90 ve 225 derecede ana pervane palalari asagi bukuk; 135 derecede kuyruk bolgesi karisik.
- **yeni_motor_kopek3** (5/10): Bas govdeye gore yana donuk, 135 derecede gorunmeyen yuz erimis/silik, 45 derecede goguste koyu oyuk var.
- **yeni_motor_trex35** (5/10): 180 ve 225 derecede sirt ve arka bolge asiri koyu, bel hattinda cokukluk var.
- **yeni_motor_c_telefon1** (5/10): Soldaki ahize havada kopuk (foto gibi); 90-270 derecede kasa dikdortgen yerine ucgen egik, arkada beyaz nokta deligi var.
- **c_araba2** (5/10): Hizli ayar: 225 derece on tampon sikisik, farlar bulanik beyaz dikdortgen.
- **otobus4** (5/10): Hizli ayar: teker:0 oldugu icin tekerlekler donmuyor; uclar hafif sikisik.
- **yeni_motor_c_dolap2** (6/10): 90 ve 270 derece yan yuzler bulanik kahverengi leke gibi, ust yan ortada cikinti topagi var.
- **yeni_motor_rex4** (6/10): 135-225 derecede gorunmeyen sol yan cok koyu/bulanik; fotodaki kuyruk ucu artigi kalmis.
- **yeni_motor_ucak3** (6/10): 90 ve 270 derecede kanatlar hafif egri, 180-225 derecede UNITED yazisi bozuk/karisik.
- **2_kapaklari_acik_c_dolap1** (6/10): 4 cekmece aciliyor ancak ust ortadaki kulpsuz duz panel de cekmece yapilmis, cekmece yanlari duz gri.
- **5_durus_04** (6/10): Fok heykeli, Kedi heykeli, Mermer bust yana donuk; Viktorya sokak lambasi asiri karanlik; Yol bariyeri coklu parca.
- **5_durus_05** (6/10): Ahsap merdiven yan donuk, Konserve ve sut ile Donut tepsisi tek modelde birden fazla nesne.
- **5_durus_06** (6/10): Dokum soba ve Eski mikrofon egik/donuk, El feneri yan yatik.
- **yeni_motor_otobus4** (7/10): 135-225 derecede alt kenarda beyaz tirtiklar ve arka yuzde hafif erime var.
- **yeni_motor_c_kapi2** (7/10): Duz kanat olarak temiz ancak 180 derece arka yuz on yuzun birebir aynasi.
- **2_kapaklari_acik_c_dolap2** (7/10): Kapak temiz aciliyor, yan yuz dokusu hafif bulanik.
- **6_nesne_denemesi_0** (7/10): Top, kupa bardak, lamba, gitar iyi; Altin kabzali kilic sahnede neredeyse gorunmuyor.
- **6_nesne_denemesi_2** (7/10): Sondurucu, hamburger, aloe vera, ev iyi; Satranc takimi 'Kaldir/birak' tahtayi sadece havaya egiyor.
- **6_nesne_denemesi_3** (7/10): Dart, saat, tv, bovling iyi; Karpuz zar atildiktan sonra zeminin icine gomuluyor.
- **yeni_motor_c_canta1** (8/10): 90 ve 270 derecede askilar hafif dalgali, taban fotoyla uyumlu ve duzgun.
- **yeni_motor_golfA** (8/10): On izgarada ve 225 derece arka cam ustunde hafif bulaniklik var, oranlar ve 4 teker temiz.
- **yeni_motor_kamyon2** (8/10): MTC plus yazisi iki yanda da duz okunuyor; 225 derecede dorse arkasi hafif dalgali.
- **yeni_motor_c_tac2** (8/10): Tepedeki hac ve govde korunmus; 135-270 derecede alt kenarda ince kilcal artiklar ve arkada hafif bulaniklik var.
- **4_oyun_kontrolleri_2** (8/10): Adam, kopek, ordek iyi; Pervazli oda kapisi ikinci karede kadrajdan tamamen cikmis.
- **yeni_motor_c_koltuk1** (9/10): Dort ayak, kolcaklar ve sari minder tum acilardan temiz; sadece alt golgelerde hafif puruz var.
- **5_yuruyen_canlilar** (9/10): Fil, Kaplan, Zurafa, Deve, Kaplumbaga yuruyuslerinde arka bacaklar ve ayak uclari temiz.
- **5_kosan_ve_kucuk_canlilar** (9/10): Fil kosusu ziplamadan temiz; Kaplan, Jaguar, Tavuk, Ordek, T-Rex hareketleri akici.
- **5_fil_ve_kaplumbaga_oyunda** (9/10): Oyunda arka bacaklar yuruyor, Filda ziplama yok, dugmeler ture uygun.
- **4_oyun_kontrolleri_0** (9/10): Araba, motosiklet, lokomotif, ekskavator kontrolleri ture uygun ve calisiyor.
- **4_oyun_kontrolleri_1** (9/10): Ucak, helikopter, Viking teknesi (su), kopek baligi (sualti) kontrolleri calisiyor.
- **6_nesne_denemesi_1** (9/10): Koltuk, kovboy sapkasi, ayakkabi, el arabasi ve durbun etkilesimleri temiz.
- **0_ekranlar_0** (9/10): Acilir kapanir menuler ve sekmeler temiz, duzenli.
- **0_ekranlar_1** (9/10): Sayi girisi, hiz/kirpma/kol acikligi cubuklari ve Mixamo yukleme alani temiz.
- **0_ekranlar_2** (9/10): FBX indirme secenekleri (Gorunum, FPS, Kare azaltma) ve yuzey/isik menusu duzgun.

## Ek bulgular
- **yuksek:** taze_robot oyuncak robot oldugu halde 'matkap' (esya) olarak taninmis ve insan iskeleti/yurume verilmemis. (1_tanima_ve_hareket.txt taze_robot satiri (et: matkap, tur: esya) ve taze_robot.jpg.)
- **yuksek:** Yuksek kalite testinde DOM null textContent hatasi ve 404 kaynak hatalari olusuyor. (1b_yeni_motor.txt: [HATA] TypeError: Cannot set properties of null (setting textContent) at uygulama.js:4725:5249 ve 20 adet 404 Not Found.)
- **orta:** yerel3b.js kodunda 'kapili' ve agir olmayan buyuk araclar kullanici Yuksek ayar secse bile Hizli motora dusuruluyor. (kaynak/src/yerel3b.js: kutuya=ym&&(tn?.tur==='kapili'||iri&&!agir) satiri.)
- **orta:** Godot ciktisinda Yavru kopek eylem adlari halen ham olarak 'Otlama' ve 'Kukreme' geciyor. (4_godot.txt: dort acildi ["Yavru köpek","dort",0,0,["Otlama","Kükreme"]].)
- **dusuk:** test-kapisi.js uzerinde dis ag baglantisi 'Failed to fetch' hatasi veriyor. (1b_yeni_motor.txt: TypeError: Failed to fetch at azataslan065-png.github.io/uygulama-merkezi/test-kapisi.js:50:20.)
- **dusuk:** Cehennem kurdu ve Viktorya sokak lambasi hazir modelleri asiri karanlik oldugundan detaylari secilmiyor. (5_durus_00 (Cehennem kurdu) ve 5_durus_04 (Viktorya sokak lambasi).)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.