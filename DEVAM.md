SIRA: Toprak (Claude) 01.01.2027 18:20

# Görev: Çağ Paketi 1, Geç Triyas (dal: wip/gec-triyas, yalnız TEST)
İstek: AZAT, 01.01.2027 17:17. Model Üretme içinde oynanabilir çağ çevresi: 3 bölüm, 7 bölge, canlılar kendi yerinde ve zamanında, AAA görüntü hattı, fosil kanıtı ile yorum ayrı.
> 2 Ocak 12:45: Yayın denendi. Bulut tarayıcıda WebGL2 kapalı olduğu için model açılmıyordu, uygulama kusuru değil; hata yazısı artık bunu ayırıyor. Salon kadrajı gövdenin gerçek ortasına göre. Jura işi bitti; AZAT'ın telefon denemesi ve kök onayı bekleniyor.

## YOK OLUŞ MODELLERİ VE TANIKLIK HAREKETLERİ (Toprak, 2 Ocak 2027 16:20) SÜRÜYOR
- İstek: `YOKOLUS.md` (AZAT'ın düzenlediği metin). Katı modeller + 9 dinozor hareketi bizde; ateş, duman, ışık ve sahne akışı Dinozor oyununda (ayrı sohbet, o depoya dokunma).
- Araçlar `kaynak/tools/cag/yokolus/` (sunucuda /root/tri/yo): `cek.py` çekirdek (SDF, xatlas, pişirme, GLB), `k1` asteroit ve parçalar, `k2` krater, boncuk, kızgın taş, `k3` dalga ve moloz perdesi, `k4` dünya küreleri (PaleoDEM, Scotese ve Wright 2018, CC BY 4.0), `k5` volkan ve bazalt, `k6` orman ve iskelet, `k7` Jura. `kuyruk.sh "k5.py y"` tek tek çalıştırır (8 GB bellek), `goster.sh` önizler. Çıktı `cik/*.glb`.
- Sırada: k7 (göl, kıyı, kuruyan orman) → 9 hareket (`eylem.js`) bütün türlerde → salonda "Yok oluş" sekmesi → eleştirmen → yalnız teste yükleme.

## Çağ Paketi 2: JURA (Toprak, 2 Ocak 2027 12:00) TESTTE, SIRA AZAT'IN DENEMESİ
- İstek `CAG2-JURA.md`. Dal `wip/gec-triyas`, test `test/cag/` (main). Kök yok; kök için AZAT onayı gerekir.
- 44 dinozor + ihtiyozor, plesiyozor, ammonit, 2 pterozor, timsah akrabası; 5 bölge, 5 bölüm, göç finali, su altı görünümü, 44 hareketli GLB (`dinozor-modelleri` dalı).
- Jura modelleri siteye değil `cag-jura` dalının `c2/` klasörüne gider (site 1 GB sınırına yakın). Çalışma ağacı `/root/cj`; `yukle_test.sh` üçünü de yükler, eksik model varsa durur.
- Denetim: bağımsız eleştirmen 4-5,5; Gemini 6/5/4 ve "kaldı" (`denetim` dalı JURA.md). İki listedeki haklı maddeler düzeltildi, düzeltme sonrası yeniden puan alınmadı.
- Araçlar: `davran.mjs` davranış, `toplu.mjs` hareket, `nan.mjs`, `ui.mjs` telefon akışı, `film_yaz.py` + `sesli.mjs` sesli film, `dur.sh` pişirmeyi bekletir.
- Açık: gerçek telefonda hız ve ısınma; seslerin kulakla denetimi; ölürken uyluk 3-5 cm gömülüyor; Gargoyleosaurus dinlenirken karnı zemine yakın; 23 tür yalnız salonda (bölgesi pakette yok).

## Geç Triyas çağ paketi (Toprak, 2 Ocak 2027 03:45)
- SIRA: AZAT'ın denemesi. Dal: `wip/gec-triyas` · Test: `test/cag/` (main) · Hareketli GLB: `dinozor-modelleri` dalı. Kök dokunulmadı, kök için AZAT onayı gerekir.
- Biten: 48 dinozor (aileye göre vücut, yeniden kurulan eller, zemin kuralı, su içme), salon (sesli), dört bölüm, eleştirmen turu, sesli film (`sesli.mjs`).
- Kurallar: videolar sahnenin kendi sesiyle gönderilir (AZAT, 2 Ocak). `yukle_test.sh` main başka biri tarafından değiştirildiyse durur.
- Araçlar `kaynak/tools/cag/`: `pis4.sh` pişir · `topla.sh` paketle · `toplu.mjs` her tür × her hareket · `su.mjs` su içme · `gait.mjs` ayak · `sesli.mjs` sesli film.
- Açık: gerçek telefonda hız ölçülmedi; ölürken bacak hızlı savruluyor; iri türlerin karın altı hafif tırtıklı; geniş açıda uzak zeminde köşeli lekeler; bazı türlerin kütlesi listedekinin 1,5 katı; 142 model (SAHA, Yalıkent) Hazır listesinde yok; Gemini denetimi yarıda kesildi.

## Adımlar
- [x] 1. Kaynak inceleme, tasarım (bölüm = gerçek fosil birimi: Santa Maria/Ischigualasto, Chinle, Trossingen, Newark-Hartford yarığı)
- [x] 2. CC0 malzemeler (kaynak/tools/varlik/triyas.py, dal veri-varlik), arazi (tools/cag/dunya.py), yaprak atlası (yaprak.py)
- [x] 3. Görüntü hattı (src/cag/hatt.js), arazi, su, hava, bitki
- [ ] 4. Canlı modelleri (tools/cag/cans.py, cand.py, candi.py; HIZLI=1 önizleme) ve hareket (src/cag/canli.js)
- [ ] 5. Oyun, yapay zekâ, ses, arayüz (src/cag/oyun.js, ses.js, ana.js)
- [ ] 6. İnceleme turları, eleştirmen alt ajan, ikinci tur
- [ ] 7. Uygulamaya bağlama, test/ klasörüne yükleme (kök için onay şart)
Çalışma klasörü sunucuda /root/tri (yayin/ = yerel sayfa). Başka makinede: araçları tools/cag'den kopyala, varlıkları veri-varlik dalından al.

# DEVİR NOTU 2 (26.12.2026): Duet'in açık bıraktığı üç sorun
- Tanıma: arka planlı özgün fotoğraf da hesaba katılır, çizim/gravür kalıpları ve 'futbolcu', 'arazi aracı' etiketleri (`tools/tani/yerel_guncelle.py` tani.json'u torch olmadan üretir).
- Kırpma: kopuk parçalar atılır, nesneye yakınlaşıp ağ ikinci kez çalışır. Bitişik ikinci araç (Land Rover yanı) hâlâ ayrılamıyor.
- Çene: fotoğraftan kurulan hayvanda göz ve burun noktalarından çene kemiği; yana/geriye dönük başta baş ve boyun dönüşleri başın yönünde.
- Sınanmadı: yeni kırpımla 3B motorun şekli (yerelde motor yok), telefonda deneme.

# DEVİR NOTU (26.12.2026, Claude Duet): görselden model kalitesi, iskelet, animasyon
Bu bölüm yeni sohbetin kaldığı yerden sürmesi içindir. Çalışma dalı `wip/foto-kalite` main'e alındı; testte bu sürüm var.

## Ne değişti (kaynak/src)
- `olcu.js` (yeni) + `app.js olcuUygula`: fotoğraftan gelen model tanınan ada göre gerçek boya getirilir (171 tür; araba 4,5 m, insan 1,75 m…). Kullanıcı ölçü girerse o geçerli.
- `cam.js` (yeni) + `yerel3b.js uret_`: arabada camın ardındaki arka plan (ağaç/çimen) koyu cama çevrilir. Özgün fotoğraf `st.asT` → `fotodan3b({ham})`.
- `rig.js dikis()`: döngülü harekette son kare ilk kareye eşitlenir (Depar 17°, Zafer 22°, Yürüme 7° sıçrama vardı); Dönme tek sefer; tek karelik sıçrama süzgeci.
- `rig.js makeClip`: insanda kalça yüksekliği bacak boyundan (kök kemik yatık, yukarı ekseni üst zincirden bulunur). Çömelik fotoğrafta ayak zemine %51 giriyordu → ~%3.
- `rig.js yanAyir()`: bir köşe hem sol hem sağ kola/bacağa bağlıysa ağır basan yana verilir (iki elle tutulan silah bölünmesin, diz arası perde).
- `app.js otoKur`: insanda kalça/bacak oranı <0,68 → `userData.cokuk`; yalnız Bekleme, Çömelerek yürüme, Konuşma, Saldırı, Blok; Çömelerek yürüme dışında bacak izleri silinir.
- `canli.js`, `app.js`, `dogrult.js`: dört ayaklıda iki parçalı boyun (`boyun_2`), dönüş ikiye bölünür; sablon üst kemik için 'a|b' seçeneği. Bekleme 24-30 kare/sn (hızlı kuyruk kesik görünüyordu).
- `app.js olcekle`: ölçek değişince "fotoğraf gibi görünüm" parçacıkları da ölçeklenir (Yüksek motorda teker parçacıkları savruluyordu).
- devir-yarim dalından alınanlar (sınandı): yarım boy insan (`poz.js`, `rig.js temelKlip`), yalnız başı görünen kuş, Yüksek motorda kopuk küme silme, taşıt gölge levhası silme, taşıtın açık ucunu kapatma (`esle.js`, `nokta.js`, `motor.js`), arama sıralaması (`ara.js`, `yerel3b.js`, `sozluk.js`). Yüksek motor golfA/minibüs çıktısında görünmeyen yan ve arka belirgin iyileşti. Yarım boy insan için uygun fotoğraf bulunamadı, gerçek denemesi yapılmadı.

## Sınama
- Veriler: `veri-lab6` (15 foto), `veri-lab7` (15 foto, `_ham.jpg` özgün), `veri-splat` (APK Yüksek çıktıları `_m4`).
- Araçlar: `kaynak/tools/kare.mjs` (model + 8 yön + hareket kareleri + ölçüm: kayma, titreme, zemin; SPLAT=_m4 ile Yüksek), `kaynak/tools/bak.mjs` (sayfada betik). Yerelde tarayıcı: `npm i @sparticuz/chromium` + `/usr/bin/google-chrome` sarmalayıcı `--single-process --no-zygote`. Huggingface ve Commons yerelden kapalı: motor `Lab` iş akışıyla (lab.yml, is=kalite/kalite2) GitHub'da çalışır.
- Not: splat.yml çıktısı (4096-1024-10-3-pbq) uygulamada bozuk görünüyor (biçim APK'nınkiyle aynı değil); Yüksek sınaması için `_m4` dosyalarını kullan.

## Gemini
- Yazışma `denetim` dalında `KONUSMA_FOTO.md` (AZAT sıfırdan başlatılmasını istedi). Soru göndermek: `soru` dalına SORU.md + jpg + `DOSYA` (KONUSMA_FOTO.md) + `GOREV.md`, sonra `soru.yml` (ref=main) çalıştır.
- 1. yanıt (gemini-3.7-flash, güçlü modellerin kotası doluydu): çömelik askere el sallatma saçma dedi → çömelerek yürüme verildi. Köpekte 120° baş dönüşü ve atta topallama dedi; karelerde doğrulanmadı (baş ~60°).

## Açık kalanlar
- Tanıma: dalan futbolcu "kask", papağan çizimi "balık", gravür "gramofon"; Land Rover tanınmadı (eşya).
- Çömelik figürde silah tek kola bağlı, kol kalkınca geriliyor; bacak arası perde azaldı ama sürüyor.
- Arka plan ayıklamada nesneye yapışık başka araba/tabela kalabiliyor (Land Rover).
- Dört ayaklıda çene kemiği yok (havlama/kükremede ağız açılmıyor); ayak tarağı, daha çok kuyruk parçası Gemini'nin önerisi.
- Kök web ve kök APK: AZAT onayı bekliyor.

# Görev: Model Üretme, ücretsiz 3B model atölyesi (web + APK)
Repo: model-uretme  Dal: main  Başlangıç: 2026-12-22
## Adımlar
- [x] 1. Cihaz içi insan üretici, düzenleme, 24 animasyon
- [x] 2. Hazır hayvan ve eşyalar, otomatik iskelet
- [x] 3. Dış servisler (Hugging Face, çeviri) tamamen kaldırıldı
- [x] 4. Dışa aktarma (Blender 5.3.1 ile doğrulandı)
- [x] 5. APK projesi
- [x] 6a. Test sürümü depoya yüklendi
- [x] 6b. Pages ve Uygulama Merkezi (AZAT)
- [x] 6c. APK test derlemesi başarılı, şifreli imza anahtarı oluştu
- [x] 7. Serbest tasarım: Claude nesneyi JSON tarif olarak tasarlar, `recete.js` modele çevirir
- [x] 7b. Claude içindeki sayfa (artifact, yalnızca AZAT görür) oluşturuldu; adres `kaynak/claude-url.txt`
- [ ] 7c. AZAT Claude sayfasında gerçek tasarımı denesin (şimdiye dek yalnızca taklit Claude ile sınandı)
- [x] 7d. Araştır (web araması) → tasarla → dört yönden incele → yama akışı; motorun boşluk/gömülme denetimi
- [x] 7e. Nesneye özel eklem ve hareketler; canlılar için modelin eklemlerinden hesaplanan yürüyüşler (`canli.js`); insan kliplerinde eğim ve el düzeltmesi (`hareket.js`)
- [x] 7f. Dörtgen FBX/OBJ, LOD 0-3, Godot 4.8 projesi (Blender ve Godot 4.8 ile açılıp doğrulandı)
- [x] 10a. Hesapsız, sınırsız üretim: fotoğraftan 3B motoru (TripoSR int8, MIT) tarayıcıda çalışır; `motor.js`, `yerel3b.js`. Sahte motorla sınandı (`tools/mot.mjs`)
- [x] 10b. İlk telefon denemesi (23.12 02:28): motor indi ve yüklendi, işlemciyle hesapta Chrome sekmesi bellekten kapandı
- [x] 10b2. `onnxbol.js`: dikkat hesabı 8 parçaya bölünüyor (sentetik ölçümde ek bellek 850 -> 184 MB, sonuç aynı); ekran kartı bilgisi ve kapanma izi eklendi
- [x] 10b3. TELEFONDA ÇALIŞTI (23.12 02:51, ayakkabı): 202 sn, tek çekirdek, 44 adım bölündü; ekran kartını tarayıcı vermiyor
- [x] 10b4. Arka plan silme (U²-Net p, 4,5 MB), çok çekirdek (`yalitim.js`), fotoğraf ayrıntısının modele aktarımı, doku dikişleri giderildi
- [x] 10c. Yazıdan her nesne: Vikipedi/Vikiveri/Commons'tan özgür lisanslı fotoğraf bul -> seç -> 3B (`ara.js`). 2,3 GB'lık resim motoruna gerek kalmadı
- [x] 10d. Telefonda denendi (23.12): ayakkabı 98 sn, yazıdan gramofon 100 sn, 4 çekirdek. Bağcık bölgesinde baklava biçimli beyaz benek kaldı
- [x] 10e. `benek.js`: bozuk ızgara hücrelerinin benekleri siliniyor; renk her üçgende 15 noktada soruluyor (doku adımı kısalsın diye)
- [x] 10f. Ayakkabı telefonda yeniden denendi: beyaz benekler gitti. Kayıtlı model açılınca süre satırı ve fotoğraf kaynağı artık korunuyor
- [x] 10g. Gemini 2. ve 3. dosya (15 bulgu) `tools/gem2.mjs` ile canlandırıldı. Gerçek ve düzeltildi: OBJ normalsiz dış GLB, LOD/sadeleştirme 2 üçgenli ağ, 4096x1 doku; önlem: duzelt kemik listesi, buildSkeleton, makeClip, godot klip listesi; kullanılmayan `project` silindi. Geçersiz: autoSkin sınırı, aoMap, FBX klip, repair indeks, mpu, malzemesiz ağ
- [x] 10h. Claude'a bağlı hiçbir şey kalmadı (23.12, AZAT istedi): `tasarim.js` (yazıdan oynar parçalı ~40 nesne ailesi), `cizim3b.js` (çizimden 3B: şişir/levha/döndür/fotoğraf motoru), `parcala.js` (her modelde bölge seçip kapı, kapak, çekmece, tekerlek, sallanan parça), yazıyla değiştirme (`degisYerel`). Testler: tools/tas.mjs, tools/ciz.mjs
- [x] 10j. `tuval.js`: tam ekran çizim düzenleyicisi (kalem, fırça, keçeli, şekiller, boya, delik, silgi, çizgi sil, seç/taşı/büyüt/döndür, geri/ileri, yakınlaştırma, ayna, damlalık, altlık fotoğraf). Test: tools/tuv.mjs. Yeni inceleme paketleri sohbette verildi (3 txt)
- [x] 10k. Gemini yeni paketler (17 bulgu) `tools/gem3.mjs` ile doğrulandı. Düzeltildi: büyük çizim reddi/bellek (hücre tavanı 5M), yalnız delik kalan çizim, yarım çizim döndürme ekseni, yüzeysiz GLB, "1.85 kilo", kesik motor dosyası kendini onarır, yazıdaki ölçü her ailede tutar, görüntü önbelleği 7->4
- [ ] 10i. AZAT telefonda denesin: çizim, oynar parça, yazıyla değiştirme
- [x] 11a. KÖK (web) güncellendi (23.12 05:10, AZAT onayladı): test 053682a ile aynı kod. Eski kök dosyaları: commit 053682a
- [x] 11b. APK yerel motoru: `Motor.java` (onnxruntime-android 1.28.0, hızlı çekirdekler), sayfa bağlantısı yerel3b.js `YM()`. Emülatörde gerçek motorla sınandı (`APK dene` iş akışı, kaynak/tools/sina): hesap 23-29 sn (x86, 4 çekirdek), bellek 1,2 GB
- [x] 11c. KÖK web + KÖK APK (23.12 06:15, AZAT test APK'sını indiremeyince 'doğrudan köke al' dedi). Önceki kök web: commit 25858bf
- [ ] 11d. Telefonda kök APK denemesi: süre, açılıştaki insan yeşil mi (emülatörde yeşildi)
- [ ] 9. Onaydan sonra kök ve APK güncellensin (köktekinde eski bulut bölümü duruyor)
- [x] 8. Onayla kök sürüm ve APK (2026-12-22)
- [x] 12. AZAT'ın 6 görevi (23.12 14:38): hareket kütüphanesi, yüz/kafa, yeni arayüz, hız ayarları, ek ayarlar, 584 hazır model; hepsi testte
- [x] 12b. Türe özel yürüyüş, duruş, oyun düğmeleri (`turler.js`, `canli.js`); tankta tek namlu, ikinci yüz, sandık menteşesi, süslü geniş çekmece, DAE/GLTF hareket yükleme
- [ ] 12c. Gemini denetimi: 24.12 05:52'de günlük kota doldu (429). Kota yenilenince `denetim.yml` ve `canli.yml` yeniden çalıştırılacak, bulgular görüntüden doğrulanacak
- [x] 12c2. 24.12 07:26 tam rapor (bdb188e): 6 geçti, 3 kaldı, 3 bakılamadı. Düzeltildi: kamyonda ters yazı, yalnız başı görünen hayvan (portre), ördeğin öbür yanı, mikrodalga arkası, bildirim yeri, ekskavatör hızı; denetime yürüyüş levhaları eklendi
- [x] 12c3. 24.12 11:20 rapor (5373a37, hafif model gemini-3.8-flash): 8 geçti, 0 kaldı; ama aslandaki ağız lekesini kaçırdı, güçlü modelle yinelenecek. Aslan gerilemesi ve ördeğin öbür yanı düzeltildi
- [x] 12c4. 24.12 12:12 rapor (b90d420, gemini-4-hydrogen): 7 geçti, 1 kaldı (foto üretimi), 1 bakılamadı; canlı: 8 düzelmiş, 6 açık. Düzeltildi: aslan ağzı (denetim girdisiyle doğrulandı), paletli araçların sürerken dönmesi (Vitrin dönüşü klibi), deve dörtnala, Viking zırhı kolu, araba sanılan kulübe. NOT: foto denemelerinde /tmp/lab/z_* (veri-lab5, denetimin girdisi) kullan
- [ ] 12d. Kalan foto kusurları: tabaklı fincan yamuk, köşeli fener yuvarlak, kesik teker/ayak eksik, çanta sapı, telefon ahizesi
- [ ] 12e. AZAT onaylarsa kök web + kök APK
## Notlar / kararlar
- Hazır hayvan ve eşya modelleri kaldırıldı (AZAT istedi); canlıları Claude tasarlar.
- AZAT'a tek başına HTML gönderme: Claude'a bağlanamıyor, yanlış sürümü denemesine yol açtı.
- 23.12: AZAT isteği netleşti: üretim, açık kaynak motorların uygulamanın içinde çalışan kopyasıyla, hesapsız ve sınırsız olmalı. Dış SERVİS yok; model dosyası bir kez iner, hesap telefonda yapılır. Claude sayfası ek seçenek olarak durur.
- Önceki karar: üretim Claude + kendi motorumuz. Sabit listeyle sınırlı olmayacak; her nesne, her ölçü.
- Claude çağrısı yalnızca claude.ai içindeki sayfada çalışır; Pages/APK sürümü hazır üreticileri kullanır ve o sayfaya bağlantı verir.
- Claude sayfası `dist/claude/index.html`; deneme `node tools/cl.mjs`.
- Tamamen ücretsiz; yalnızca AZAT kullanacak.
- BLEND tarayıcıda üretilemez; GLB/FBX yeterli.
- Mağaza kimliği: model-uretme. Test ve kök ayrı yerel depo kullanır (model-uretme-test / model-uretme).
- Eski adı Yontu idi.
- [ ] 12. TEST (23.12 07:00): Qwen bulguları (tools/qw.mjs) + her fotoğraf türü (src/foto.js, fotocoz.js, magick.wasm; tools/foto.mjs) + APK galeri seçimi (ClipData). Köke ALINMADI, onay bekliyor. Kökte foto.js ve magick.wasm da kopyalanmalı.
- [ ] 13. TEST (23.12): çok açılı üretim (src/birlestir.js: simetri düzlemi, ek fotoğraf hizalama; "Diğer açılar" + İnternetten bul). Köke ALINMADI. Bilinen kusur: orta eksendeki logo/plaka bazen iki kez çıkıyor. Lab verisi: tools/lab + /tmp/lab.
- [ ] 14. (23.12) tanıma, iskelet.js, tur.js, otomatik iskelet+hareket, araç tekerleği, Godot 4.8 Oyna (godot/, test/oyna, Oyna.java, OynaSahne.java) TESTTE. Sürüyor: APK Godot emülatör denemesi, ince ayar. Kökte onay yok.

## 23.12.2026 sabah: tanıma + Godot (TESTTE, kök için onay bekliyor)
- [x] Nesne tanıma (TinyCLIP, cihaz içi, 45 MB) → tür, ad, baş yönü; yanlışsa Hareket > "Bu ne?" ya da "çevir"
- [x] Türe göre iskelet (`iskelet.js`), araç tekerlekleri daire yayıyla (`tur.js yaylar`), traktör yönü, TIR
- [x] Helikopter pervanesi ayrılır (`pervane`, `pala`), uçak ekseni gövde kalınlığından ve ufka paralel (`govdeEgim`)
- [x] Gizli yüz: canlıda iskelete göre ayna, araçta desene göre kaydırılan ayna (`desen`), kalan yer renk yayılımı
- [x] "Oyna" bölümü: Godot 4.8 (web iframe, APK'da ayrı süreç)
- Bilinen sınır: tek fotoğrafta hiç görünmeyen yüz tahmindir; yazılar aynada ters çıkar; önden amblem bazen çift
- Sınama: `tools/akis.mjs`, `akis2.mjs`, `tur.mjs`, `oyn.mjs`, `lab.mjs`; APK: `apk-sina.yml`
- Köke alma: `node build.mjs kok` → kök dosyalar + `apk.yml kanal=kok` (yalnız AZAT onayıyla)

## 24.12.2026 öğleden sonra
- [x] Canlı denetimden doğrulanan 8 kusur: buzdolabı yönü, çamaşır makinesi yuvarlak kapak (kes'in 11. alanı `yuv`), gardırop aynası, kasa kolu, direksiyon 15°, otobüs, kartal bekleme, Viking zırhı
- [x] Fotoğrafta iki ayrı nesne varsa uyarı (`fotoUyari`)
- [ ] Sonraki tam ve canlı Gemini raporu, APK sınaması; kök AZAT onayı bekliyor

- [x] 13. YENİ MOTOR (24.12): TripoSplat 4 bit, 4096 parça, 10 adım (helikopter/uçak/motosiklet 16). Ağ dosyaları: sürüm `motor-2` (`motor2-yayin.yml`). Android: `Motor2.java`; sayfa: `yerel3b.js` (kal 'yuksek'), `nokta.js` (nokta bulutu → hacim, kamera uzaklığı ve bakışım eşleme). Emülatörde uçtan uca geçti (1455 sn, 2,5 GB). Dolap/fırın/otobüs/kamyon/tren → Hızlı motor.
- [ ] 13b. Gerçek telefonda süre ve bellek ölçümü (AZAT). 8192 parçalı başvuru: Splat çalıştırması 51615737164 → `veri-splat`
- [x] 14. 8192 parçalı ağır kurulum (otobüs, kamyon, tren): `adim_4_b/agac_8_b/nokta_8_b` motor-2 sürümünde, ağırlıklar ortak (ek indirme 35 MB). ARM 4 çekirdek ~27 dk, 2,7 GB.

## Tur 3 (26.12.2026)
Test sürümünde: yalnız ana özne kırpılır; dik oturan hayvan yürütülmez; eklemleri seçilemeyen insanda sade hareket; karşıdan çekilen arabada oran; taşıt yükseklik sınırı; deniz aslanı ve leylek etiketi. Fotoğraflar: veri-lab8 dalı (kaynak/tools/lab/kalite3.json).
Açık: koluna değen ikinci kişi ve üst üste hayvanlar ayrılmıyor (Gemini önerisi: küçük derinlik ağı ile ön plan kesimi); araç yan/arka yüzleri bulanık; "oyuncak bebek" yanlış etiketi; tavşan/deniz aslanı için türe özel hareket (yerinde zıplama) yok. Kök onayı yok.

## 26.12.2026 — hazır hayvanlara çene
- 31 hazır hayvanda çene kemiği + ağız içi (src/agiz.js, agiz-tablo.js). Çenesiz canlıda ağız isteyen hareket gizli.
- Açık: Shiba ve deve başı (burun kemiği yanlış yerde), otlamada baş yere yetişmiyor, kaplan göğüs kıvrımı, türe özel hareketler.

- Otlamada baş alçalıyor (yere tam yetişmiyor). Kurbağa/tavşan sıçrıyor (arka bacak uzaması zayıf). Kaplumbağa koşmuyor, zürafada tırıs yok.

## 26.12 sabah
- AZAT: her Claude-Gemini turu ana sohbette gösterilecek; adı geçen her görsel, adının yazdığı yerde, dokununca büyüyen resim olarak (mesaj, dosya, mesaj sırasıyla). Tur betiği: kaynak/tools/denetim/gemini_tur.sh
- Yere gömülme düzeltildi (src/otur.js). Shiba/deve kemikleri elle (src/eklem-tablo.js). Açık: deve yular ipi sert, Viking zırh buruşması, şövalye kılıcı zemine giriyor, kaplan.
- AZAT 26.12: Gemini'nin sözü kendi sözü sayılır; 'kaldı' dediği düzeltilmeden geçilmez (kök onayı yalnız AZAT'ta).

- 26.12: hazır modellerdeki delik/gri yamaların kök nedeni alphaMode BLEND; hazir.js opakYap (istisna: cam, su, kahve makinesi ekranı, şişedeki mektup). 115 model önce/sonra karşılaştırıldı, Gemini geçti.
- Sıradaki: şehir/şelale/deniz/okyanus/ırmak oyunda kullanılabilir sahne.

## 26.12 Manzara sahneleri (test)
Şehir, şelale, deniz, okyanus, ırmak: src/g_sahne.js. Metinle ve fotoğrafla (yalnız tür + renk). Gemini: beşi de geçti. Kök için AZAT onayı yok.

## Gerçekçi sahneler (dal: wip/gercek-sahneler, 26.12)
- [x] Altı sahne, fotoğraftan sahne, kayıt/açma, gece, dışa aktarma, bellek temizliği
- [ ] Gemini 5. tur (18:40) test sürümü için RET: şehir cepheleri, şelale hacmi, kasaba sokakları, kurak vadi yamaçları
- [x] 26.12 22:00 AZAT'ın isteğiyle test sürümüne yüklendi (kendisi bakacak); sahne dosyaları test/sahne'de. Kök'e geçerken kök sahne/ klasörü de gerekir

## Dinozor serisi: kalan kusurlar turu (Toprak, 2 Ocak 2027 05:15)
- Biten: devrilme yeniden yazıldı (sendeleme, çözülen dizler, son nefes; yamacın eğimine oturur), karın altı yumuşatma, kütle düzeltmesi, renkli katmanlı kayalıklar, sudaki halkalar, mat ıslak çamur, hayvanlar iç içe geçmez, ses tavanı.
- Ölçüm araçları `kaynak/tools/cag`: `toplu.mjs` (48 tür, 13 hareket), `gait.mjs`, `yamac.mjs`, `carpis.mjs`, `sesli.mjs` (sesli film).
- Kalan: 12 türde su içerken ya da devrilirken ayak kısa süre birkaç cm zemine girer; bazı türler hâlâ listeden ağır (en çok yaklaşık 1,4 kat); aynı aileden türler birbirine benzer; gerçek telefonda denenmedi.
- Gemini dinozor denetimi: `soru` dalına görüntü ve SORU.md konur, `soru.yml` çalıştırılır, cevap `denetim` dalında `DINOZOR.md`.
- Dinozor dışı işler: `YAPILACAKLAR.md`.
