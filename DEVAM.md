# Görev: Görselden model kalitesi, iskelet (kemik sayısı), animasyon kararlılığı ve davranışlar
Repo: model-uretme  Dal: wip/foto-kalite  Başlangıç: 2026-12-25 21:50 UTC
## Adımlar
- [ ] 1. 15 yeni fotoğrafla (kaynak/tools/lab/kalite.json, Lab -> veri-lab6) hattı uçtan uca çalıştır, 8 yön + hareket ekranları, sorun listesi
- [ ] 2. Kök nedenler: ölçek, arka plan/cam sızması, arka yüz, tür tanıma, kemik sayısı, ağırlık, yeniden hedefleme, iç içe geçme
- [ ] 3. Düzeltmeler (kaynak/src), aynı fotoğraflarla önce/sonra
- [ ] 4. Gemini çapraz denetim, itirazları değerlendir
- [ ] 5. Test sürümüne yükle (kök YOK), ekran görüntüleri AZAT'a
## Şu an
Adım 1: Lab çalıştırması gönderildi.
## Notlar / kararlar
- Yerel makinede huggingface/commons kapalı: motor GitHub Lab'da çalışır, çıktı veri-lab6 dalına (decoder.onnx dahil).
- Yerel tarayıcı: @sparticuz/chromium, /usr/bin/google-chrome sarmalayıcı (--single-process).
- Kök/kararlı sürüme AZAT onayı olmadan dokunulmaz.
