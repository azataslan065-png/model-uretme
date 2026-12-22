# Model Üretme

Metinden, görselden ve çizimden 3B model atölyesi. Tamamen ücretsiz kaynaklarla çalışır.

- **Test sürümü:** `test/`, Uygulama Merkezi test kapısıyla açılır.
- **Kök sürüm:** yönetici onayından sonra `node build.mjs kok` çıktısı köke alınır, APK `kanal=kok` ile derlenir.
- **Kaynak:** `kaynak/`. Derleme: `cd kaynak && npm i && node build.mjs`.
- **Veri paketi:** `kaynak/data/pack.bin.gz`, `kaynak/tools/pack.py` ile üretilir.

## Lisanslar
İnsan verisi MakeHuman (CC0). İskelet, animasyon ve hazır modeller Mesh2Motion (CC0). Three.js ve meshoptimizer (MIT).
Bulut: TRELLIS.2 (MIT), Hunyuan3D-2mv (Tencent topluluk lisansı; AB, Birleşik Krallık ve Güney Kore hariç), FLUX.2 klein 4B (Apache 2.0).
