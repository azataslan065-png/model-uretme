# Gemini denetim raporu
28.12.2026 03:00 · sürüm `6bf270d` · gemini-4-hydrogen

**3 geçti, 11 kaldı, 0 bakılamadı**

EN KOTU 10 MODEL: 1) yeni_motor_ucak3 & ucak3 (8 yon simsiyah/bos), 2) taze_dinozor (cam dallari sirta kaynamis), 3) taze_tank (muze tabelasi tanka yapismis), 4) taze_ucak (ipler kanada kaynamis, govde ezik), 5) yeni_motor_c_firin1 (ucgen ezilmis), 6) yeni_motor_c_telefon1 (ahize yok, takoz govde), 7) yeni_motor_aslan6 & aslan6 (agiz gaga gibi, hizlida kagit ince), 8) yeni_motor_minibus5 (on taraf yanmis siyah yama), 9) yeni_motor_fincan & fincan (yuzen artiklar / yana erimis fincan), 10) c_tac2 hizli & yeni_motor_otobus4 (tac yumurtaya donmus, otobus altinda siyah yol parcasi). GENEL SONUC: Arayuz, indirme secenekleri, oyun denemelerinin cogu (18/20) ve buyuk dort ayaklilarin yurumesi duzelmis; ancak 1b_yeni_motor.txt JS cokmesi, 3_kaydet_ac SORUN 1, ucak3 siyah ciktilari, 5_durus yan duran 13 nesne, donuk kus/T-Rex yurumesi, 5c'deki 17 gercek yon/parca kusuru ve foto motorundaki artiklar nedeniyle uygulama su an GECMEZ.

## Şartlar
### ❌ Kaldı: 1. Gorev: Mixamo ve uygun hareketlerin uygulamaya yuklenmesi (canli ve cansiz)
0_ekranlar_1.jpg (403 hareket, Mixamo yuklemesi FBX/DAE/GLB/BVH/ZIP) var ama 3_her_tur_kutuphane_0.jpg, 3_her_tur_kutuphane_1.jpg ve 9c_yazi_ve_kutuphane_hareketleri.txt'de Kraliyet taci, Oturan kedi heykeli ve Muz icin Ziplama/Zilpayip takla atma/Havada suzulme gibi ilgisiz insan hareketleri, Koknar agaci ve Eski ahsap ev icin Egik vitrin donusu var.

**Düzeltme:** esya, tas ve yemek turlerinden insan ziplama/takla hareketlerini kaldir; agac ve yapi turlerinden modeli yatiran Egik vitrin donusunu cikar.

### ❌ Kaldı: 2. Gorev: Gorsel yuklenince varsa nesne kafasi, yuz vb. cizilmesi
yeni_motor_aslan6.jpg (0° agiz gaga gibi uzamis), yeni_motor_kopek3.jpg (90° yuz bolunmus, 0° dil disari firlamis), yeni_motor_insan4.jpg (kafa ustunde boynuz gibi cikinti), kopek3.jpg (135° arka kafada yuz/detay yok).

**Düzeltme:** Bas ve burun bolgesi doku yansitmasini ve kafa aynalama maskesini duzelt; arka yuze gecen parca cikintilarini sinirla.

### ✅ Geçti: 3. Gorev: Arayuz tasarimi (acilir kapanir menu, kaydirmada cubuk ayari bozulmamasi)
0_ekranlar_0.jpg, 0_ekranlar_1.jpg, 0_ekranlar_2.jpg acilir kapanir bolumleri ve +/- dugmelerini gosteriyor; 5_cubuk_hareket_ayari_indirme_secenekleri.txt 'dikey kaydirmada ayar degismez', 'capraz harekette ayar degismez' ve 'dokununca sicramaz' TAMAM.

### ✅ Geçti: 4. Gorev: Hareket hiz ayari ve Mixamo indirme secenekleri
0_ekranlar_1.jpg (1x hiz cubugu), 0_ekranlar_2.jpg (Gorunum Skin, FPS, Kare azaltma), 5_cubuk_hareket_ayari_indirme_secenekleri.txt (2x hiz, ayna, kirpma, 24/60 FPS, azaltma, FBX geri yukleme, T durusu) hepsi TAMAM.

### ✅ Geçti: 5. ve 6. Gorev: Ek yararli ayarlar ve canli/cansiz hazir modeller (kapi, dolap, tac, araba)
1_cansiz_ve_hazir_0.jpg, 1_cansiz_ve_hazir_1.jpg, 1_cansiz_ve_hazir_2.jpg (577 hazir model, tac/kapi/dolap/araba), 7_hazir_modeller_kapi_tac_dolap_araba.txt, 9b_collada_glb_geri_acma_ek_ayarlar.txt (birlestirme, poz sabitleme, PNG, video, Collada/GLB geri acma) TAMAM.

### ❌ Kaldı: Testlerin hatasiz gecmesi ve Gemini kontrolu
1b_yeni_motor.txt'de onlarca 'TypeError: Cannot read properties of null (reading dataset)' hatasi ve 'Timeout 30000ms exceeded' cokmesi var; 3_kaydet_ac_tur_degistir_disa_aktar.txt 'FARK klip 6 5' ve 'SORUN 1' ile bitiyor; 5b_yuruyus_ve_fil_testi.txt basinda 404 hatasi var; Gemini kontrolune dair kanit yok.

**Düzeltme:** 1b_yeni_motor.txt'deki null dataset hatasini, 3_kaydet_ac testindeki klip kaybini (SORUN 1) ve 5b'deki 404 kaynagini duzelt.

### ❌ Kaldı: Gecti Sarti 1 - Yon (canlida govde, boyun, bas, kuyruk duz cizgide ve ileri)
5_durus_00.jpg: Shiba kopegi (bas/kuyruk yan), Tilki (bas sola kuyruk saga kivrik), Ofkeli boga (govde/bas saga bukuk), Anka kusu ve Beyaz kartal (kanatlar asimetrik), Kus (karisik/egri), Kirmizi papagan (bas sola donuk), At nali yengeci (kuyruk saga bukuk). 5_durus_01.jpg: Kilicli sovalye (asimetrik poz). 5_durus_04.jpg: Fok heykeli (9° saga), Kedi heykeli (-9° sola), Mermer bust (27° sola), Ozgurluk Heykeli (48° yana donuk).

**Düzeltme:** Sayilan hazir modellerin durus rotasyonunu ve poz simetrisini duzelt.

### ❌ Kaldı: Gecti Sarti 2 - Yan duran nesne (arac, sandalye, ayakkabi, kutu eksene paralel)
5_durus_04.jpg: Kertenkele heykeli, Oyma ahsap fil, T-Rex iskeleti yan duruyor. 5_durus_05.jpg: Arp (-90° yan), Altin kabzali kilic (yatay yan). 5_durus_06.jpg: El feneri, Guvenlik kamerasi, Buz pateni, El rendesi yan duruyor. 5_durus_07.jpg: Kaykay, Klasik erkek ayakkabisi, Kiz cocuk ayakkabisi, Mor spor ayakkabi yan duruyor.

**Düzeltme:** Yan duran bu 13 hazir modelin yonunu +Z eksenine cevir.

### ❌ Kaldı: Gecti Sarti 3 - Butunluk (eksik, kopuk, karisik parca veya tek modelde iki nesne)
5_durus_04.jpg: Yol bariyeri ve koniler (ayri parcalar). 5_durus_05.jpg: Konserve ve sut (3 ayri nesne), Ahsap kuyruklu piyano (tabure ayri). 5_durus_08.jpg: Suslu hancer ve kini (2 ayri parca). 5_durus_09.jpg: Cay takimi (ayri fincanlar). 2_kapaklari_acik_c_dolap2.jpg: kapak acilinca ic bosluk yerine arkada kapali kapak dokusu kaliyor.

**Düzeltme:** Coklu nesne iceren modelleri ayir veya tek parca yap; c_dolap2 kapagi acilinca ic kismi oy/koyulastir.

### ❌ Kaldı: Gecti Sarti 4 - Hareket (bacak/kuyruk/kanat govdeye girmez, donuk hareket olmaz)
5_yuruyen_canlilar.jpg (Fil, Kaplan, Zurafa, Deve) ve 5_kosan_ve_kucuk_canlilar.jpg (Fil kosu ziplamiyor, Kaplan/Jaguar dortnala) iyi; ANCAK 5_kosan_ve_kucuk_canlilar.jpg'de Tavuk, Yesilbas ordek ve Kukreyen T-Rex yurume karelerinde (%0-%75) bacaklar neredeyse hic kipirdamiyor (donuk). 5_fil_ve_kaplumbaga_oyunda.jpg kaplumbaga adimlari cok belirsiz.

**Düzeltme:** Tavuk, Ordek, T-Rex ve Kaplumbaga yurume animasyonlarinda bacak adim genligini artir.

### ❌ Kaldı: Gecti Sarti 5 - Oyun denemesi (her nesne kendi isini yapar, Firlat olmamali)
Firlat dugmesi yok ve 18/20 nesne calisiyor (6_nesne_denemesi_0..3.jpg); ANCAK 6_nesne_denemesi_1.jpg Koltukta 'Kutu koy / Top birak' ilgisiz, 6_nesne_denemesi_0.jpg Klasik gitarda nota basinca gorsel tepki/titresim yok, 4_oyun_kontrolleri_2.jpg Pervazli oda kapisi ikinci karede bos cimen gosteriyor.

**Düzeltme:** Koltuga oturma/minder/renk gibi uygun test ekle; gitarda tel titresimi veya nota parcacigi goster.

### ❌ Kaldı: Gecti Sarti 6 - 5c_durus_ve_yon_olcumu.txt her SUPHELI satiri tek tek kontrolu
74 satirin tumu 5_durus_04..09'da incelendi. DOGRU (16): Fok heykeli (04, 9° saga), Kedi heykeli (04, -9° sola), Mermer bust (04, 27° sola), Ozgurluk Heykeli (04, 48° yana), Konserve ve sut (05, 3 nesne), Ahsap kuyruklu piyano (05, piyano+tabure), Ansiklopedi takimi (05, 3 grup), Arp (05, -90° yan), Dokum soba (06, -24° donuk), El feneri (06, yan), Eski mikrofon (06, -18° donuk), Guvenlik kamerasi (06, yan), Kaykay (07, yan), Lastik cizme (07, 2 cizme), Suslu hancer ve kini (08, 2 parca), Yemek masasi takimi (09, coklu parca), Cay takimi (09, coklu parca). KISMEN (1): Kobra heykeli (04, hafif sola bakiyor ama butun). YANLIS ALARM (56): Dogum gunu pastasi (05), Ahsap hoparlor (05), Ahsap kova (05), Ahsap masa (05), Ahsap merdiven (05), Ahsap radyo (05), Ahsap cekic (05), Antika mec (05), Balta (05), Basketbol potasi (05), Beyzbol sopasi (06), Boru lamba (06), Dambil (06), Dart tahtasi (06), Deri bar taburesi (06), Deri evrak cantasi (06), Desenli koltuk (06), Durbun (06), El radyosu (06), Kurbagacik anahtari (07), Kirmizi ekmek kizartma makinesi (07), Mavi ofis koltugu (07), Mektuplu sise (07), Metal calisma masasi (07), Mikrodalga firin (07, tus takimi asimetrisinden 87°), Moka demligi (07), Mizrak (08), Ocak (08), Ofis yazicisi (08, yan tepsi), Okul sirasi (08), Park banki (08), Pirinc masa lambasi (08), Pirinc vazo (08), Satranc takimi (08), Savas cekici (08), Silindir sapka (08), Siyah kuyruklu piyano (08), Sokak lambasi (08), Su sisesi (08), Suslu gurz (08), Suslu cerceve (08), Tahta oyuncak tren (08), Teyp (08), Ukulele (08), Yangin muslugu (09), Yatik sarap ficisi (09), Yesil berjer (09), Yuvarlak metal gozluk (09), Yuvarlak yemek masasi (09), Cekmeceli ofis masasi (09, tek yan cekmece), Cekmeceli calisma masasi (09), Cicekli tac (09), Cicekli vazo (09), Cop kutusu (09), Odul kupasi (09), Somine saati (09).

**Düzeltme:** Gercek kusurlu 17 modeli duzelt; olcum aracinda asimetrik tuş/cekmeceden gelen yanlis alarmlari ayikla.

### ❌ Kaldı: Fotograftan 3B uretim - Yuksek ayar (yeni_motor_*.jpg)
yeni_motor_ucak3.jpg 8 yon tamamen siyah; yeni_motor_c_firin1.jpg yanlardan ucgen ezik; yeni_motor_c_telefon1.jpg ahize kayip ve govde egik takoz; yeni_motor_aslan6.jpg agiz gaga gibi ve arka sol ayak fotografda yok/digeri topak; yeni_motor_minibus5.jpg on taraf yanmis siyah leke (on tampon fotografta yok); yeni_motor_otobus4.jpg altinda siyah yol parcasi var; yeni_motor_fincan.jpg tabak altinda yuzen artiklar; yeni_motor_insan4.jpg kafada boynuz, kollar yapisk; yeni_motor_kopek3.jpg 90° bas bozuk, 315° goguste kara delik; yeni_motor_heli6.jpg pervaneler egik/cift; yeni_motor_c_lamba1.jpg ve yeni_motor_c_gramofon1.jpg fazladan beyaz/gri cikinti.

**Düzeltme:** ucak3 siyah cikti hatasini, maske/arka plan artiklarini (fincan, tac, otobus) ve Yuksek motor derinlik ezilmelerini (firin, telefon, minibus) duzelt.

### ❌ Kaldı: Fotograftan 3B uretim - Hizli ayar (<ad>.jpg ve taze_*.jpg)
ucak3.jpg 8 yon tamamen siyah; taze_dinozor.jpg cam dallari sirtina kaynamis; taze_tank.jpg muze tabelasi tanka yapismis; taze_ucak.jpg ipler kanada kaynamis ve govde duz ezik; c_tac2.jpg kapali yumurtaya donmus ve hac erimis; fincan.jpg yana yatip erimis; aslan6.jpg 90°/270° kagit gibi ince; kopek3.jpg 135° arka kafa yuzsuz; c_firin1.jpg ezik; c_telefon1.jpg ahize yok; kamyon2.jpg kupa erimis.

**Düzeltme:** taze_* fotolarindaki tabela/dal/ip gibi on nesne/arka plan ayristirmasini guclendir; tac ve fincan icin torna/hacim secimini duzelt; ucak3 render hatasini gider.

## Görüntüler
- **yeni_motor_ucak3** (0/10): Yuksek ayar: 8 yonun tamami simsiyah, model hic gorunmuyor.
- **ucak3** (0/10): Hizli ayar: 8 yonun tamami simsiyah, yalniz orta onizlemede kucuk ucak var.
- **taze_dinozor** (2/10): Hizli ayar: Arkadaki cam dallari dinozorun sirtina yapismis, bacaklar eriyip topak olmus.
- **taze_tank** (2/10): Hizli ayar: Ondeki muze tabelasi tanka kaynamis, govde baklava takoz gibi bozulmus.
- **taze_ucak** (2/10): Hizli ayar: Sabitleme ipleri kanat altina kaynamis, govde yassi/ezik.
- **yeni_motor_c_firin1** (3/10): Yuksek ayar: 90°/270° yanlar iceri ezik ucgen, arka yuz dalgali siyah izgara.
- **yeni_motor_c_telefon1** (3/10): Yuksek ayar: Soldaki ayri ahize yok, govde egik ucgen takoz, agizlik ince sapta sarkiyor, 180° simsiyah.
- **yeni_motor_aslan6** (3/10): Yuksek ayar: Agiz gaga gibi one uzamis, 180°/225° yesilimsi leke (arka sol ayak fotografta yok).
- **yeni_motor_minibus5** (3/10): Yuksek ayar: 135°-270° arasi on cam ve yan kapi simsiyah yanik yama (on alt kisim fotografta yok).
- **c_tac2** (3/10): Hizli ayar: Torna motoru taci kapali yumurta kureye cevirmis, ustteki hac erimis.
- **fincan** (3/10): Hizli ayar: Fincan yana yatip tabaga erimis, kasik sekilsiz topak.
- **aslan6** (3/10): Hizli ayar: 90°/270° kagit gibi duz/ince, arka yuz bulanik (arka sol ayak fotografta yok).
- **yeni_motor_fincan** (4/10): Yuksek ayar: 45°-270° tabak altinda havada yuzen erimis kirintilar var, kahve yuzu egri.
- **yeni_motor_otobus4** (4/10): Yuksek ayar: 135°-315° otobus altinda yere yapisik buyuk siyah yol parcasi tasiyor.
- **yeni_motor_insan4** (4/10): Yuksek ayar: Bas ustundeki halka uzun boynuza donmus, kollar govdeye, bacaklar birbirine yapisik.
- **yeni_motor_kopek3** (4/10): Yuksek ayar: 90° bas bozuk, 0°/180° dil garip cikiyor, 315° goguste siyah delik var.
- **yeni_motor_heli6** (4/10): Yuksek ayar: Pervaneler asagi sarkik/cift gorunuyor, inis takimlari erimis.
- **kopek3** (4/10): Hizli ayar: 90°/135° arka kafa yuzsuz/bulanik, bas yana buktugu icin sekil bozuk.
- **yeni_motor_c_gramofon1** (5/10): Yuksek ayar: 135°-225° arkada kol dibinde buyuk beyaz/gri erimis topak var.
- **yeni_motor_c_lamba1** (5/10): Yuksek ayar: Tepe halkasindan yana dogru garip beyaz cikinti uzuyor.
- **yeni_motor_trex35** (5/10): Yuksek ayar: 225° boyun dibinde derin cukur/delik var (alt ayaklar fotografta yok).
- **taze_robot** (5/10): Hizli ayar: Kafa anten halkalari eriyip dumduz olmus, kurma anahtari yok, yanlar basik.
- **5_durus_00_09** (5/10): Cok sayida hayvan donuk/yamuk (Shiba, Tilki, Boga, Kuslar, Yengec) ve 13+ esya/heykel yan duruyor veya coklu parca.
- **yeni_motor_c_tac2** (6/10): Yuksek ayar: 135°-315° arka altta ince siyah tel/artik sarkiyor.
- **yeni_motor_kamyon2** (6/10): Yuksek ayar: 90° yazi okunabiliyor ama harfler hafif kirpik, alt tekerler golgeyle kaynasmis.
- **yeni_motor_c_dolap2** (6/10): Yuksek ayar: Yan yuzler (90°/270°) dikey erimis cizgili ve ustte kabarik iz var.
- **5_yuruyen_ve_kosan_canlilar** (6/10): Fil/Kaplan/Jaguar/Zurafa iyi; ancak Tavuk, Ordek ve Kukreyen T-Rex yurumede bacaklar neredeyse donuk.
- **yeni_motor_rex4** (7/10): Yuksek ayar: Kaide temizlenmis, genel bicim iyi; kuyruk ucunda pembe artik ve 90° bas hafif sis.
- **yeni_motor_golfA** (7/10): Yuksek ayar: Bicim temiz, 4 teker iyi; arka cam ve sag yan hafif bulanik.
- **yeni_motor_c_koltuk1** (8/10): Yuksek ayar: 4 bacak ve arka yuz inandirici, minder yuzu hafif puruzlu.
- **yeni_motor_c_canta1** (8/10): Yuksek ayar: Canta ve saplar gayet temiz, 90°/270° saplar hafif kirisik.
- **yeni_motor_c_kapi2** (8/10): Yuksek ayar: Duzgun kapi kanadi ve pervaz; arka yuz on yuzun aynisi.
- **6_nesne_denemesi_0_3** (8/10): 20 nesnenin 18'i kendi isini yapiyor; Koltukta ilgisiz Kutu/Top dugmesi var, Gitarda gorsel tepki yok.

## Ek bulgular
- **yuksek:** 1b_yeni_motor.txt testi JavaScript hatasi ve 30sn timeout ile cokmus. (1b_yeni_motor.txt: TypeError: Cannot read properties of null (reading 'dataset') at oC (uygulama.js:4873:5013) ve TimeoutError: page.goto 30000ms exceeded.)
- **yuksek:** Kaydet/ac ve tur degistirme testinde klip sayisi dusuyor ve test SORUN 1 ile kaliyor. (3_kaydet_ac_tur_degistir_disa_aktar.txt: kopek3 'FARK klip 6 5', arabaya donunce teker:0, tekrar dorte donunce kemik 33->29 ve klip 4, sonda 'SORUN 1'.)
- **orta:** Dolap kapagi acildiginda ic hacim oyuk degil, arkasinda kapali kapak dokusu gorunuyor. (2_kapaklari_acik_c_dolap2.jpg sag karede sol kapak acikken govde yuzeyinde ayni kapak resmi duruyor.)
- **orta:** 5b_yuruyus_ve_fil_testi.txt icinde 404 kaynak yukleme hatasi var. (5b_yuruyus_ve_fil_testi.txt ilk satir: [k] Failed to load resource: the server responded with a status of 404 (Not Found).)
- **dusuk:** AZAT'in istedigi Gemini kontrolunun yapildigina dair hicbir kayit/cikti yok. (Verilen tum test dosyalarinda Gemini denetim ciktisi bulunmuyor.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.