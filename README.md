# Model Üretme

Metinden, görselden ve çizimden 3B model atölyesi. Tamamen ücretsiz kaynaklarla çalışır.

- **Test sürümü:** `test/`, Uygulama Merkezi test kapısıyla açılır.
- **Kök sürüm:** yönetici onayından sonra `node build.mjs kok` çıktısı köke alınır, APK `kanal=kok` ile derlenir.
- **Kaynak:** `kaynak/`. Derleme: `cd kaynak && npm i && node build.mjs`.
- **Veri paketi:** `kaynak/data/pack.bin.gz`, `kaynak/tools/pack.py` ile üretilir.

## Lisanslar
İnsan verisi MakeHuman (CC0). İskelet, animasyon ve hazır modeller Mesh2Motion (CC0). Three.js ve meshoptimizer (MIT).
Serbest tasarım Claude ile yapılır; üçüncü taraf üretim servisi kullanılmaz.

Telefonda çalışan fotoğraf motoru: TripoSR (MIT), DINO kodlayıcı (Apache 2.0), ONNX Runtime Web (MIT). Model dosyası `cgb/triposr-onnx-webgpu` deposundan bir kez indirilir.
"Yüksek" ayarındaki motor (yalnız APK): TripoSplat (VAST AI Research, MIT), içinde DINOv3 ViT-H (Meta, DINOv3 License) ve FLUX.2 autoencoder (Black Forest Labs, Apache 2.0). Dosyalar ve lisans metinleri bu deponun `motor-2` sürümündedir; telefona bir kez iner.
Arka plan silme: U²-Net p (Apache 2.0). Fotoğraf arama: Wikimedia Commons; seçilen fotoğrafın lisansı ve sahibi modelin kaynağında gösterilir.
