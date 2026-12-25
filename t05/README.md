# 5. tur

| Nesne | Arama | Kırpma | Keskinlik | Şekil | Renk | Kemik | Hareket |
|---|---|---|---|---|---|---|---|
| topa vuran futbolcu | 3 | 3 | 4 | 3 | 6 | 3 | 3 |
| basketbol oyuncusu | 6 | 6 | 3 | 3 | 3 | 4 | 3 |
| dans eden kadın | 6 | 7 | 4 | 4 | 6 | 6 | 4 |
| beyaz minibüs | - | - | - | - | - | - | - |
| kartal | 6 | 4 | 6 | 4 | 6 | 3 | 3 |
| elektro gitar | - | - | - | - | - | - | - |

## topa vuran futbolcu
Arama ilgisiz stadyum seçmiş, kırpma sadece sahayı bırakmış. Model yanlışlıkla şemsiye sayılıp düz plaka olmuş; istenen canlı karakter, kemik ve hareket yok.
- **yuksek** arama 1: Futbolcu yerine uzak stadyum fotoğrafı gelmiş.
- **yuksek** kırpma: Tribünler ve çatı atılmış, sadece çim saha kalmış.
- **yuksek** model geneli: Canlı yerine düz saha kesiti üretilmiş, altı pürüzlü.
- **yuksek** kemik ve hareket: Şemsiye sanılmış, tek kemik ve yalnızca vitrin dönüşü var.
- **orta** 0° ve 180° yakın: Çizgiler ve uzaktaki oyuncular bulanık.

![](futbolcu2_yon.jpg)

## basketbol oyuncusu
Arama ve kırpma kabul edilebilir düzeyde fakat 3B model ve animasyon çıktıları tamamen siyah ekran olarak üretilmiş.
- **yuksek** Model ve Yakın Görünümler: 3B model renderları tamamen siyah ve görüntülenemiyor
- **yuksek** Alt Gövde: Görselde bacaklar kesik olduğundan modelleme eksik
- **yuksek** Hareket Önizleme: Animasyon karelerinde karakter görünmüyor

![](basketci2_yon.jpg)

## dans eden kadın
Arama ve kırpma başarılı fakat model bulanık; yüz detaysız, el ve etek uçları eriyor, hareketlerde etek yırtılıyor.
- **yuksek** 0°-180° sağ el ve etek ucu: El ucunda dağılma, etekte bulanıklık ve erime var.
- **orta** Tüm açılar baş bölgesi: Yüz detayı yok, kafa yapısı düzensiz görünüyor.
- **yuksek** Yürüme, Koşu, Depar kareleri: Etek bacak hareketiyle yırtılıp uzuyor, eller bozuluyor.

![](dansci2_yon.jpg)

## beyaz minibüs
GEMINI CEVAP VERMEDİ

![](minibus_yon.jpg)

## kartal
Gövdesi olmayan yakın plan fotoğraf seçildiğinden tam kuş iskeleti ve animasyonları yalnızca kafaya uygulanmış, sonuç hatalı bir büst modeline dönüşmüştür.
- **yuksek** gövde ve uzuvlar: Tüm gövde eksik, yalnızca kopuk kafa oluşturulmuş.
- **yuksek** iskelet sistemi: Kanat ve bacak kemikleri kafa içine sıkıştırılmış.
- **orta** animasyonlar: Kopuk kafa üzerinde kanat çırpma ve yürüme bozuk görünüyor.

![](kartal_yon.jpg)

## elektro gitar
GEMINI CEVAP VERMEDİ

![](gitar_yon.jpg)

## Koddan bulduğu nedenler
GEMINI CEVAP VERMEDİ


---
Bu raporu Gemini yazdı (, gemini-3.8-flash, gemini-4-hydrogen, gemini-helium).