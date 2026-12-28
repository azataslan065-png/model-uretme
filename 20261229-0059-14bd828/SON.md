# Gemini denetim raporu
29.12.2026 00:59 · sürüm `14bd828` · gemini-4-hydrogen

**4 geçti, 8 kaldı, 1 bakılamadı**

EN KOTU 10 MODEL: 1) ucak3 ve yeni_motor_ucak3 (8 yon simsiyah/bos); 2) taze_at (8 yon simsiyah/bos, Tren sanilmis); 3) yeni_motor_aslan6 ve aslan6 (Yuksek ayarda at gibi uzayan bozuk burun, Hizli ayarda 90/270 derecede kagit gibi yassi; arka sag ayak fotografta yok); 4) taze_ayi (gogsunde dev kaya yapismis, sadece Durus/Bekleme var); 5) fincan ve yeni_motor_fincan (Yuksek ayarda yuzen kopuk seritler, Hizli ayarda fincan yamuk ve kahvesi tasmis); 6) yeni_motor_otobus4 (altinda dev gri asfalt parcasi yapismis); 7) yeni_motor_minibus5 ve minibus5 (yanda siyah yirtik, onu ezik; on kisim fotografta yok); 8) taze_caydanlik (kulube Kamyon sanilmis, yazi ikilenmis); 9) yeni_motor_c_firin1 ve c_firin1 (yanlar yamuk takoz, alt kenar erimis); 10) yeni_motor_c_telefon1 ve c_telefon1 (egik govde, cokuk ahize, simsiyah arka yuzde beyaz nokta). GENEL DURUM: Arayuz tasarimi, kaydirma korumasi, Mixamo/hareket ayarlari, indirme secenekleri (FBX/DAE/GLB/FPS/skin/T-pozu) ve 20 nesnelik oyun denemesi (6_nesne_denemesi_0..3, Firlat yok) basarili. Ancak 1b_yeni_motor testi cokmus, 3_kaydet_ac_tur_degistir_disa_aktar SORUN 1 ile kalmis, Tavuk yuruyusu donuk kalmis ve yeni_motor ile taze_ modellerde agir bozulmalar var. 5c_durus_ve_yon_olcumu.txt DOGRULAMASI (5_durus_00..09 uzerinden): Gercek yon kusuru olanlar (DOGRU): Mermer bust (27), Ozgurluk Heykeli (48), Fok heykeli (9), Kedi heykeli (-9), Arp (-90), Ofis yazicisi (-90), Cicekli tac (-81), Dokum soba (-24), Eski mikrofon (-18), Yemek masasi takimi (-90). Gercek coklu/ayri parca kusuru olanlar (DOGRU): Konserve ve sut (3 parca), Suslu hancer ve kini (2 parca), Cay takimi, Ansiklopedi takimi, Satranc takimi. Yanlis alarm olanlar (YANLIS — tek ve duz duran esya ama sag-sol asimetrik veya alt mesh sayisi 2-4): Ahşap cekic, Kurbagacik anahtari, Mektuplu sise, Mikrodalga firin, Pirinc masa lambasi, Cekmeceli ofis masasi, Cop kutusu, Dogum gunu pastasi, Kobra heykeli, Ahsap hoparlor/kova/piyano/masa/merdiven/radyo, Antika mec, Balta, Basketbol potasi, Beyzbol sopasi, Boru lamba, Dambil, Dart tahtasi, Deri bar taburesi/evrak cantasi, Desenli koltuk, Durbun, El feneri/radyosu, Guvenlik kamerasi, Kaykay, Kirmizi ekmek kizartma makinesi, Lastik cizme, Mavi ofis koltugu, Metal calisma masasi, Moka demligi, Mizrak, Ocak, Okul sirasi, Park banki, Pirinc vazo, Savas cekici, Silindir sapka, Siyah kuyruklu piyano, Sokak lambasi, Su sisesi, Suslu gurz/cerceve, Tahta oyuncak tren, Teyp, Ukulele, Yangin muslugu, Yatik sarap ficisi, Yesil berjer, Yuvarlak metal gozluk/yemek masasi, Cekmeceli calisma masasi, Cicekli vazo, Odul kupasi, Somine saati. 5c'NIN KACIRDIGI KUSURLAR: Yesil sehir otobusu (5_durus_01), Terk edilmis otobus (5_durus_03), Kiz cocuk ayakkabisi (5_durus_07) ve Cift kisilik yatak (5_durus_09) 90 derece yan duruyor; Matruska bebekler, Yol bariyeri ve koniler, Tarlada traktor sahnesi coklu nesne.

## Şartlar
### ❌ Kaldı: Yuksek ayar (yeni_motor) fotograftan uretim kalitesi ve kararligi
1b_yeni_motor.txt icinde rC islevinde TypeError (null.dataset) ve 30000 ms TimeoutError cokmesi var. yeni_motor_ucak3 levhasinda 8 yon tamamen siyah/bos. yeni_motor_aslan6 burnu at gibi asiri uzamis (arka sag ayak fotografta yok). yeni_motor_fincan tabak altinda yuzen kopuk seritler var. yeni_motor_otobus4 altinda dev gri zemin parcasi yapismis. yeni_motor_minibus5 yanda buyuk siyah yirtik var (onu fotografta yok). yeni_motor_c_firin1 yanlari yamuk takoz. yeni_motor_c_telefon1 arkasi simsiyah ve ortada beyaz nokta var. yeni_motor_c_lamba1 dikenli cikintilar, yeni_motor_c_gramofon1 arkada beyaz erimis kutle, yeni_motor_insan4 kafada egik boynuz, yeni_motor_heli6 egri/fazla pervane var.

**Düzeltme:** 1b_yeni_motor cokmesini gider; ucak3 kamera/olcek hatasini coz; aslan, fincan, otobus, minibus, firin, telefon, lamba, gramofon ve helikopterdeki fazla/erimis parca ve maske artiklarini temizle.

### ❌ Kaldı: Hizli ayar (<ad>.jpg) ve taze_ fotograflardan uretim kalitesi
ucak3 ve taze_at levhalarinda 8 yon tamamen siyah/bos; taze_at (atli sal/araba) Tren olarak yanlis taninmis (1_tanima_ve_hareket.txt). taze_caydanlik (DIESEL PROPANE kulubesi) Kamyon olarak yanlis taninmis, arka yuzde yazi ikilenmis. taze_ayi gogsune dev gri kaya yapismis, sadece Durus ve Bekleme almis. taze_ayakkabi 180 ve 225 derecede birbirine kaynamis. aslan6 90/270 derecede kagit gibi yassi. fincan yamuk ve kahvesi tasmis. rex4 ayaginda kaide kalmis. kopek3 135 derecede yuzu erimis. c_tac2 tepe haci silinmis.

**Düzeltme:** Siyah cikan ucak3 ve taze_at goruntuleme/olcek hatasini duzelt; arka plan kayasi ve kaideyi ayikla; CLIP siniflandirmasinda taze_at ve taze_caydanlik yanlis tanimasini gider.

### ❌ Kaldı: Yon sarti: durusta canli govde, boyun, bas ve kuyrugu duz cizgide ve ileri bakar
5_durus_04 levhasinda Mermer bust 27 derece, Ozgurluk Heykeli 48 derece, Fok heykeli 9 derece, Kedi heykeli -9 derece yana donuk. kopek3 ve yeni_motor_kopek3 levhalarinda 0-315 derecede bas surekli yana donuk duruyor.

**Düzeltme:** Heykel ve bustlerin on yon hizasini duzelt; fotografta basi yana donuk hayvanlarda durus pozunu ileri bakacak sekilde hizala.

### ❌ Kaldı: Yan duran nesne: arac, sandalye, ayakkabi, kutu eksene paralel ve onu one bakar
5_durus_01 Yesil sehir otobusu, 5_durus_03 Terk edilmis otobus, 5_durus_08 Ofis yazicisi, 5_durus_05 Arp, 5_durus_07 Kiz cocuk ayakkabisi ve 5_durus_09 Cift kisilik yatak on karede yan yuzunu gosteriyor (90 derece donuk). 5_durus_09 Cicekli tac -81 derece, 5_durus_06 Dokum soba -24 derece, Eski mikrofon -18 derece donuk.

**Düzeltme:** Yesil sehir otobusu, Terk edilmis otobus, Ofis yazicisi, Arp, Kiz cocuk ayakkabisi, Cift kisilik yatak ve Cicekli tac modellerinin temel Y rotasyonunu 90 derece duzelt.

### ❌ Kaldı: Butunluk: eksik, fazla, kopuk parca veya ayni modelde iki ayri nesne olmamali
5_durus_05 Konserve ve sut (3 ayri nesne), 5_durus_08 Suslu hancer ve kini (2 ayri parca), 5_durus_07 Matruska bebekler (3 ayri bebek), 5_durus_04 Yol bariyeri ve koniler, 5_durus_03 Tarlada traktor sahnesi, 5_durus_09 Yemek masasi takimi ve Cay takimi tek modelde birden fazla ayri nesne iceriyor. Ayrica yeni_motor_fincan ve yeni_motor_otobus4 icinde kopuk artik parcalar var.

**Düzeltme:** Coklu nesne iceren hazir modelleri tek ana nesneye indirge veya ayir; foto motorunda kopuk zemin/serit artiklarini filtrele.

### ❌ Kaldı: Canli hareketleri: arka bacaklar calisir, yirtilma ve donuk hareket olmaz, adla uyar
5_yuruyen_canlilar ve 5_fil_ve_kaplumbaga_oyunda icinde Fil, Kaplan, Zurafa, Deve, Kaplumbaga arka bacaklari duzgun calisiyor ve yirtilma yok. Ancak 5_kosan_ve_kucuk_canlilar satir 4 Tavuk - Yurume (%0-%75) karelerinde bacaklar neredeyse donuk/oynamiyor; satir 1 Fil'de Kosu hareketi duruyor; 1_tanima_ve_hareket.txt icinde taze_ayi sadece Durus ve Bekleme almis.

**Düzeltme:** Tavuk yuruyusunde bacak adim genisligini artir, Fil icin Kosu yerine Hizli yurume kullan, taze_ayi gibi ayakta duran ayi/hayvanlara yuruyus ekle.

### ✅ Geçti: Oyun denemesi: her nesne kendi isini yapar ve Firlat dugmesi olmaz
6_nesne_denemesi_0, 6_nesne_denemesi_1, 6_nesne_denemesi_2 ve 6_nesne_denemesi_3 icindeki 20 nesnenin hicbirinde Firlat dugmesi yok; kimmildayan kilic, dolup dokulen kupa, yanan lamba, calisan gitar, sapka takma, ayakkabi adimi, durbun yakinlastirma, yangin sondurucu, isirilan hamburger, dart, zar, saat, TV ve bovling calisiyor.

### ❌ Kaldı: 5c_durus_ve_yon_olcumu.txt supheli satirlarinin dogrulanmasi ve giderilmesi
5c_durus_ve_yon_olcumu.txt icindeki 74 supheli satirdan Mermer bust, Ozgurluk Heykeli, Fok heykeli, Kedi heykeli, Arp, Ofis yazicisi, Cicekli tac, Dokum soba, Eski mikrofon, Konserve ve sut, Suslu hancer ve kini gercek kusur; buna karsin Yesil sehir otobusu, Terk edilmis otobus, Kiz cocuk ayakkabisi ve Cift kisilik yatak kusurlarini 5c kacirmis.

**Düzeltme:** Gercek yon/coklu parca kusurlarini duzelt, olcum betigine en-boy orani kontrolu ekleyerek yan duran arac ve ayakkabilari da yakala.

### ✅ Geçti: Arayuz yeniden tasarimi: acilir kapanir menu ve kaydirirken bozulmayan cubuklar
0_ekranlar_0, 0_ekranlar_1 ve 0_ekranlar_2 icinde altta 5 sekme, acilir kapanir bolumler, +/- dugmeleri ve sayi girisi goruluyor; 5_cubuk_hareket_ayari_indirme_secenekleri.txt dikey ve capraz kaydirmada ayarin bozulmadigini, sayfanin kaydigini ve geri/ileri almanin calistigini dogruluyor.

### ✅ Geçti: Hareket ayarlari, kutuphane ve Mixamo indirme secenekleri (hiz, FPS, skin, DAE/FBX/T-pozu)
5_cubuk_hareket_ayari_indirme_secenekleri.txt (hiz 2x, ayna+yerinde, kol acikligi, kirpma, tekrar, f24/f60, gorunumsuz, azaltma, FBX geri yukleme, T-durusu) ve 9b_collada_glb_geri_acma_ek_ayarlar.txt (DAE, GLB, birlestirme, poz sabitleme) tumu gecti.

### ✅ Geçti: Hazir modeller (577 adet) ve cansiz nesnelerin (kapi, dolap, tac, araba) parca hareketleri
1_cansiz_ve_hazir_0..2 icinde 577 hazir model, Kraliyet taci, Gotik dolap 4 kapisi, 2_kapaklari_acik_c_dolap1 (4 cekmece), 2_kapaklari_acik_c_dolap2 (1 kapi), c_kapi2 ve 9_fotograftan_dolapta_kapi_cekmece_bulma.txt parca hareketlerini dogruluyor.

### ❌ Kaldı: Kaydet/ac, tur degistirme ve disa aktarim tutarliligi
3_kaydet_ac_tur_degistir_disa_aktar.txt icinde kopek3 disa aktarilip geri acilinca klip sayisi 6'dan 5'e dustu, tur degistirilince kemik 33'ten 29'a, klip 5'ten 4'e indi ve et bosaldi; golfA da et bilgisini kaybetti; test SORUN 1 ile bitti.

**Düzeltme:** GLB geri acma ve tur degistirme sirasinda etiket (et), kemik ve klip verilerinin korunmasini sagla.

### ❔ Bakılamadı: Gelisme surecinde ve is bitiminde Gemini kontrolu
Verilen test ciktilari, kod farki ve ekran goruntulerinde Gemini inceleme veya onay kaydina dair somut kanit yok.

**Düzeltme:** Her asama ve son kontrol icin Gemini denetim ciktilarini test raporuna ekle.

## Görüntüler
- **yeni_motor_ucak3** (0/10): 8 yon karesinin tamami tamamen siyah ve bos, model hic gorunmuyor.
- **ucak3** (0/10): 8 yon karesinin tamami tamamen siyah ve bos; orta onizlemede ucak cok kucuk ve bulanik.
- **taze_at** (1/10): 8 yon karesi tamamen siyah/bos; fotograftaki atli sal/araba Tren olarak yanlis taninmis.
- **taze_ayi** (2/10): Arka plandaki dev gri kaya ayinin gogsune ve omzuna yapismis, basi bozuk, sadece Durus ve Bekleme almis.
- **fincan** (2/10): Fincan yana egilip yamulmus, kahve tasmis, kasik erimis metal lekeye donusmus.
- **yeni_motor_fincan** (3/10): 45-270 derecede tabagin altinda ve yaninda havada yuzen kopuk kirmizi/beyaz erimis seritler var.
- **yeni_motor_otobus4** (3/10): 135-315 derece arasinda otobusun altina ve yanina dev gri asfalt/zemin parcasi yapismis, tekerler ayrilmamis.
- **yeni_motor_minibus5** (3/10): 180-270 derecede gorunmeyen yanda buyuk siyah yirtik var, onu ezik; on kisim fotografta yok.
- **yeni_motor_aslan6** (3/10): Basin burnu ve cenesi at gibi asiri one uzayip bozulmus; arka sag ayak fotografta yok.
- **aslan6** (3/10): 90 ve 270 derecede govde kagit gibi yassi, 180 derece duz ve cansiz; arka sag ayak fotografta yok.
- **taze_caydanlik** (3/10): DIESEL PROPANE kulubesi Kamyon olarak yanlis taninmis, arka yuzde yazi ikilenmis, yanlar dikey akmis.
- **yeni_motor_c_firin1** (3/10): 90 ve 270 derecede yanlar yamuk takoz gibi, alt kenar dalgali erimis, arka yuz karanlik ve lekeli.
- **c_firin1** (3/10): Yanlar yamuk takoz seklinde, alt kenar erimis, 90/270 derecede renkli akma cizgileri var.
- **yeni_motor_c_telefon1** (4/10): Govde egik takoz gibi, ahize cokuk, arka yuz simsiyah ve ortasinda beyaz delik/nokta var.
- **rex4** (4/10): Ayaklarin altinda fotografin dikdortgen kaidesi kalmis, kuyruk ucunda duz pembe cikinti var.
- **heli6** (4/10): 90 derecede govde yassi/ezik, pervaneler egri, 180-225 derece gorunmeyen yan bulanik ve kizaklar eksik.
- **minibus5** (4/10): 135 derecede on cam erimis, arka teker yuvasi bozuk; on kisim fotografta yok.
- **taze_ayakkabi** (4/10): 180 ve 225 derecede iki ayakkabi birbirine kaynamis, 270 derecede bicim carpik.
- **c_telefon1** (5/10): Mikrofon ucu erimis siyah kutle, on panel beyaz patlamis, yan ve arka yuzler karanlik erimis.
- **yeni_motor_c_lamba1** (5/10): 45-315 derece arasinda tepe kisminda ve kubbe yanlarinda diken gibi sivri cikintilar var.
- **yeni_motor_c_gramofon1** (5/10): 135-225 derece arasinda tabanin arkasinda beyaz erimis kutle, huni icinde yesilimsi leke var.
- **yeni_motor_heli6** (5/10): Pervaneler egri ve 135 derecede fazla cubuklu, gorunmeyen yan koyu ve lekeli.
- **kopek3** (5/10): 135 derecede yuzu tamamen bulanik erimis, basi surekli yana donuk duruyor.
- **c_tac2** (5/10): Tepedeki hac tamamen silinip kapali kubbeye donusmus.
- **5_durus_04** (5/10): Mermer bust 27, Ozgurluk Heykeli 48, Fok ve Kedi heykeli 9 derece yana donuk; Yol bariyeri ve koniler coklu nesne.
- **5_durus_08** (5/10): Ofis yazicisi 90 derece yan duruyor; Suslu hancer ve kini 2 ayri parca.
- **5_kosan_ve_kucuk_canlilar** (5/10): Tavuk yuruyusunde bacaklar neredeyse donuk; Fil'de Kosu hareketi hala mevcut.
- **yeni_motor_c_tac2** (6/10): Arka ve yan alt kisimda fotograftan gelen ince siyah tel parcasi sarkiyor, yanlar koyu/bulanik.
- **yeni_motor_kopek3** (6/10): 225 derecede govde yaninda siyah leke/delik var, bas surekli yana donuk.
- **yeni_motor_insan4** (6/10): Kafadaki halka arkaya kivrilarak buyuk bir boynuza donusmus, ayaklar cok bitisik.
- **trex35** (6/10): 90/270 derecede govde biraz ince, kuyruk ucu soluk lekeli; ayaklar fotografta yok.
- **yeni_motor_trex35** (6/10): 180 ve 225 derecede sirtinda koyu cukur/leke var; ayaklar fotografta yok.
- **c_canta1** (6/10): Saplar ince ve dikenli, 180 derece arkada on kapak deseni aynalanmis.
- **c_dolap2** (6/10): 90/135/225/270 derece yan yuzler akmis bulanik ve kabartmali, arka yuz cok karanlik.
- **yeni_motor_c_dolap2** (6/10): Hizli motora dusmus; yan yuzler bulanik akmis, arka yuz cok karanlik.
- **otobus4** (6/10): 135 derecede arka yuz bulanik, 225 derecede on cam yamuk, tekerler duz doku.
- **5_durus_01** (6/10): Yesil sehir otobusu on karede yan yuzunu gosteriyor (90 derece donuk).
- **5_durus_03** (6/10): Terk edilmis otobus 90 derece yan duruyor; Tarlada traktor sahnesi coklu nesne.
- **5_durus_05** (6/10): Arp 90 derece yan duruyor; Konserve ve sut 3 ayri nesne; Ansiklopedi takimi coklu.
- **5_durus_07** (6/10): Kiz cocuk ayakkabisi 90 derece yan duruyor; Matruska bebekler 3 ayri nesne.
- **5_durus_09** (6/10): Cicekli tac -81 derece donuk; Cift kisilik yatak yan duruyor; Yemek masasi takimi ve Cay takimi coklu parca.
- **4_oyun_kontrolleri_2** (6/10): Pervazli oda kapisi ikinci karede kameradan tamamen kaybolmus.
- **golfA** (7/10): On cam beyaz patlamis, 180-270 derecede arka cam bulanik ve lekeli.
- **kamyon2** (7/10): 45/90 derecede kabin onu soluk pembe, 225/270 derecede arka branda burusuk erimis.
- **insan4** (7/10): Tepede kucuk sivri cikinti var, 180 derece arka yuz biraz karanlik.
- **c_gramofon1** (7/10): Kurma kolu eksik, huni arkasi soluk.
- **5_durus_00** (7/10): Canlilarin cogu duz, ancak Cehennem kurdu cok karanlik.
- **5_durus_06** (7/10): Dokum soba -24 derece, Eski mikrofon -18 derece hafif donuk.
- **z_godot_oyna_bolumu** (7/10): Kopek yuruyor; araba arka cami bulanik ve direksiyon cevirince arac yerinde duruyor.
- **yeni_motor_golfA** (8/10): On camda hafif beyaz leke ve arka camda bulaniklik var, 4 teker ve govde duzgun.
- **yeni_motor_kamyon2** (8/10): Arka branda 225 derecede hafif bulanik, yan yuzdeki MTC yazisi duz okunuyor.
- **c_lamba1** (8/10): Torna ile duzgun govde ama ust halka ici dolu blok seklinde.
- **c_kapi2** (8/10): Duzgun kapi kanadi ve kasa, sadece 180 derece arkada on yuz aynalanmis.
- **yeni_motor_c_kapi2** (8/10): Duzgun kapi kanadi ve kasa, 180 derece arkada on yuz aynalanmis.
- **c_koltuk1** (8/10): Saglam 4 ayak ve minder, 90/135 derecede kolcaklarda hafif puruz.
- **5_durus_02** (8/10): Dolap ve gemiler duzgun; Egri bugru masal dolabi stilize egri.
- **5_yuruyen_canlilar** (8/10): Fil, Kaplan, Zurafa, Deve ve Kaplumbaga yuruyuslerinde arka bacaklar hareket ediyor, yirtilma yok.
- **5_fil_ve_kaplumbaga_oyunda** (8/10): Fil arka bacaklariyla yuruyor, hortum dugmeleri uygun.
- **4_oyun_kontrolleri_0** (8/10): Araba, motosiklet, lokomotif, ekskavator kontrolleri ekranda duzgun.
- **4_oyun_kontrolleri_1** (8/10): Ucak, helikopter, tekne, kopek baligi kontrolleri ture uygun.
- **yeni_motor_c_canta1** (9/10): Canta govdesi ve saplar temiz, sadece 90/270 derecede sap ustunde hafif kalinlasma var.
- **yeni_motor_c_koltuk1** (9/10): Fotografa cok yakin, 180/225 derecede arka ayaklarda cok hafif puruz var.
- **c_dolap1** (9/10): Temiz kup form, arka yuz hafif soluk.
- **6_nesne_denemesi_0** (9/10): Top, kilic, kupa, gaz lambasi, gitar kendi isini yapiyor, Firlat dugmesi yok.
- **6_nesne_denemesi_1** (9/10): Koltuk, kovboy sapkasi, ayakkabi, el arabasi, durbun kendi isini yapiyor.
- **6_nesne_denemesi_2** (9/10): Yangin sondurucu, hamburger, aloe vera, ev, satranc kendi isini yapiyor.
- **6_nesne_denemesi_3** (9/10): Dart, karpuz zar, calar saat, eski TV, bovling kendi isini yapiyor.

## Ek bulgular
- **yuksek:** 1b_yeni_motor.txt testi null.dataset TypeError hatasi ve 30 sn sayfa zaman asimi ile cokuyor. (1b_yeni_motor.txt: TypeError: Cannot read properties of null (reading 'dataset') at rC ve TimeoutError: page.goto: Timeout 30000ms exceeded.)
- **yuksek:** Yuksek kalite secilse bile kapili ve buyuk araclarda sessizce Hizli motora dusuluyor (yerel3b.js kutuya kosulu), bu nedenle yeni_motor_c_dolap2 eski motor sonucuyla ayni. (kaynak/src/yerel3b.js icinde kutuya=ym&&(tn?.tur==='kapili'||iri&&!agir) satirinda ym=null yapiliyor.)
- **orta:** 5b_yuruyus_ve_fil_testi.txt testinde 404 (Not Found) kaynak yukleme hatasi var. (5b_yuruyus_ve_fil_testi.txt ilk satir: Failed to load resource: the server responded with a status of 404 (Not Found).)
- **orta:** Fotograf araba tanimasinda tekerlek sayisi yanlis/eksik bulunuyor. (1_tanima_ve_hareket.txt: otobus4 teker:0, minibus5 teker:2.)
- **orta:** 4_oyun_kontrolleri_2 Pervazli oda kapisi ikinci karede goruntuden tamamen kayboluyor. (4_oyun_kontrolleri_2 son iki kare.)
- **dusuk:** 9c_yazi_ve_kutuphane_hareketleri.txt icinde esya/tas/yapi/yemek/bitki kutuphanelerinde etiket olarak Insan / robot gorunuyor. (9c_yazi_ve_kutuphane_hareketleri.txt son 10 satir.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.