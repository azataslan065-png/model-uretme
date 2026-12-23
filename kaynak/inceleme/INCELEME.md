# Model Üretme: inceleme dosyası

Uygulama JavaScript ve WebGL ile çalışır; sayfayı metin olarak okuyan araç yalnızca açılış yazısını görür. **Değerlendirmeyi koda göre yap.**

## Ne yapar
Telefonda çalışan Türkçe 3B model atölyesi. Web sürümü hesap ve kullanım sınırı olmadan, cihazın kendisinde çalışır:
- Yazıdan: insan, araç, mobilya, ev eşyası, yapı ve bitki kuralla kurulur; diğer nesneler için özgür lisanslı fotoğraf bulunur.
- Fotoğraftan: açık kaynak TripoSR motoru cihazda çalışır (yaklaşık 485 MB, bir kez iner).
- Çizimden: düzenleyicide çizilen şekil hacme çevrilir.
- Her modele kapı, kapak, çekmece, tekerlek gibi oynar parça eklenebilir.

`app.js` içindeki Claude yolu (`claude_`) yalnızca özel bir Claude sayfasında açılır, web sürümünde kapalıdır.

## Kod haritası (okunabilir kopya)
| Dosya | Görev |
|---|---|
| [app.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/app.js) | Arayüz ve akış |
| [tuval.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/tuval.js) | Çizim düzenleyicisi |
| [cizim3b.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/cizim3b.js) | Çizimden 3B |
| [tasarim.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/tasarim.js) | Yazıdan oynar parçalı tasarım |
| [parcala.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/parcala.js) | Modelden parça ayırıp oynatma |
| [yerel3b.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/yerel3b.js) | Fotoğraf motorunun sayfa tarafı |
| [motor.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/motor.js) | Fotoğraf motoru işçisi |
| [onnxbol.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/onnxbol.js) | Motorun belleğe sığması için ağ bölme |
| [benek.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/benek.js) | Renk beneklerini silme |
| [ara.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/ara.js) | Özgür lisanslı fotoğraf arama |
| [yalitim.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/yalitim.js) | Çok çekirdek için hizmet işçisi |
| [recete.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/recete.js) | Tarif motoru |
| [kit.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/kit.js) | Geometri araçları ve malzemeler |
| [g_arac.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/g_arac.js) | Araç üreticileri |
| [g_doga.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/g_doga.js) | Ağaç, bitki, kaya, dağ |
| [human.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/human.js) | İnsan modeli |
| [subdiv.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/subdiv.js) | Yüzey bölme |
| [bake.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/bake.js) | Kaplama (PBR) üretimi |
| [rig.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/rig.js) | İskelet ve ağırlık |
| [hareket.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/hareket.js) | İnsan ve nesne hareketleri |
| [canli.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/canli.js) | Canlı iskeletleri ve yürüyüşler |
| [mesh.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/mesh.js) | Ağ onarma, sadeleştirme |
| [export.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/export.js) | GLB, FBX, OBJ, STL, USD, LOD, Godot |
| [parse.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/parse.js) | Türkçe insan tarifi |
| [pack.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/pack.js) | Veri paketi |
| [index.html](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/index.html) | Sayfa ve stil |

## İncelenip geçersiz bulunanlar (yeniden yazma)
`autoSkin` ızgara sınırı, iskeletsiz FBX klipleri, `repair` indeksi, `aoMap` UV seti, `bake` içindeki `mpu`, malzemesiz ağ.

## İstenen
GÖREV
Sen deneyimli bir JavaScript denetçisisin. Aşağıdaki kodda GERÇEK hataları bul. Türkçe yaz. Uygulama Android Chrome'da çalışan, Türkçe bir 3B model atölyesidir (Three.js 0.188, ES modülleri, derleyici yok, tip denetimi yok). Kullanıcı dışarıdan GLB dosyası ve fotoğraf açabilir; geri kalan veriyi uygulama üretir.

Her bulgu için şunları yaz:
1. Dosya, işlev ve satır numarası (satır numaraları kodun başında yazıyor)
2. Hatalı satırın birebir alıntısı
3. Hatayı ortaya çıkaran SOMUT adım ya da girdi. Kullanıcı bunu arayüzden nasıl yapar? Yapamıyorsa "yalnız kuramsal" yaz.
4. Yanlış sonuç: ne görünür, ne çöker?
5. Önerilen düzeltme (kod)
6. Önem: yüksek, orta, düşük

KURALLAR
- Bulguyu yazmadan önce değerin nereden geldiğini izle: çağıran işlev zaten denetliyorsa bulgu değildir.
- Biçim, adlandırma, yorum eksikliği, "test yazın" gibi genel öneriler yazma.
- Emin olmadığını "olası" diye işaretle. Hata bulamadığın dosyayı da yaz.
- En çok 12 bulgu yaz, en önemliden başla.
