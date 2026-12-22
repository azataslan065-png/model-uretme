# Model Üretme: inceleme dosyası

Bu sayfa, uygulamayı denetleyecek kişiler ve yapay zekâ araçları içindir. Uygulama JavaScript ve WebGL ile çalışır. Sayfasını yalnızca metin olarak okuyan bir araç sadece "Atölye hazırlanıyor" açılış yazısını görür. **Değerlendirmeyi aşağıdaki koda göre yap.**

## Ne yapar
Telefonda çalışan Türkçe 3B model atölyesi. Yazıdan, fotoğraftan ve çizimden gerçek ağ (köşe, kenar, yüz) üretir; düzenler, iskelet ve hareket ekler, dışa aktarır. Tek kullanıcısı vardır ve ücretsiz olması istenir. Üçüncü taraf 3B üretim servisi (Tripo, Meshy, Hunyuan3D vb.) **bilerek** kullanılmaz.

## İki çalışma biçimi
| | Claude içindeki sayfa | Web ve APK |
|---|---|---|
| Üretim | Her nesne: araştır, tasarla, incele, düzelt | İnsan, araç, ağaç, bitki, kaya, dağ |
| Fotoğraf ve çizimden üretim | Var | Yok |
| Düzenleme, hareket, dışa aktarma | Var | Var |

Claude sayfası özeldir, dışarıdan açılamaz. Test sürümü de davetle açılır.

## Tasarım akışı
1. `arastir`: isteği anlar, web'de ölçü ve parça arar, teknik not yazar.
2. `sor`: Claude, nesneyi JSON "tarif" olarak yazar (parça, malzeme, eklem, hareket).
3. `uretRecete`: tarifi ağa çevirir. Tarif çalıştırılmaz (`eval` yok), yalnızca bilinen şekiller yorumlanır.
4. `denetle` ve `oturt`: boşta duran ve gömülü parçaları bulur, küçük boşlukları kapatır.
5. Dört yönden görüntü ve motor raporu Claude'a gider; Claude yalnızca değişen parçaları yazar (`yama`).

## Kod haritası (okunabilir kopya)
| Dosya | Görev |
|---|---|
| [app.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/app.js) | Arayüz, tasarım akışı, kayıt |
| [recete.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/recete.js) | Tarif motoru, denetim, Claude yönergesi |
| [kit.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/kit.js) | Geometri araçları ve malzemeler |
| [g_arac.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/g_arac.js) | Araç üreticileri |
| [g_doga.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/g_doga.js) | Ağaç, bitki, kaya, dağ |
| [human.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/human.js) | İnsan modeli |
| [subdiv.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/subdiv.js) | Yüzey bölme |
| [bake.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/bake.js) | Kaplama (PBR) üretimi |
| [rig.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/rig.js) | İskelet ve deri ağırlığı |
| [hareket.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/hareket.js) | İnsan hareketi düzeltme, nesne hareketleri |
| [canli.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/canli.js) | Canlı iskeletleri ve yürüyüşler |
| [mesh.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/mesh.js) | Ağ onarma, sadeleştirme, STL gövdesi |
| [export.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/export.js) | GLB, FBX, OBJ, STL, USD, LOD, Godot |
| [parse.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/parse.js) | Türkçe komut anlama |
| [pack.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/pack.js) | Veri paketi okuma |
| [on.js](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/on.js) | Başlangıç ayarı |
| [index.html](https://raw.githubusercontent.com/azataslan065-png/model-uretme/main/kaynak/inceleme/kod/index.html) | Sayfa ve stil |
Bu dosyalar `kaynak/src` içindekilerin yalnızca biçimlendirilmiş kopyasıdır.

## Ekran görüntüleri
![Uygulama](ekran/uygulama.jpg)
![İnsan hareketleri](ekran/insan-hareketleri.jpg)
![Nesne ve canlı hareketleri](ekran/nesne-hareketleri.jpg)

## Denenenler (23 Aralık 2026)
- Akış, Claude'un yerine geçen bir taklitle uçtan uca çalıştırıldı: yazı, görsel, çizim, değiştirme, geri dönme, ölçü verme, hata, iptal, kayıt ve yeniden açma.
- Çıktılar Blender 5.3.1'de açıldı: üç FBX dosyasında yüzlerin %82-91'i dörtgen, 4'ten çok kenarlı yüz yok; iskelet ve animasyonlar geliyor.
- Godot 4.8 projesi içe aktarıldı ve çalıştırıldı; üç örnekte animasyonlar listelendi.
- Depar dahil insan hareketlerinde gövde eğimi ölçüldü: koşu 11-12°, depar 17-20°.

## Bilinen sınırlar
- Serbest tasarım gerçek Claude ve gerçek web aramasıyla henüz sınanmadı.
- Telefonda hız ve bellek ölçülmedi.
- Görüntülerdeki fil, yılan, buzdolabı ve ev, deneme için elle yazılmış tariflerdir.
- Modeller parçalardan kurulur; fotoğraf taraması gerçekliğinde değildir.
- GLB biçimi yalnızca üçgen saklar. Dörtgen ağ FBX ve OBJ çıktısındadır.
- Dörtgenler, üçgenlerin eşlenmesiyle oluşur; tam bir retopoloji değildir.
- STL dışındaki çıktılar birden çok parçadan oluşur, tek kapalı gövde değildir.
- Fiziksel çarpışma testi örneklemeye dayanır, her iç içe geçmeyi yakalamaz.

## İnceleyenden istenen
Genel öneri değil, **kodda gösterilebilen** bulgular. Her bulgu için:
1. Dosya ve işlev adı
2. Hatanın ne zaman ortaya çıktığı (girdi ya da adımlar)
3. Yanlış sonuç
4. Önerilen düzeltme
5. Önem: yüksek, orta, düşük

Okumadığın dosyayı belirt. Bir özelliğin olmadığını söylemeden önce kod haritasındaki ilgili dosyaya bak.
