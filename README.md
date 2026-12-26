# Gemini denetim raporu
26.12.2026 23:48 · sürüm `2b62fec` · gemini-helium

**7 geçti, 7 kaldı, 0 bakılamadı**

EN KOTU 10 MODEL: 1) yeni_motor_ucak3 (Yuksek, 0/10: 8 aci siyah/bos) 2) ucak3 (Hizli, 0/10: 8 aci siyah/bos) 3) taze_gitar (Hizli, 1/10: aslinda el fotografi, yilan sanilmis, kagit gibi yassi) 4) yeni_motor_otobus4 (Yuksek, 2/10: altinda dev delikli zemin levhasi) 5) yeni_motor_aslan6 (Yuksek, 2/10: agiz uzayip bozulmus, arka bacaklar eksik) 6) aslan6 (Hizli, 2/10: yandan kagit gibi ince, arka bacaklar eksik) 7) fincan (Hizli, 2/10: yana yatmis, kahve kapak gibi, kasik erimis) 8) yeni_motor_kopek3 (Yuksek, 3/10: bas surekli yana donuk, yandan yassi, dil disari ucuyor) 9) yeni_motor_minibus5 (Yuksek, 3/10: onu fotografta kesik ama gorunmeyen yanda dev siyah delik) 10) yeni_motor_fincan (Yuksek, 4/10: tabagin yaninda havada kopuk erimis parcalar). GENEL SONUC: Arayuz tasarimi, cubuk korumasi, Mixamo yukleme/indirme secenekleri, 577 hazir modelin buyuk bolumunun duzgun durusu, oyun kontrollerinde 'Firlat' olmamasi ve yeni_motor_kamyon2 (yazilar duz okunuyor!), yeni_motor_golfA, yeni_motor_c_koltuk1, yeni_motor_c_tac2 gibi guclu ornekler cok iyi ilerleme gosteriyor. Buna karsin fotograftan uretimde (hem Yuksek hem Hizli ayarda) ciddi kalite aciklari suruyor; 1b_yeni_motor.txt testindeki cokus/404 hatalari, kopek3'te klip kaybi (6->5), taze_gitar'in yilan sanilmasi ve Mor spor ayakkabi/Bovling lobutu kusurlari giderilmeden tam 'gecti' verilemez.

## Şartlar
### ✅ Geçti: 1. Gorev: Mixamo hareketleri ve uygun ayarlar (lisans geregi serbest kutuphane + kendi Mixamo dosyasini yukleme).
0_ekranlar_1.jpg: insanda 24 hazir ve 403 kutuphane hareketi ile 'Mixamo dosyani yukle (FBX, DAE, GLB, BVH, ZIP)' dugmesi var. 5_cubuk_hareket_ayari_indirme_secenekleri.txt: kütüphane ekleme, ayna, yerinde, kol acikligi, kirpma, tekrar ve T duruslu FBX yukleme 'hepsi gecti'. 9c_yazi_ve_kutuphane_hareketleri.txt: 19 turde kutuphane ekleme basarili.

### ❌ Kaldı: 2. Gorev: Fotograftan yuz, kafa ve detaylarin 'Tripo gibi' duzgun uretilmesi (Yuksek ayar yeni_motor_* esas).
yeni_motor_ucak3 (8 aci tamamen siyah), yeni_motor_otobus4 (90-315 derecelerde delikli dev zemin levhasi), yeni_motor_aslan6 (45-315 derecelerde agiz at/timsah gibi uzamis, arka bacaklar bozuk), yeni_motor_kopek3 (90/270 derecede kagit gibi yassi, bas yana donuk), yeni_motor_fincan (tabak yaninda havada erimis kasik/seramik parcalari), yeni_motor_c_telefon1 (arkasi siyah/beyaz nokta, ahize ucuyor, kama govde), yeni_motor_heli6 (pervaneler yamuk/kirik), yeni_motor_c_firin1 (on cam burusuk, arkasi siyah kutle), yeni_motor_c_lamba1 (tepe ve govdeden sivri uzantilar cikiyor).

**Düzeltme:** Yuz/agiz ve ince parcalarda yeni motor geometrisi, zemin/arka plan maskesi temizligi ve ucak3 render/cikti hatasi duzeltilmeli.

### ✅ Geçti: 3. Gorev: Arayuz yeniden tasarimi (acilir kapanir menu, kaydirma cubuklarinin kazara bozulmamasi).
0_ekranlar_0..2.jpg: 'Kalite ve olcu', 'Vucut', 'Hareket ayarlari', 'Iskelet ve kareler' acilir kapanir bolumler, +/- dugmeleri ve sayisal kutu var. 5_cubuk_hareket_ayari_indirme_secenekleri.txt: dikey/capraz kaydirma ve dokunma ayari bozmuyor, geri/ileri al calisiyor.

### ✅ Geçti: 4. Gorev: Hareket hizi ayari ve Mixamo indirme secenekleri.
0_ekranlar_1.jpg ve 0_ekranlar_2.jpg: 1x hiz cubugu, Gorunum (Skin), FPS ve Kare azaltma secenekleri var. 5_cubuk_hareket_ayari_indirme_secenekleri.txt: hiz 2x, gorsuz, 24/60 kare, azaltma ve FBX geri yukleme 'hepsi gecti'.

### ✅ Geçti: 5. Gorev: Ek faydali ayarlar (birlestirme, poz sabitleme, disari/iceri aktarma, PNG/video).
9b_collada_glb_geri_acma_ek_ayarlar.txt: Collada ve GLB geri acma (fark %0.0), hareket birlestirme, poz sabitleme, resim ve video uretimi 'hepsi gecti'.

### ✅ Geçti: 6. Gorev: Her nesne (canli ve cansiz) icin daha fazla hazir ve detayli model.
5c_durus_ve_yon_olcumu.txt: toplam 577 model. 5_durus_00..09.jpg: hayvan, dino, kus, balik, bocek, insan, arac, bisiklet, tren, tank, ucak, heli, gemi, dolap, kapi, pencere, bina, heykel, bitki, yemek ve esya modelleri mevcut.

### ❌ Kaldı: Zorunlu test kararliligi ve kaydet/ac/tur degistir.
1b_yeni_motor.txt: cok sayida 404 konsol hatasi, sonunda 'TypeError: Failed to fetch', 'getBoundingClientRect' null hatasi ve toz.mjs TimeoutError cokusu var. 3_kaydet_ac_tur_degistir_disa_aktar.txt: 'SORUN 1' ve kopek3 icin 'FARK klip 6 5' (1 hareket kaybi).

**Düzeltme:** toz.mjs icindeki null/fetch cokusu ve 404 kaynaklar giderilmeli, kopek3 kaydet/cevir isleminde kaybolan 1 klip bulunmali.

### ❌ Kaldı: Zorunlu 1 (Yon): Durusta canlinin govde, boyun, bas ve kuyrugu ayni duz cizgide ileri bakmali.
5_durus_00.jpg icindeki hazir modeller duzgun hizali. Ancak fotograftan uretilen kopek3 ve yeni_motor_kopek3 modellerinde bas surekli yana donuk (0/45/135/180/225/315), yeni_motor_aslan6'da burun yana uzamis.

**Düzeltme:** Fotografta basi yana donuk canlilarda bas ekseni duzeltme veya poz normallestirme yapilmali.

### ❌ Kaldı: Zorunlu 2 (Yan duran nesne): Arac, sandalye, ayakkabi, kutu eksene paralel durmali.
5_durus_01..09.jpg icindeki hazir arac, mobilya ve ayakkabilar eksene paralel ve duz. Ancak Hizli motor fincan.jpg modelinde fincan 45/90/135/225/270 derecelerde yana capraz yatmis durumda.

**Düzeltme:** Hizli motordaki fincan/tabak eksen duzeltmesi (tabanEgim) guclendirilmeli.

### ❌ Kaldı: Zorunlu 3 (Butunluk): Eksik, fazla, kopuk, karismis parca veya ayni modelde iki nesne olmamali.
ucak3 ve yeni_motor_ucak3 tamamen siyah/bos; yeni_motor_otobus4 (zemin levhasi), yeni_motor_fincan (kopuk tabak/kasik parcalari), yeni_motor_heli6 (kirik pervane ve ekstra cubuk), yeni_motor_c_lamba1 (sivri cikintilar), yeni_motor_c_telefon1 (havada ahize), yeni_motor_minibus5 (siyah delik), yeni_motor_trex35 (sirtta delik), yeni_motor_insan4 (kafada boynuz gibi ip), taze_motosiklet (kask mantar gibi yapismis), aslan6 (eksik arka bacak, kagit gibi govde).

**Düzeltme:** Yeni motor ve hizli motor maske/geometri iyilestirmesi yapilmali; ucak3 bos render hatasi cozulmeli.

### ❌ Kaldı: Zorunlu 4 (Hareket): Bacak/kuyruk/kanat govdeye girmemeli, donuk olmamali, ture ve ada uymali.
5_yuruyen_canlilar.jpg ve 5_kosan_ve_kucuk_canlilar.jpg: Fil, Kaplan, Zurafa, Suslu deve (rahvan), Kaplumbaga, Jaguar ve T-Rex arka bacaklariyla yuruyor; Fil dörtnala/ziplama yapmiyor (5b_yuruyus_ve_fil_testi.txt). Ancak taze_gitar (el fotografi) yilan iskeleti alip 'Kobra durusu' yapiyor; 5_fil_ve_kaplumbaga_oyunda.jpg 'adim 1 sonu' karesinde Fil'in sag arka bileginde hafif burkulma var; 6_nesne_denemesi_1.jpg Mor spor ayakkabi 'adim 1 sonu' havada dik yukari ucuyor.

**Düzeltme:** El/bilinmeyen nesneye yilan rigi verilmesi engellenmeli; ayakkabi yuruyus adimi ve Fil arka sag ayak agirligi gozden gecirilmeli.

### ❌ Kaldı: Zorunlu 5 (Oyun denemesi): Her nesne kendi isini yapmali, Firlat dugmesi olmamali.
4_oyun_kontrolleri_0..2.jpg, 5_fil_ve_kaplumbaga_oyunda.jpg, 6_nesne_denemesi_0..3.jpg ve z_godot_oyna_bolumu.jpg: hicbir modelde 'Firlat' dugmesi yok; top, kilic, kupa, lamba, koltuk, sapka, el arabasi, durbun, yangin sondurucu, aloe vera, ev, satranc, dart, zar, calar saat, TV calisiyor. Ancak 6_nesne_denemesi_1.jpg Mor spor ayakkabi adim sonunda havada asili duruyor, 6_nesne_denemesi_3.jpg Bovling topu lobutlari basit duz beyaz dikdortgen bloklar gibi gorunuyor, 6_nesne_denemesi_0.jpg Klasik gitarda gorsel tepki yok, 6_nesne_denemesi_2.jpg Hamburger isirigi ici bos kesik gibi duruyor.

**Düzeltme:** Ayakkabi adim yuksekligi duzeltilmeli, bovling lobutlari gercekci silindir/lobut sekline getirilmeli, gitara hafif tel/titreşim tepkisi eklenebilir.

### ✅ Geçti: Zorunlu 6 (5c_durus_ve_yon_olcumu.txt SUPHELI kontrolu): Her supheli satir levhada kontrol edilmeli.
74 supheli satir 5_durus_04..09.jpg uzerinde kontrol edildi. DOGRU (gercekten acili/cok parcali): Fok heykeli (ustten ~9 derece yamuk, 5_durus_04), Kedi heykeli (dogal kivrim ~9 derece, 5_durus_04), Mermer bust (bas ~27 derece yana donuk, 5_durus_04), Kobra heykeli (2 ayri sutun/parca, 5_durus_04), Konserve ve sut (3 ayri urun, 5_durus_05), Yemek masasi takimi (coklu masa/sandalye, 5_durus_09). YANLIS ALARM (gorsel olarak duzgun, simetri bozuklugu veya alt parca sayisi nedeniyle isaretlenmis): Ozgurluk Heykeli (mesale kolu asimetrisi), Dogum gunu pastasi, Mikrodalga firin (5_durus_07 duz), Cekmeceli ofis masasi (5_durus_09 duz), Cop kutusu (yuvarlak), Ofis yazicisi (5_durus_08 duz), Pirinc masa lambasi, Cicekli tac (yuvarlak celenk), Ahsap cekic, Arp, Kurbagacik anahtari, Suslu hancer ve kini, Dokum soba, Eski mikrofon ve 2-4 alt parcali mobilya/esya satirlari.

### ✅ Geçti: Zorunlu 7: En kotu 10 modeli rapor basina yaz.
En kotu 10 model listesi ozet alaninin en basina eklendi; yuksek (yeni_motor_*) ve hizli (*) motorlar ayri degerlendirildi.

## Görüntüler
- **yeni_motor_ucak3 (Yuksek ayar - ucak3.jpg'de de siyah/bos, Hizli: 0/10 puan!)** (0/10): 8 acinin tamami tamamen siyah ve bos; model uretilememis veya goruntu alinmamis.
- **ucak3 (Hizli ayar - kucuk onizlemede ucak var ama sagdaki 8 aci bos!)** (0/10): Sagdaki 8 yon karesinin tamami tamamen siyah/bos.
- **taze_gitar (Hizli ayar - YANLIS etiketlenmis el fotografi!)** (1/10): Kaynak fotograf aslinda bir insan eli (gitar degil); uygulama bunu yilan (rig:yilan) sanip Kobra durusu eklemis. 90 ve 270 derecede bicak gibi duz/yassi.
- **yeni_motor_otobus4 (Yuksek ayar - 4 teker ayrilmis ama zemini bozuk!)** (2/10): Otobusun kendisi duzgun ancak 90/135/180/225/270/315 derecelerde altindan ve yanindan delikli, buyuk bir asfalt/zemin levhasi tasiyor.
- **yeni_motor_aslan6 (Yuksek ayar - kaynakta arka sol ayak kesik!)** (2/10): 0/45/90/135/270/315 derecelerde yuz ve agiz at/timsah gibi one uzayip deforme olmus. Kaynakta zaten olmayan arka sol ayak disinda diger arka ayak da 225/270 derecede eksik/bozuk; 45 derecede on ayaklar birlesik.
- **aslan6 (Hizli ayar - kaynakta arka sol ayak kesik!)** (2/10): 90 ve 270 derecede kagit gibi ince/yassi. Arka bacaklar 180/225/315 derecelerde kutuk/eksik, yuz arka taraftan belirsiz.
- **fincan (Hizli ayar - yamuk eksen!)** (2/10): Fincan 45/90/135/225/270 derecelerde yana capraz yatmis. Kahve duz kapak gibi ustu kapatmis, kasik tabaga eriyip bulasmis.
- **yeni_motor_kopek3 (Yuksek ayar - tek foto acisi yapismis!)** (3/10): Bas fotograftaki gibi surekli yana donuk (0/135/180/315). 90 ve 270 derecelerde govde kagit gibi dar/yassi. Pembe dil disari ucuyor, 225 derecede on bacaklar yamuk/ince.
- **yeni_motor_minibus5 (Yuksek ayar - onu ve on teker fotografta kesik!)** (3/10): On kisim ve on teker fotografta zaten yok (kesik), ancak gorunmeyen sol yanda (180/225/270) dev siyah delik/leke var. On yuz kararmis ve burusuk; tekerler ayrilmamis (teker:0).
- **yeni_motor_fincan (Yuksek ayar - tabak diklesmis ama parcalar dagilmis!)** (4/10): Tabak yatay ve fincan dik duruyor ama 45-270 derecelerde tabagin altinda/yaninda kopuk, erimis kasik ve seramik parcalari havada duruyor. Govde yuzeyi puturlu ve koyu.
- **yeni_motor_c_telefon1 (Yuksek ayar - kutunun arkasi siyah!)** (4/10): Ahize mikrofona ince cubukla havada bagli (90/270), govde dikdortgen degil kama gibi egik. 180/135/225 derecelerde arka yuz simsiyah ve ortasinda beyaz delik/nokta var. Soldaki kopuk ahize yok (fotoda kopuktu).
- **yeni_motor_heli6 (Yuksek ayar - pervane bozuk!)** (4/10): Ana pervaneler 45/90/135/180/225 derecelerde yamuk, kirik ve sarkik. 135/180/225 derecelerde kuyruga uzanan fazla egik cubuk/pervane var. Inis takimlari topak halinde.
- **yeni_motor_c_firin1 (Yuksek ayar - arkasi siyah erimis kutu!)** (4/10): On cam burusuk, alt kenar dalgali (45/315). 90/270 yanlar dikey cizgili ve ustu egimli/sivri. 180/225 arka yuz koyu siyah ve bombeli.
- **yeni_motor_trex35 (Yuksek ayar - ayaklar fotografta kesik!)** (4/10): Alt ayaklar fotografta zaten yok (kesik). 180/225/315 derecelerde sirtin ustunde buyuk acik delik/bosluk var, kuyruk ucunda delik/beyaz leke mevcut.
- **taze_motosiklet (Hizli ayar - tekerler ayrilmamis!)** (4/10): Gidondaki kask tum acilarda beyaz-mor mantar/bulut seklinde yapismis. Tekerlekler ayrilmamis (teker:0), jant telleri karisik.
- **c_tac2 (Hizli ayar - torna kapatmis!)** (4/10): Ustteki hac tamamen kaybolmus. Tac acik kemerli olmak yerine kapali yumurta/kutu gibi orulmus ve ortasinda yatay bant izi var.
- **c_firin1 (Hizli ayar - kama/erimis arka!)** (4/10): 90/270 yanlar ince kama gibi, 180/225 arka yuz cok koyu ve dokusuz, on cam burusuk.
- **kopek3 (Hizli ayar - bas surekli yana donuk!)** (4/10): 90 ve 135 derecelerde kafa yana yapismis ve burun/yuz bulanik leke gibi. Govde durusu 0/180 derecede kabul edilebilir ama 270 derecede dar ve egri.
- **minibus5 (Hizli ayar - onu ve on teker fotografta kesik!)** (4/10): Arka yuz (0/315) temiz, on yuz/teker fotografta yok; ancak 90/135/180 derecelerde on kisim bulanik sari kutu olarak kalmis ve sadece 2 teker ayrilmis.
- **yeni_motor_c_lamba1 (Yuksek ayar - govdeden dikenler cikiyor!)** (5/10): On gorunum ve isik renkleri iyi ama 45-315 derecelerde tepe halkasindan yatay duz parca ve orta kubbeden sivri dikenler disari firliyor. Arka islemeler bulanik.
- **c_canta1 (Hizli ayar - saplar yirtik!)** (5/10): 90/135/225/270 derecelerde saplar ince, sacakli ve dikenli. Yan profil fazla ucgen/sisman.
- **c_telefon1 (Hizli ayar - ses borusu duzlesmis!)** (5/10): Govde kutu sekli yeni motordan daha duzgun ancak siyah mikrofon kismi duzlesmis topak gibi, arka yuz koyu/duz.
- **yeni_motor_c_dolap2 (Yuksek ayar - on guzel, yanlar erimis!)** (6/10): On yuz (0/45/315) cok keskin ve detayli. Yanlar (90/135/225/270) asagi cekilmis bulanik doku ve ustlerde garip kabarti var; arka (180) cok koyu.
- **yeni_motor_c_gramofon1 (Yuksek ayar - metal mat, arka beyaz leke!)** (6/10): Genel form 8 acida basarili. Ancak pirinc parlakligi gitmis (mat alci gibi), borunun arkasinda (135/180/225) sari lekeler ve kol tabaninda beyaz erimis kutle var.
- **yeni_motor_insan4 (Yuksek ayar - tepede boynuz gibi ip!)** (6/10): Govde oranlari ve eklem cizgileri basarili. Ancak kafanin ustundeki aski ipi 45/90/135/270/315 derecelerde kalin kivrik boynuz/atkuyrugu gibi one egilmis. Ayaklar kutuk, eller eldiven gibi birlesik.
- **c_dolap2 (Hizli ayar - yanlar bulanik!)** (6/10): On yuz temiz, kutu duzgun; yan yuzler bulanik ahsap lekesi ve ust kenarda kabarti var, arka yuz koyu.
- **heli6 (Hizli ayar - rotor yeni motordan daha duzgun!)** (6/10): Ana pervane yeni motordaki kadar yamuk degil ama puruzlu. 90/135 derecelerde govde ve arka kisim lekeli, inis takimlari topak.
- **insan4 (Hizli ayar - kucuk govde/etek artigi!)** (6/10): Genel insan formu temiz, kafadaki ip ufak dik cikinti olmus. Orta uygulama karesinde bacak arasi/kasik bolgesinde hafif sarkma artigi var, yandan ince.
- **kamyon2 (Hizli ayar - dorse yazisi karisik!)** (6/10): Genel tir bicimi iyi ama yeni motordan daha bulanik. 180/270 derecelerde dorse yanindaki yazi karisik/terslesmis, arka kapilar (225) bulanik.
- **rex4 (Hizli ayar - kaide yapismis!)** (6/10): Fotograftaki dikdortgen kaide ayaklarda kalmis. Kuyruk ucunda pembe yuzgec/parlama artigi var, genel govde ve kafa temiz.
- **trex35 (Hizli ayar - ayaklar fotografta kesik!)** (6/10): Ayaklar fotografta zaten yok (kesik). Yeni motordaki sirt deligi burada yok; arka yuz biraz koyu ve camurlu.
- **yeni_motor_c_canta1 (Yuksek ayar - basarili!)** (7/10): 8 acida sekil ve deri dokusu gayet iyi. Yalnizca 90/135/225/270 derecelerde saplarda hafif bukulme/yapraklanma var.
- **yeni_motor_c_kapi2 (Yuksek ayar - duz kanat!)** (7/10): Kalinligi ve kenarlari cok duzgun. Arka yuz (180) on yuzun birebir ayni kopyasi, cerceve kenari duz bej.
- **yeni_motor_rex4 (Yuksek ayar - kaide temizlenmis!)** (7/10): Kaide buyuk olcude temizlenmis, dinozor govde/bacak/bas 8 acida basarili. Kuyruk ucunda pembe/beyaz yuzgec artigi var, 135/180 derecelerde bir kol kucuk.
- **c_araba2 (Hizli ayar - plaka ve far tahmini iyi!)** (7/10): Arka plaka okunakli, on yuzdeki tahmin far/izgara/plaka gayet inandirici. Yan ve tavan (135/270) hafif lekeli/bulanik.
- **c_dolap1 (Hizli ayar - temiz kutu!)** (7/10): Cekmeceler ve horoz deseni cok net. Arka yuzde (180) on yuz mavi-gri golge gibi tekrarlanmis, iki yana fazladan kulp kabartisi eklenmis.
- **c_gramofon1 (Hizli ayar - temiz sekil!)** (7/10): 8 acida bicim temiz. Pirinc doku mat bej gorunuyor, kol ayrintisi arkalarda zayif.
- **c_kapi2 (Hizli ayar - duz kanat!)** (7/10): Temiz duz kanat ve pervaz. Arka yuz on yuzun ayni kopyasi.
- **c_koltuk1 (Hizli ayar - temiz sandalye!)** (7/10): 8 acida bacaklar ve sirtlik saglam ve simetrik; arka yuz hafif koyu ve ince.
- **c_lamba1 (Hizli ayar - yeni motordan daha temiz!)** (7/10): Yeni motordaki sivri dikenler yok, sekil duzgun. Ancak govdedeki ajurlu delikler arka yuzlerde kaybolmus.
- **golfA (Hizli ayar - dengeli!)** (7/10): 4 teker ve oranlar duzgun, far/stop belirgin. Tavan ve cam bolgesi hafif puslu/bulanik.
- **otobus4 (Hizli ayar - yeni motordan cok temiz!)** (7/10): Yeni motordaki dev zemin levhasi burada YOK, govde gayet duzgun. Tek kusur tekerleklerin ayrilmamis olmasi (teker:0).
- **6_nesne_denemesi_0..3** (7/10): Firlat dugmesi hicbirinde yok, tum ozel dugmeler calisiyor. Kusurlar: Mor spor ayakkabi adim sonunda havada dik duruyor, Bovling lobutlari kaba beyaz dikdortgen bloklar, Hamburger isirigi ici bos kesik, Klasik gitar sadece ses (gorsel tepki yok).
- **yeni_motor_c_koltuk1 (Yuksek ayar - en iyi esyalardan!)** (8/10): 8 acida ayaklar, kolcaklar, oymali sirt ve sari minder cok tutarli. Arka yuz biraz koyu, 45/315 derecede sag kolcakta minik puruz.
- **yeni_motor_c_tac2 (Yuksek ayar - hac ve kadife harika!)** (8/10): 8 acida hac saglam, kadife ve mucevher detaylari cok guzel. Arka alt kenardan (90-315) ince sarkik tel artigi uzaniyor (fotodaki sag kenar izinden).
- **yeni_motor_golfA (Yuksek ayar - cok gercekci!)** (8/10): 4 teker, izgara, farlar ve arka stoplar 8 acida butun ve temiz. Arka cam (225/270) hafif bulanik.
- **yeni_motor_kamyon2 (Yuksek ayar - yazi aynalanmamis!)** (8/10): Tir orani, tekerler ve kabin cok temiz. 'MTC plus s.r.o.' yazisi her iki yanda (90/135/270) duz okunuyor! Yalniz arka kapi (225) sade/bulanik mavi.
- **2_kapaklari_acik_c_dolap1 (Oynar parca testi!)** (8/10): 4 cekmece de duzgun one aciliyor; orta cekmece kulpsuz olsa da aciliyor, horoz resmi net.
- **2_kapaklari_acik_c_dolap2 (Oynar parca testi!)** (8/10): On oymali kapak soldaki menteseden duzgun aciliyor; ic derinlik biraz sade ama inandirici.
- **5_durus_00..09 (577 hazir model kontrolu!)** (8/10): Cok buyuk cogunluk duz, paralel ve saglam. Viktorya sokak lambasi, Kupa bardak, Mizrak, Sokak lambasi, Cehennem kurdu ve Klavye koyu/ince oldugu icin zor gorunuyor; Pizza kamyoneti ustunde yana tasan buyuk pizza dilimi var.
- **5_yuruyen_canlilar / 5_kosan_ve_kucuk_canlilar** (8/10): Fil, Kaplan, Zurafa, Suslu deve (rahvan), Kaplumbaga, Jaguar ve T-Rex arka bacaklari aktif hareket ediyor. Tavuk ve Ordek adimlari cok kucuk/hafif.
- **5_fil_ve_kaplumbaga_oyunda** (8/10): Filde Ziplama/Firlat yok (Hortum kaldirma, Hortumla yeme, Hizlan); Kaplumbagada sadece Hizlan. Fil 'adim 1 sonu' karesinde sag arka bilekte hafif burkulma var.
- **0_ekranlar_0..2 (Arayuz!)** (8/10): Acilir kapanir bolumler, +/- dugmeleri, sayisal kutu ve Mixamo yukleme alani duzenli. 0_ekranlar_0 kare 2'de kaydirma sonrasi ust satir yarim kesik gorunuyor.
- **1_cansiz_ve_hazir_0..2** (8/10): Kategori filtreleri, renk/puruzluluk ayari ve hazir/fotograftan dolap-kapi kurulumu duzgun. 1_cansiz_ve_hazir_2'de '4 parca bulundu' / '1 parca bulundu' bildirimi ilk hareket satirini kismen ortuyor.
- **3_her_tur_kutuphane_0..1** (8/10): Her ture ozel kutuphane hareketleri duzgun ekleniyor. Bildirim kutusu alt satirlari kismen ortuyor.
- **4_oyun_kontrolleri_0..2 / z_godot_oyna_bolumu** (8/10): Her ture ozel kontroller (direksiyon, gidon, palet, dumen, yuzme, ucma, yurume) mevcut ve calisiyor. Pervazli oda kapisi son karede kamera cime donmus; lokomotifte fren basili oldugu icin hiz 0 km/sa.

## Ek bulgular
- **yuksek:** ucak3 hem Hizli hem Yuksek motorda 8 acida tamamen siyah/bos cikti. (ucak3.jpg ve yeni_motor_ucak3.jpg (0-315 derecelerin tamami siyah).)
- **yuksek:** taze_gitar test dosyasi aslinda bir insan eli fotografi ve uygulama eli yilan (kobra) sanarak yanlis iskelet/hareket takti. (1_tanima_ve_hareket.txt ('taze_gitar ... tur:yilan, rig:yilan, Kobra durusu') ve taze_gitar.jpg.)
- **yuksek:** Yeni motor test betigi cokuyor ve cok sayida 404 konsol hatasi veriyor. (1b_yeni_motor.txt: '[k] Failed to load resource ... 404', 'TypeError: Failed to fetch', 'getBoundingClientRect' null hatasi ve toz.mjs TimeoutError.)
- **orta:** Kaydet/cevir/disa aktar testinde kopek3 modelinde 1 hareket klibi kayboluyor. (3_kaydet_ac_tur_degistir_disa_aktar.txt: 'FARK klip 6 5' ve 'SORUN 1'.)
- **orta:** Bazi arac fotograflarinda tekerlekler ayrilmiyor (teker:0 veya 2). (1_tanima_ve_hareket.txt: otobus4 teker:0, taze_motosiklet teker:0, minibus5 teker:2. 1b_yeni_motor.txt: minibus5 teker:0.)
- **orta:** Mor spor ayakkabi modeli aslinda pembe renkli ve adim sonunda havada asili kaliyor. (5_durus_07.jpg ve 6_nesne_denemesi_1.jpg (Mor spor ayakkabi 'adim 1 sonu').)
- **dusuk:** Koyu/ince bazi hazir modeller siyah zeminde cok zor seciliyor (Viktorya sokak lambasi, Kupa bardak, Mizrak, Sokak lambasi, Klavye, Cehennem kurdu). (5_durus_00.jpg, 5_durus_04.jpg, 5_durus_07.jpg, 5_durus_08.jpg.)
- **dusuk:** Collada testinde birden fazla Three.js ornegi uyarisi ve eski ColladaLoader uyarisi var; Godot testinde normalized normal uyarilari var. (9b_collada_glb_geri_acma_ek_ayarlar.txt ve 4_godot.txt.)
- **dusuk:** Toast bildirim kutulari dar telefon ekraninda listenin satirlarini kismen ortuyor. (1_cansiz_ve_hazir_2.jpg, 3_her_tur_kutuphane_0.jpg ve 3_her_tur_kutuphane_1.jpg.)
- **dusuk:** 4_godot.txt icindeki yavru kopek ham JSON bilgisinde 'Otlama' ve 'Kukreme' adlari gorunuyor (arayuzde Koklama ve Havlama olarak dogru cevriliyor). (4_godot.txt ('dort acildi [Yavru kopek... [Otlama, Kukreme]]') ve z_godot_oyna_bolumu.jpg.)
- **dusuk:** Pizza kamyoneti ustten bakista yana belirgin tasan pizza dilimi sekli gosteriyor. (5_durus_01.jpg (Pizza kamyoneti, 3. sutun ustten gorunum).)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.