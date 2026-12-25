# Devir kuralları (26.12.2026)

İki sohbet aynı depoda çalışıyor. Karışmaması için:

1. Şu an işi yürüten: Claude Duet. Çalışma dalı `wip/foto-kalite`, planı o daldaki `DEVAM.md`.
2. Önceki sohbet, AZAT "bitti, buradan devam" diyene kadar depoya, iş akışlarına ve test sürümüne dokunmaz (bu devir dalı son gönderimidir).
3. `devir-yarim` dalı donuktur; buraya başka commit eklenmez. İçindeki kod TEST EDİLMEDİ (yalnızca derlendi).
4. Test sürümüne yalnızca işi yürüten taraf yükler.
5. Kök web ve kök APK yalnızca AZAT'ın kendi onayıyla güncellenir. Gemini'nin "geçti" demesi onay değildir.
6. AZAT'ın kendi görselleri ve ekran görüntüleri depoya, CI'ye veya Gemini'ye gönderilmez. Parola ve anahtarlar sohbete yazılmaz.
7. `main` dalında `test/**` veya `GOREV.md` değişirse süren denetim iptal olur, yenisi başlar.
8. İş bitince Duet `DEVAM.md`'ye yazar: ne yapıldı, ne sınandı, testte hangi commit var, APK özeti, açık sorunlar.

## devir-yarim içindeki kod (deneme dalının üstüne, kaynak/src)
- poz.js, rig.js, app.js: belden yukarısı görünen insan için uydurma bacak ve yalnız uygun hareketler.
- app.js: yalnız başı görünen kuş yürütülmez; parça görünümü hatası nedenini yazar.
- esle.js, motor.js: hiç görünmeyen kopuk parçalar silinir; taşıtın açık kalan arkası kapatılır.
- Bilinen kusur: yarım insanın sırtı düz pembe, yüzü zayıf.

Almak için: `git diff origin/deneme origin/devir-yarim -- kaynak/src` (dosyaları körlemesine kopyalama).
