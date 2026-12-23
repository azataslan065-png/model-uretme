# Gemini denetim raporu
23.12.2026 14:52 · sürüm `4d2aabb` · gemini-helium

**1 geçti, 3 kaldı, 4 bakılamadı**

Bu sürüm şu hâliyle teslim edilemez. Test makinesinde 3B motor indirilemediği için 13 fotoğrafın hiçbiri modele dönüşmedi, 8 yön levhalarının tamamı boş kaldı ve Godot dahil tüm testler varsayılan insan ('Örnek karakter') üzerinde çalıştı. Bundan bağımsız olarak model açma (IndexedDB DataError) ve ply/3mf/dae dışa aktarımı çöküyor, canlı nesnelerde recete/ozel durumunda kapı önerilmesine açık kod açığı duruyor, gemi ve yapıya tekerlek öneriliyor, yüz simetri düzeltmesi (YUZ_E=9) ölü kod ve Godot 4.8'in son kararlı sürüm olduğuna dair kanıt yok.

## Şartlar
### ❔ Bakılamadı: 1. Fotoğraftaki nesne doğru tanınıyor.
1_tanima_ve_hareket.txt içindeki tüm denemelerde (kamyon2, kopek3, minibus5, otobus4, rex4, taze_ayakkabi, trex35, ucak3) 'Motor indirilemedi' hatası oluştu; hiçbir fotoğrafta tanıma çıktısı alınamadı ve ekranda varsayılan 'Örnek karakter' kaldı.

**Düzeltme:** Test ortamında motor ve tanıma dosyalarının (tani.onnx, tani.json) yerel veya erişilebilir olduğundan emin olup 13 fotoğraf için tanıma sonucunu yeniden yazdır.

### ❔ Bakılamadı: 2. İskelet türüne uygun: araçta insan ya da hayvan iskeleti yok.
1_tanima_ve_hareket.txt ve 3_kaydet_ac_tur_degistir_disa_aktar.txt çıktılarında kamyon2, minibus5, otobus4, ucak3, golfA, kopek3, rex4, trex35 hep rig:'human', kemik:73 görünüyor; ancak bu sonuç motor indirilemediği için ekranda kalan varsayılan 'Örnek karakter'e ait. Gerçek üretilmiş araç veya hayvan üzerinde iskelet doğrulanamadı.

**Düzeltme:** Önce motor indirme sorununu çöz, sonra araç ve hayvan modellerinde üretilen gerçek rig ve kemik listelerini testle doğrula.

### ❔ Bakılamadı: 3. Hareketler türüne uygun ve bozulmadan oynuyor.
2_hatalar.txt dosyasında 13 modelin tamamında '8 yön görüntüsü üretilemedi' yazıyor. Tüm model levhalarında ortada yalnızca varsayılan 'Örnek karakter' (insan hareketleri), sağda ise kırmızı 'GORUNTU URETILEMEDI' görünüyor.

**Düzeltme:** Motor çalıştıktan sonra her modelin kendi hareketleriyle oynatılmış karelerini ve 8 yön levhalarını yeniden üret.

### ❌ Kaldı: 4. Canlı nesneye kapı gibi parça önerilmiyor.
kaynak/src/app.js içinde cHareket fonksiyonunda 'const ip=PARCA[u.tur]||(u.recete||u.rig==="ozel"?PARCA.esya:[])' yazılmış; canlı türler PARCA nesnesinde tanımsız (undefined) olduğundan recete veya ozel durumunda PARCA.esya içindeki 'kapi' önerilebiliyor. Ayrıca iskeletsiz durumda 'u.recete' varsa 'Oynar parça ekle' düğmesi doğrudan açılıyor ve parcaTip() tüm TIP listesine (kapı dahil) düşüyor.

**Düzeltme:** Canlı türleri PARCA içinde açıkça boş dizi olarak tanımla ve canliMi(u.tur) iken u.recete veya rig==='ozel' olsa da parça düğmesini ve kapı seçeneğini gizle.

### ❔ Bakılamadı: 5. Fotoğrafın görmediği arka ve öbür yan doğru, ayrıntılı ve inandırıcı.
2_hatalar.txt ve aslan6..ucak3 levhalarının tamamında 8 yön görüntüsü üretilemedi ('GORUNTU URETILEMEDI'). Hiçbir modelin arkası veya öbür yanı görülemedi.

**Düzeltme:** Motor çalıştırıldıktan sonra tüm modellerin (taze_ayakkabi dahil) 8 yön görüntülerini yeniden üret.

### ❌ Kaldı: 6. Godot'un son kararlı sürümü eklendi, model içinde türüne göre oynuyor.
4_godot.txt çıktısında hem golfA (araba) hem kopek3 (köpek) Godot içinde 'tur=insan' ve insan klipleriyle (Dance, Idle, Jump, Kick, Run, Walk, Wave) açıldı. z_godot_oyna_bolumu görselinde de yalnızca 'Örnek karakter' var. Ayrıca 'Godot 4.8' bilgisi yalnızca godot/project.godot, OynaSahne.java yorumu ve app.js metninde geçiyor; bunun son kararlı sürüm olduğuna dair test/derleme kanıtı yok.

**Düzeltme:** Godot'un gerçekten son kararlı sürümünü doğrulayıp derleme çıktısına yaz; motor çalıştıktan sonra araba (sürüş), köpek (koşu) ve kuş/uçak (uçuş) modellerini Godot içinde ayrı ayrı test edip görüntü al.

### ❌ Kaldı: 7. Uygulama hatasız: üretme, kaydetme, açma, dışa aktarma çalışıyor.
1) Üretme tüm testlerde 'Motor indirilemedi' hatası verdi. 2) 3_kaydet_ac_tur_degistir_disa_aktar.txt çıktısında dışa aktarma ply, 3mf ve dae biçimlerinde çöktü ('yok (intermediate value) is not iterable'). 3) Aynı testte model açma (ac) 'DataError: Failed to execute get on IDBObjectStore: No key or key range specified' hatasıyla (dist/uygulama.js:4699:5272) programı durdurdu.

**Düzeltme:** Motor yükleme hatasını, ply/3mf/dae dışa aktarıcılarındaki yineleme hatasını ve ac() içindeki anahtarsız IndexedDB get çağrısını düzelt; kaydetme, açma ve tür değiştirme akışını baştan sona geçir.

### ✅ Geçti: 8. Dış servise ya da hesaba bağımlılık eklenmedi.
5309b15..4d2aabb kod farkında (Oyna.java, OynaSahne.java, godot/ana.gd, godot/kabuk.html, kaynak/src/motor.js) yeni bir dış servis, API anahtarı veya hesap zorunluluğu eklenmedi; tanıma modeli yerel './ort/tani.onnx' ve './ort/tani.json' adresinden, Godot sahnesi yerel paketten okunuyor.

## Görüntüler
- **aslan6** (0/10): Solda aslan fotoğrafı var; ortada motor indirilemediği için varsayılan 'Örnek karakter' (insan, 73 kemik) duruyor, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **fincan** (0/10): Solda kahve fincanı var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **golfA** (0/10): Solda gümüş station araba var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **heli6** (0/10): Solda helikopter var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **insan4** (0/10): Solda gri manken var; ortada yine fotoğrafın modeli değil varsayılan 'Örnek karakter' duruyor, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **kamyon2** (0/10): Solda tır/kamyon var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **kopek3** (0/10): Solda kurt köpeği var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **minibus5** (0/10): Solda sarı minibüs var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **otobus4** (0/10): Solda şehir içi otobüs var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **rex4** (0/10): Solda T-Rex maketi var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **taze_ayakkabi** (0/10): Solda bez ayakkabı çifti var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **trex35** (0/10): Solda T-Rex görseli var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **ucak3** (0/10): Solda yolcu uçağı var; ortada varsayılan insan modeli, sağda 'GORUNTU URETILEMEDI' yazıyor.
- **z_godot_oyna_bolumu** (2/10): Godot sahnesi ve arayüz düğmeleri (Tekme, El sallama, Dans, Zıpla, Koş, Kapat) açılıyor ancak araba/köpek yerine varsayılan 'Örnek karakter' (insan) oynuyor. Altta geniş siyah boşluk var ve dört karede 1-3 ile 2-4 kareleri aynı.

## Ek bulgular
- **yuksek:** 3B motor test makinesinde indirilemediği için uygulamanın temel işi (fotoğraftan 3B model üretme, tanıma, iskeletleme, arka yüz) hiç çalıştırılamadı; bu durum AZAT'ın 'hata yapma, her değişiklik önce teste gidecek' beklentisini karşılamiyor ve dış sunucudan motor indirme bağımlılığının kırılgan olduğunu gösteriyor. (1_tanima_ve_hareket.txt, 3_kaydet_ac_tur_degistir_disa_aktar.txt ve 4_godot.txt dosyalarının tamamında 'Motor indirilemedi. Bağlantını kontrol et; kaldığı yerden sürer.')
- **yuksek:** tanit() fonksiyonu motor.js içinde './ort/tani.onnx' ve './ort/tani.json' dosyalarını istiyor; ancak bu dosyaların eklendiğine dair farkta kanıt yok. Dosyalar eksikse nesne tanıma sessizce null dönüp kapanıyor. (kaynak/src/motor.js (t==='tani' dalı) ve kaynak/src/yerel3b.js (tanit catch -> return null).)
- **orta:** PARCA listesinde gemi, yapı ve eşya için 'tekerlek' öneriliyor; ayrıca eşyaya 'kapi' ve 'tekerlek' birlikte verilmiş. Nesnenin türüne göre mantıklı parça ayrımı eksik. (kaynak/src/tur.js: gemi:['tekerlek','kapi','kapak'], yapi:['kapi','salla','tekerlek'], esya:['kapak','cekmece','kapi','tekerlek','salla'].)
- **orta:** yuzBak içindeki yüz simetri düzeltme kodu ölü kod: korelasyon değeri en fazla 1 olabileceği halde eşik YUZ_E=9 tanımlanmış, bu yüzden 'if(en>YUZ_E)' koşulu hiçbir zaman çalışmayacak. (kaynak/src/yerel3b.js (const YUZ_E=9;).)
- **orta:** iskelet.js içinde 'bocek' ve 'orumcek' için yerlestir dalı yok; 'bocek' tur.js içinde orumcek iskeletine yönlendiriliyor ancak guessJoints dışında özel yerleşim yapılmıyor. Ayrıca bacak kontrolünde '&&0' bırakılmış ölü şart var. (kaynak/src/iskelet.js (if(Math.abs(L.p[0]-R.p[0])<en*.02&&0)R=null; tur dalları: dort, dino, kus, balik, yilan).)
- **dusuk:** godot/ana.gd içinde 'havada = tur in UCAN and false' gibi yarım/ölü ifade bırakılmış; oynaBilgi içinde insan yürüme hızı '.85*2/1' olarak garip sabitlenmiş. (godot/ana.gd (havada = tur in UCAN and false) ve kaynak/src/tur.js (oynaBilgi: insan:[.85*2/1,3.6]).)
- **dusuk:** APK tarafındaki OynaSahne.java'nın 'res://oyna.pck' dosyasını paketleyip paketlemediği ve köke dokunulup dokunulmadığı bu çıktılarda kanıtlanmadı; Godot testleri yalnızca web iframe üzerinden çalıştı. (android/app/src/main/java/com/azat/modeluretme/OynaSahne.java ve 4_godot.txt.)

---
Bu raporu Gemini yazdı; Claude metnine dokunmadı. "Geçti" kök onayı değildir.