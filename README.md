# Gemini denetim raporu
02.01.2027 07:50 · sürüm `3f5d5dc` · gemini-4-hydrogen

**4 geçti, 8 kaldı, 1 bakılamadı**

EN KOTU 10 MODEL: 1) ucak3 ve yeni_motor_ucak3 (8 yonde tamamen siyah/bos), 2) yeni_motor_otobus4 (yanina zemin parcasi yapismis), 3) fincan (tabaga eriyip duzlesmis), 4) taze_caydanlik (Saat sanilip yassi diske donmus), 5) taze_lamba (ortadan ikiye bolunup kopmus), 6) taze_kedi (yuzu tamamen erimis, kollar yapismis), 7) yeni_motor_fincan (tabak altinda kopuk parcalar), 8) yeni_motor_aslan6 (burnu asiri uzamis, ince govde), 9) yeni_motor_minibus5 (yan kapida siyah yama, onu burusuk), 10) yeni_motor_kopek3 ve kopek3 (on bacak havada / yuz erimis). GENEL DURUM: Arayuz, acilir kapanir menuler, cubuk korumasi, Mixamo/hiz/indirme secenekleri, 20 nesneli oyun denemesi ve Fil/Kaplan/Deve/Zurafa yuruyusleri iyi calisiyor. Ancak 1b_yeni_motor.txt testinin cokmesi, kopek3 kaydet/ac klip kaybi (SORUN 1), ucak/otobus/fincan/taze foto modellerindeki agir bozulmalar, c_dolap1 orta panelinin cekmece sanilmasi, Tavuk yuruyusunun donuk kalmasi ve 5c listesindeki 7 gercek yon/butunluk kusuru (Mermer bust, Konserve ve sut, El feneri, Cay takimi vb.) nedeniyle uygulama su haliyle KALDI.

## Şartlar
### ✅ Geçti: 1. Gorev ve 6. Gorev: Mixamo hareketleri, uygun ayarlar ve canli/cansiz hazir modeller
0_ekranlar_1 (Kutuphane 403 hareket, Mixamo FBX/DAE/GLB/BVH/ZIP yukleme), 1_cansiz_ve_hazir_0 (577 hazir model), 3_her_tur_kutuphane_0 ve 1, 9c_yazi_ve_kutuphane_hareketleri.txt (hepsi gecti).

### ❌ Kaldı: 2. Gorev ve fotograf motoru (Yuksek ve Hizli ayar): gorselden 3B uretim, kafa/yuz ve detay cizimi
1b_yeni_motor.txt testi 'TypeError: Cannot read properties of null (reading dataset)' ve 30000ms TimeoutError ile coktu. ucak3 ve yeni_motor_ucak3 8 yonde tamamen siyah/bos. yeni_motor_otobus4 yaninda zemin parcasi yapismis, yeni_motor_aslan6 burnu asiri uzamis, yeni_motor_fincan ve fincan erimis/kopuk, taze_lamba ikiye bolunmus, taze_caydanlik Saat sanilmis, taze_kedi yuzu erimis.

**Düzeltme:** 1b_yeni_motor.txt null.dataset hatasi ve ucak3/yeni_motor_ucak3 bos ciktisi cozulmeli; yeni_motor arka plan/zemin ayiklamasi ve derinlik tahmini duzeltilmeli.

### ✅ Geçti: 3. Gorev: Arayuz yeniden tasarimi, acilir kapanir menu ve cubuk kaydirma korumasi
0_ekranlar_0..2 (Vucut, Yuz, Hareket ayarlari, Iskelet ve kareler acilir kapanir; +/- ve sayi girisi mevcut) ve 5_cubuk_hareket_ayari_indirme_secenekleri.txt (dikey/capraz kaydirmada ayar degismez, hepsi gecti).

### ✅ Geçti: 4. Gorev: Hareket hiz ayari ve Mixamo indirme secenekleri
0_ekranlar_1 (Hiz, Kollarin govdeden acikligi, Bastan kirp), 0_ekranlar_2 (FBX, Gorunum/Skin, FPS, Kare azaltma), 5_cubuk_hareket_ayari_indirme_secenekleri.txt ve 9b_collada_glb_geri_acma_ek_ayarlar.txt (hepsi gecti).

### ❌ Kaldı: Cansizlar: kapi, dolap, tac, araba (hazir ve fotograftan parca bulma)
Hazir modeller 1_cansiz_ve_hazir_0..2 ve 7_hazir_modeller_kapi_tac_dolap_araba.txt icinde gecti; ancak fotograftan c_dolap1 (2_kapaklari_acik_c_dolap1) kulpsuz orta paneli de cekmece gibi disari aciyor ve c_dolap2 (2_kapaklari_acik_c_dolap2) kapisi acilirken ust kenar cerceveye degiyor.

**Düzeltme:** cekmeceli dolapta kulpsuz sabit orta panelin cekmece olarak secilmesi engellenmeli.

### ❌ Kaldı: Kaydet/ac, tur degistirme ve disa aktarma tutarliligi
3_kaydet_ac_tur_degistir_disa_aktar.txt icinde kopek3 icin 'FARK klip 6 5' (klip sayisi 6'dan 5'e dustu) ve dosya sonunda 'SORUN 1' raporu var.

**Düzeltme:** GLB/kayit geri acmada kaybolan klip sorunu giderilmeli.

### ❌ Kaldı: Sart 1 - Yon: 5_durus_*.jpg levhalarinda govde, boyun, bas ve kuyruk ayni duz cizgide ve ileri bakar
5_durus_00.jpg icinde Ofkeli boga ustten bakista bas ve kuyruk yana egik, Disi aslan ve Tilki kuyruklari hafif yana donuk; 5_durus_04.jpg icinde Mermer bust basi 27 derece yana donuk, Fok heykeli ve Kedi heykeli hafif yana kivrik.

**Düzeltme:** Ofkeli boga, Mermer bust, Fok heykeli ve Kedi heykeli eksen ve bakis yonleri duzeltilmeli.

### ❌ Kaldı: Sart 2 - Yan duran nesne: arac, sandalye, ayakkabi, kutu eksene paralel ve onu one bakar
5_durus_07.jpg icinde Klasik erkek ayakkabisi ve Kiz cocuk ayakkabisi onden bakis karesinde yan profil gosteriyor (90 derece donuk); 5_durus_06.jpg icinde El feneri yatay yan duruyor.

**Düzeltme:** Klasik erkek ayakkabisi, Kiz cocuk ayakkabisi ve El feneri on yonleri +Z eksenine cevrilmeli.

### ❌ Kaldı: Sart 3 - Butunluk: eksik, fazladan, kopuk parca veya ayni modelde iki ayri nesne olmamali
5_durus_05.jpg Konserve ve sut (3 ayri nesne), 5_durus_08.jpg Suslu hancer ve kini (2 ayri nesne), 5_durus_09.jpg Cay takimi (ayri parcalar); foto modellerde yeni_motor_otobus4 yaninda zemin parcasi, yeni_motor_fincan altinda kopuk parcalar, taze_lamba ikiye bolunmus, yeni_motor_c_lamba1 tepesinde fazladan cikinti var.

**Düzeltme:** Konserve ve sut gibi coklu ayri nesneler ayrilmali; yeni_motor maske/derinlik artigi temizlenmeli.

### ❌ Kaldı: Sart 4 - Hareket: bacak/kuyruk/kanat govdeye girmemeli, donuk hareket olmamali, fil ziplamamali
5_yuruyen_canlilar.jpg ve 5_fil_ve_kaplumbaga_oyunda.jpg icinde Fil, Kaplan, Zurafa, Suslu deve, Kaplumbaga, Ordek ve T-Rex yuruyusu/kosusu duzgun (arka bacaklar calisiyor, fil ziplamiyor, ayak yirtilmasi yok); ancak 5_kosan_ve_kucuk_canlilar.jpg icinde Tavuk yuruyusu neredeyse donuk/yerinde sayiyor ve 5b_yuruyus_ve_fil_testi.txt icinde 404 hatasi var.

**Düzeltme:** Tavuk yuruyus animasyonunda bacak adim genligi artirilmali ve 404 kaynagi duzeltilmeli.

### ✅ Geçti: Sart 5 - Oyun denemesi: her nesne kendi isini yapar, ilgisiz dugme ve Firlat dugmesi yok
6_nesne_denemesi_0..3.jpg (20 nesne) ve 5_fil_ve_kaplumbaga_oyunda.jpg: Top sutlaniyor, Kilic savrulup kutulari deviriyor, Bardak dolup bosaliyor, Lamba yaniyor, Durbun yakinlastiriyor, Yangin sondurucu kopuk puskurtuyor, Zar atiliyor, Dart ok atiyor, Saat caliyor, TV aciliyor, Bovling lobutlari devriliyor; hicbirinde Firlat dugmesi yok.

### ❌ Kaldı: Sart 6 - 5c_durus_ve_yon_olcumu.txt icindeki her SUPHELI satirin levhada tek tek dogrulanmasi
5_durus_04..09 levhalarina gore 74 SUPHELI: DOGRU KUSUR olanlar: Fok heykeli (govde kivrik), Kedi heykeli (hafif donuk), Mermer bust (27 derece donuk), Konserve ve sut (3 ayri nesne), El feneri (yan duruyor), Suslu hancer ve kini (2 ayri nesne), Cay takimi (ayri nesneler). KISMI/YAPISAL AYRI PARCA ama duzgun duranlar: Kobra heykeli, Ansiklopedi takimi, Lastik cizme, Satranc takimi, Yemek masasi takimi. YANLIS ALARM (one bakiyor ve butun, asimetrik parcadan supheli cikmis): Ozgurluk Heykeli, Dogum gunu pastasi, Ahsap hoparlor, Ahsap kova, Ahsap kuyruklu piyano, Ahsap masa, Ahsap merdiven, Ahsap radyo, Ahsap cekic, Antika mec, Arp, Balta, Basketbol potasi, Beyzbol sopasi, Boru lamba, Dambil, Dart tahtasi, Deri bar taburesi, Deri evrak cantasi, Desenli koltuk, Dokum soba, Durbun, El radyosu, Eski mikrofon, Guvenlik kamerasi, Kaykay, Kurbagacik anahtari, Kirmizi ekmek kizartma makinesi, Mavi ofis koltugu, Mektuplu sise, Metal calisma masasi, Mikrodalga firin, Moka demligi, Mizrak, Ocak, Ofis yazicisi, Okul sirasi, Park banki, Pirinc masa lambasi, Pirinc vazo, Savas cekici, Silindir sapka, Siyah kuyruklu piyano, Sokak lambasi, Su sisesi, Suslu gurz, Suslu cerceve, Tahta oyuncak tren, Teyp, Ukulele, Yangin muslugu, Yatik sarap ficisi, Yesil berjer, Yuvarlak metal gozluk, Yuvarlak yemek masasi, Cekmeceli ofis masasi, Cekmeceli calisma masasi, Cicekli tac, Cicekli vazo, Cop kutusu, Odul kupasi, Somine saati.

**Düzeltme:** Gercek kusur olan 7 model (ozellikle Mermer bust, Konserve ve sut, El feneri, Cay takimi) duzeltilmeli.

### ❔ Bakılamadı: Gemini denetimiyle ilerleme
Verilen test ciktilari ve kod farkinda Gemini incelemesine dair dogrulanabilir kayit yok.

## Görüntüler
- **yeni_motor_ucak3** (1/10): Yüksek ayar: 8 acinin tamami tamamen siyah ve bos, model hic cizilmemis.
- **ucak3** (1/10): Hizli ayar: onizlemede ucak var ama 8 yonde tamamen siyah ve bos.
- **yeni_motor_otobus4** (2/10): Yüksek ayar: otobusun yanina/altina duz gri asfalt/zemin levhasi yapismis.
- **fincan** (2/10): Hizli ayar: fincan tabagin icine eriyip yassilasmis, ic kismi yana egik, kasik topak olmus.
- **taze_caydanlik** (2/10): Hizli ayar: caydanlik Saat olarak taninmis ve dik duran yassi sekizgen diske donusmus.
- **taze_lamba** (2/10): Hizli ayar: lamba ortadan ikiye bolunmus, govde yanlara sacilmis ve tabandan kopuk duruyor.
- **taze_kedi** (3/10): Hizli ayar: kizin yuzu tamamen erimis/belirsiz, kollar goguste yapismis, kulak taci sivri tepe olmus.
- **yeni_motor_fincan** (3/10): Yüksek ayar: tabagin altinda havada kopuk parcalar var, kasik fincana yapisik ve doku koyu.
- **yeni_motor_aslan6** (3/10): Yüksek ayar: aslanin burnu asiri uzun ve bozuk, 90/270 derecede govde ince, arka bacaklar kutuk (arka sag bacak fotografta yok).
- **aslan6** (3/10): Hizli ayar: 90 ve 270 derecede kagit gibi ince, arka yuzu duz ve bulanik.
- **yeni_motor_minibus5** (3/10): Yüksek ayar: gorunmeyen yan kapida dev siyah yama, on kisim burusuk ve yanik gibi (on teker fotografta yok).
- **yeni_motor_kopek3** (4/10): Yüksek ayar: 90/270 derecede asiri ince, 225 derecede on bacak havada/kopuk, arka tarafta da dil lekesi var.
- **kopek3** (4/10): Hizli ayar: 135 derecede gorunmeyen yuz tamamen erimis ve gozsuz, bas yana donuk kaliyor.
- **yeni_motor_c_firin1** (4/10): Yüksek ayar: yanlardan (90/270) yamuk ve erimis, arka yuz koyu lekeli, alt kenar dalgali.
- **c_firin1** (4/10): Hizli ayar: yanlardan egik/yamuk kutu, arka yuz koyu ve dalgali.
- **yeni_motor_c_telefon1** (4/10): Yüksek ayar: soldaki ahize kayip, govde kutu yerine egik takoz olmus, arkada beyaz nokta var.
- **yeni_motor_trex35** (4/10): Yüksek ayar: kuyruk ucunda beyaz delik/leke ve sirt kismi iceri cokmus (bacaklar fotografta yok).
- **heli6** (4/10): Hizli ayar: pervaneler kalin ve dalgali, inis kizaklari erimis, 90 dereceden govde ezik.
- **yeni_motor_c_gramofon1** (5/10): Yüksek ayar: ahsap kaidenin arkasinda beyaz/gri yumru yapisik, boru arkasi lekeli, kurma kolu kopuk.
- **yeni_motor_c_lamba1** (5/10): Yüksek ayar: tepede yana uzanan garip beyaz cikinti ve orta kenarda dikensi artikklar var.
- **yeni_motor_heli6** (5/10): Yüksek ayar: pervaneler 135 derecede carpik/bolunmus, inis kizaklari yumrulu.
- **minibus5** (5/10): Hizli ayar: on yuz erimis ve bulanik (on teker/tampon fotografta yok), yan taraf daha temiz.
- **c_telefon1** (5/10): Hizli ayar: soldaki asili ahize eksik, arka ve yanlar cok karanlik ve bulanik.
- **c_tac2** (5/10): Hizli ayar: tepedeki hac erimis, tac yumurta gibi kapali kubbeye donmus, 90/270 bulanik.
- **2_kapaklari_acik_c_dolap1** (5/10): Kulpsuz orta panel de 4. cekmece gibi disari aciliyor, cekmece yanlari duz gri.
- **yeni_motor_insan4** (6/10): Yüksek ayar: kafadaki aski halkasi yana/arkaya uzanan ibik olmus, yan profil biraz ince.
- **yeni_motor_rex4** (6/10): Yüksek ayar: ayak altindaki kaide erimis, kuyruk ucunda pembe-gri arka plan artigi kalmis.
- **rex4** (6/10): Hizli ayar: kaide korunmus ama kuyruk ucunda pembe arka plan lekesi var, arka yuz bulanik.
- **trex35** (6/10): Hizli ayar: govde dolgun ama 225 derecede arka sirt koyu/bulanik (bacaklar fotografta yok).
- **c_araba2** (6/10): Hizli ayar: gorunmeyen on yuzde (225) boyali kutu farlar, tavan cami lekeli, tekerler hafif dalgali.
- **c_canta1** (6/10): Hizli ayar: 90 ve 270 derecede saplarda tirtikli/dikenli geometrik bozulma var.
- **yeni_motor_c_tac2** (7/10): Yüksek ayar: tac ve hac guzel ama arka alt kenardan ince siyah tel artigi sarkiyor.
- **yeni_motor_c_dolap2** (7/10): Yüksek ayar: on ve arka duzgun, yan yuzler hafif bulanik/cizgili.
- **c_dolap2** (7/10): Hizli ayar: on duzgun, yan yuzler hafif bulanik.
- **c_dolap1** (7/10): Hizli ayar: on guzel ama arkada (180) cekmece ve horoz deseni golge gibi tekrarlanmis.
- **c_gramofon1** (7/10): Hizli ayar: kaide yeni_motor'a gore temiz ama kurma kolu kayip ve boru arkasi hafif puruzlu.
- **c_koltuk1** (7/10): Hizli ayar: bacaklar ve kolcaklar ayrik ve temiz, sirt arkasi hafif bulanik.
- **golfA** (7/10): Hizli ayar: genel hat iyi ama on cam soluk ve arka kapakta (225) boyali stop lekeleri var.
- **kamyon2** (7/10): Hizli ayar: obur yandaki MTC yazisi okunuyor ama on cam soluk ve dorse arkasi bulanik.
- **insan4** (7/10): Hizli ayar: yan kalinlik iyi ama hareketli onizlemede bacak arasinda hafif puruz gorunuyor.
- **otobus4** (7/10): Hizli ayar: zemin artigi yok ve temiz kutu, ancak arka yuz koyu ve tekerlekler taninmamis (teker:0).
- **2_kapaklari_acik_c_dolap2** (7/10): Kapak aciliyor ancak ust kenar cerceveye hafif surtuyor ve ici duz ahsap blok.
- **5_kosan_ve_kucuk_canlilar** (7/10): Fil kosusu ziplamiyor, Kaplan/Jaguar/Ordek/T-Rex iyi; ancak Tavuk yuruyusu neredeyse sabit/donuk.
- **yeni_motor_c_canta1** (8/10): Yüksek ayar: iki sap da her acidan ayrik ve temiz, arkasi duzgun; sap ustleri cok hafif dalgali.
- **yeni_motor_c_koltuk1** (8/10): Yüksek ayar: dort ayak ve kolcaklar cok temiz ayrilmis, sirt arkasi hafif koyu.
- **yeni_motor_golfA** (8/10): Yüksek ayar: tekerler ve kasa tum acilarda duzgun, arka bagaj kismi cok hafif bulanik.
- **yeni_motor_kamyon2** (8/10): Yüksek ayar: gorunmeyen yandaki MTC yazisi ters donmeden okunuyor, arka kapak hafif dalgali.
- **c_lamba1** (8/10): Hizli ayar: torna ile cok simetrik ve temiz cikmis, ust halka hafif basit.
- **c_kapi2** (8/10): Hizli ayar: duz kapi kanadi temiz, pervaz rengi duz ve alt kenar fotograftan hafif kesik.
- **yeni_motor_c_kapi2** (8/10): Yüksek ayar: kanat olarak temiz kurulmus, pervaz rengi duz.
- **6_nesne_denemesi_0..3** (8/10): Tum nesneler kendi isini yapiyor; yalniz Klasik gitar gorunur hareket etmiyor ve Mor spor ayakkabi havada yuruyor.
- **5_yuruyen_canlilar** (9/10): Fil, Kaplan, Zurafa, Deve, Kaplumbaga yuruyuslerinde arka bacaklar ve on sag ayak duzgun calisiyor.
- **5_fil_ve_kaplumbaga_oyunda** (9/10): Fil ve Kaplumbaga oyunda duzgun yuruyor, uygun dugmeler var ve Firlat yok.

## Ek bulgular
- **yuksek:** 1b_yeni_motor.txt otomatik testi JavaScript hatasi (null.dataset) ve zaman asimiyla cokmus; APK yuksek kalite motoru web testinde dogrulanamadi. (1b_yeni_motor.txt: TypeError: Cannot read properties of null (reading 'dataset') at pC ve TimeoutError 30000ms.)
- **yuksek:** otobus4 fotograftan uretimde tekerlekler ayirt edilemedi (teker:0), bu nedenle tekerlek donusu calismiyor. (1_tanima_ve_hareket.txt (otobus4 teker:0) ve otobus4 ekran goruntusu uyarisi.)
- **orta:** 4_godot.txt icinde insan modelinin klip adlari Ingilizce (Dance, Idle, Jump, Kick, Run, Walk, Wave) gorunuyor. (4_godot.txt insan satiri ve Adam oyun denemesi.)
- **orta:** 3_her_tur_kutuphane_0 ve 1 icinde Askeri helikopter (Havalanma) ve Cift kanatli eski ucak (Kalkis ve tirmanma) onizleme kamerasindan cok uzak/kucuk kalmis. (3_her_tur_kutuphane_0 (Askeri helikopter) ve 3_her_tur_kutuphane_1 (Cift kanatli eski ucak).)
- **dusuk:** 5b_yuruyus_ve_fil_testi.txt sirasinda 404 kaynak hatasi olusmus. (5b_yuruyus_ve_fil_testi.txt ilk satiri: Failed to load resource: 404 (Not Found).)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.