# Görev: SAHA ve Yalıkent varlık listelerini üret (Model Üretme oturumu)
Repo: model-uretme  Dal: wip/varlik-fabrikasi  Başlangıç: 28.12.2026
Listeler: AZAT'ın 28.12 21:51 mesajındaki iki ek (SAHA 1-65, Yalıkent 1-7). Kural: her madde ayrı dosya, listedeki adla; test dışında yere (kök) yükleme yok.
## Nasıl çalışır
- `uretim/ur.py` sert yüzey takımı + doku pişirme, `insan.py`/`kisi.py` insan ve giysi, `m/<ad>.py` her model. Çalıştır: `./cal.sh <ad>`; `TASLAK=1` hızlı önizleme. Çıktı `cikti/`.
- Gerekenler: `pip install bpy numba opencv-python scipy`, npm `ara3d-data@1.4.0` (CC0 insan verisi) → /root/ext/ara, `gok.hdr` (bak1.py yanında üretildi).
## Adımlar
- [x] 1. SAHA cansız modeller (taslak onaylandı, son pişirme bekliyor)
- [x] 2. SAHA ve Yalıkent insanları (taslak iyi)
- [ ] 3. saha_fotografci (oturan poz), saha_taraftar_seti
- [x] 4. SAHA hareketleri 9-20, 37-65 ve Yalıkent 19 hareket
- [ ] 5. (araçlar bitti; tekneler, binalar, eşya, hayvan sırada) Yalıkent kara taşıtları (10), tekneler (5), binalar (9), eşyalar (14), hayvanlar (4)
- [ ] 6. Son kalite pişirme, eleştirmen alt ajan, ikinci tur, teslim (zip + sohbete)
