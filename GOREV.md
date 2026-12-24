# Görev
Taban: e5c270a
Tarih: 23.12.2026 14:38 – 24.12.2026 00:30 (gerekirse uzar)

## AZAT'ın sözleri (değiştirilmedi)
> 1. Görev: Hareketlerin çoğu eksik, Mixamo'daki bütün hareketleri ve uygun diğer ayarları ilgili nesne için uygulamaya yükle.
> 2. Görev: Mevcut düzende ciddi gelişmeler var fakat bir o kadar da eksikler mevcut, görsel yüklenince varsa nesne kafası, yüz vb. çiziliyor.
> 3. Görev: Arayüzü yeniden tasarla; bazı seçenekler çok butonlu olduğu için ekranda tutarsızlık oluşuyor, göze batmayacak açılır kapanır bir menü olabilir ve bazı kişiselleştirme ayarları yapılırken sağa sola yönlendirilen çubuklar yüzünden istemeden ayar bozulabiliyor.
> 4. Görev: Hareketler için hız ayarı verilebilir ve indirme seçenekleri için Mixamo hangi seçenekleri sunuyorsa onlar eklenmeli.
> 5. Görev: Şunlar da olsa, burayı böyle yapsak dediğin başka bir ayar varsa uygula.
> 6. Görev: Her nesne için daha fazla hazır ve detaylı model ekle
>
> Görev: Her aşamayı adım adım detaylı test et; bir sorun veya ekran görüntüsünde beğenmediğin bir yer olursa düzenle. (…) Yaptığın düzenlemeleri Gemini'nin kontrol etmesiyle ilerlemeni istiyorum. (…) iş bitince bütün uygulamayı baştan aşağı kontrol etsin hata vs bildirsin

> (15:03) nesne dedim, canlı ve cansız. Şu ana kadar sadece canlı üzerinden gittin, işlerin bitince cansızlara da bak; kapı, dolap, taç, araba gibi detaylı olarak incele ikisini de.
> (15:04) Gemini ile beraber hareket etmeyi unutma

Hâlâ geçerli olanlar: hesap ve sınır yok, ücretsiz, dış servis yok, önce test; köke yalnız AZAT'ın onayıyla. Sorular AZAT'a değil Gemini'ye.

Not: Mixamo'nun ham dosyaları lisansı gereği herkese açık depoya konamaz. Aynı işi serbest lisanslı hareketler ve kullanıcının kendi Mixamo dosyasını yükleyebilmesi karşılıyor.

## AZAT'ın ek sözleri (23.12, 17:33 ve 17:47)
- "Sen ve Gemini sadece kodu değil, ekran görüntülerini de kontrol ederek ilerleyin; yapmadıysanız çıkan bütün ekran fotoğraflarını derleyin, süre uzasın bir şey olmaz."
- "Aynen hata ortadan kalkana kadar devam süreyi boş ver gerekiyorsa 2 gün sürsün"

AZAT (24.12 03:08): "her canlı aynı tempoda, aynı şekilde koşmuyor veya hareket etmiyor. İlgili canlı nesnelerin hareketlerini iyice araştır ve uygula; hareket, yürüyüş, koşu hızı, yürüme davranışları, duruş, bakış ve diğerleri."
AZAT (24.12 03:31): "Yürürken arka bacaklar hareket etmiyor ve ön sağ ayağında yırtılma var; bu diğer modellerde de olabilir, hepsini kontrol et. Üstelik fil zıplayan bir canlı değil, bütün nesneleri detaylıca tekrar incele ve uygun hareketleri, davranışları, kontrol düğmelerini ona göre uyarla."

AZAT (24.12 14:46): "Tripo gibi uygulamalar bunu yapabiliyorken bizimki niye zayıf kalıyor? (…) Yüklenen fotoğrafta örneğin sola bakan bir canlı üretildiğinde hep sola bakıyor, hareket ve davranışları da ona göre çiziliyor; denetim ve siz bunu normal veya doğru görüyorsunuz. Örnek fotoğraftaki nesne tam bir kaos ama size normal geliyor. Fırlat gereksiz yere birçok modelde var, onun yerine her nesnenin test edilebileceği kontroller olmalı. Çok fazla böyle açık var, denetimi ekledik bunların hepsini görsün diye ama nafile."

## Bundan sonra "geçti" demek için hepsi sağlanmalı (kuşkuluysan "kaldı" yaz, modelin adını ver)
1. **Yön:** duruşta canlının gövdesi, boynu, başı ve kuyruğu aynı düz çizgide ve ileri bakar. Baş yana dönük, bel bükük ya da kuyruk yana savrulmuşsa KUSUR. "Poz böyle" deyip geçme. `5_durus_*.jpg` levhalarında her model önden, yandan ve üstten: üstten bakışta sağ-sol eşit mi, baş aşağıyı gösteriyor mu?
2. **Yan duran nesne:** araç, sandalye, ayakkabı, kutu eksene paralel durur, önü öne bakar, yan yatmaz.
3. **Bütünlük:** eksik, fazladan, kopuk ya da birbirine karışmış parça; aynı modelde iki ayrı nesne KUSUR.
4. **Hareket:** bacak, kuyruk, kanat gövdeye girmez; donuk duran hareket olmaz; ad ile hareket uyar.
5. **Oyun denemesi:** her nesne kendi işini yapar (`6_nesne_denemesi_*.jpg`): kılıç savrulur, bardak dolup dökülür, lamba yanar, top şutlanır. İlgisiz ya da işe yaramayan düğme KUSUR. "Fırlat" düğmesi olmamalı.
6. `5c_durus_ve_yon_olcumu.txt` içindeki her ŞÜPHELİ satırı levhada bul, tek tek doğru mu yanlış mı söyle.
7. Raporun başına en kötü 10 modeli yaz. Hiç kusur bulamadıysan hangi levhalara baktığını say.

## Fotoğraf motoru: iki ayar var
- `yeni_motor_<ad>.jpg`: telefondaki APK'nın **Yüksek** ayarı (en solda fotoğraf, sonra 8 yön). Fotoğraftan üretim için asıl bunlara puan ver; AZAT'ın "Tripo gibi olsun" isteğinin karşılığı budur.
- `<ad>.jpg`: **Hızlı** ayar (web ve eski telefonlar). Kusurlarını yaz ama iki ayarı birbirine karıştırma, ayrı ayrı değerlendir.
- Fotoğrafta zaten kesik olan parçanın (ayak, ön teker) eksikliğini "fotoğrafta yok" diye belirt.
