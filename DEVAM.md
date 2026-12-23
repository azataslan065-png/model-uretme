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
- [ ] 10f. AZAT aynı ayakkabıyla denesin; onaylarsa kök ve APK
- [ ] 9. Onaydan sonra kök ve APK güncellensin (köktekinde eski bulut bölümü duruyor)
- [x] 8. Onayla kök sürüm ve APK (2026-12-22)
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
