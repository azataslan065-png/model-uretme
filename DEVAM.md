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
- [ ] 9. Onaydan sonra kök ve APK güncellensin (köktekinde eski bulut bölümü duruyor)
- [x] 8. Onayla kök sürüm ve APK (2026-12-22)
## Notlar / kararlar
- Hazır hayvan ve eşya modelleri kaldırıldı (AZAT istedi); canlıları Claude tasarlar.
- AZAT'a tek başına HTML gönderme: Claude'a bağlanamıyor, yanlış sürümü denemesine yol açtı.
- Üçüncü taraf motor YOK. Üretim Claude + kendi motorumuz. Sabit listeyle sınırlı olmayacak; her nesne, her ölçü.
- Claude çağrısı yalnızca claude.ai içindeki sayfada çalışır; Pages/APK sürümü hazır üreticileri kullanır ve o sayfaya bağlantı verir.
- Claude sayfası `dist/claude/index.html`; deneme `node tools/cl.mjs`.
- Tamamen ücretsiz; yalnızca AZAT kullanacak.
- BLEND tarayıcıda üretilemez; GLB/FBX yeterli.
- Mağaza kimliği: model-uretme. Test ve kök ayrı yerel depo kullanır (model-uretme-test / model-uretme).
- Eski adı Yontu idi.
