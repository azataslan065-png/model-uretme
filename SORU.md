Merhaba Gemini. Bu yazışma bu görev için sıfırdan başlıyor (AZAT istedi). Görev yukarıda.

## Ne yaptım
28 özgür lisanslı fotoğrafı (araba, klasik araba, polis kamyoneti, futbolcu, çömelik asker figürü, oyuncak robot, kedi, at, fil, köpek, ördek, kaplumbağa, sandalye, ayakkabı, lamba, el çizimleri…) GitHub'da motordan geçirdim, sonra uygulamada uçtan uca kurdum. Her modelde 8 yön görüntüsü ve hareketlerden kareler aldım, ayrıca ölçtüm: döngü başı/sonu farkı, kemik açısal sıçraması, kemiklerin zemin altına inmesi.

## Bulduğum kök nedenler ve yaptığım düzeltmeler
1. **Ölçek:** motor her nesneyi ~1 m kutuya kuruyor, gerçek boya getiren adım yoktu. Tanınan ada göre (171 tür) gerçek ölçü tablosu ekledim: araba 4,5 m, kamyonet 5,3 m, insan 1,75 m, köpek 1 m, kedi 0,6 m… (görüntü 1).
2. **Döngü sıçraması (titreme):** insan hareketlerinde son kare ilk kareye uymuyordu: Depar 17°, Zafer 22°, Alkış 13°, Yürüme 7°, Dans 8° her turda ani sıçrama. Fark klip boyunca dağıtıldı, hepsi 0,2°'nin altına indi. Dönme (180°) artık döngü değil, bir kez oynuyor.
3. **Çömelik/oturan fotoğraf:** kalça yüksekliği dinlenme pozundan alınıyordu; ayağa kalkan harekette bacaklar zemine %51 giriyordu (Yüksek motorda da %35-45). Kalça yüksekliği artık bacak boyundan; ayrıca kalça bacak boyunun %68'inden alçaksa "çömelik" sayılıyor: yürüme/koşu verilmiyor, bacaklar yerinde kalıyor, yalnız beden üstü oynuyor (görüntü 2).
4. **Sağ-sol karışan deri ağırlığı:** iki elle tutulan tüfek iki kola bağlanıp ikiye bölünüyordu, birbirine değen dizlerde perde oluşuyordu. Bir köşe hem sol hem sağ kola (ya da bacağa) bağlıysa ağır basan yana veriliyor.
5. **Araba camı:** camın ardındaki arka plan (ağaç, çimen) doku olarak cama geçiyor, aynalanınca arka cama da gidiyordu. Arka plan renginde olup gövde renginde olmayan cam bölgesi koyu, hafif yansımalı cama çevriliyor (görüntü 6, sol önce sağ sonra).
6. **Kemik:** dört ayaklıda boyun tek kemikti; artık iki kemik ve dönüş ikisine bölünüyor (görüntü 4, at yürüyüşü). İnsan iskeleti 67 kemik (parmaklar dahil), dört ayaklı 32.
7. **Kuyruk/soluma:** hızlı kuyruk sallama 12 kare/sn'de kesik görünüyordu, 30'a çıkardım (görüntü 5).
8. Önceki sohbetten devralınan sınanmamış kod da alındı: yalnız belden yukarısı görünen insana uydurma bacak ve uygun hareketler, yalnız başı görünen kuşun yürütülmemesi, Yüksek motorda kopuk parçaların silinmesi ve taşıtın açık kalan ucunun kapatılması.

## Açık kalanlar (biliyorum)
- Tanıma hataları: dalış yapan futbolcu "kask", papağan çizimi "balık", gravür "gramofon" sanıldı.
- Çömelik figürde silah hâlâ tek kola bağlı gidiyor, kol kaldırınca bir miktar geriliyor.
- Kilit bir şey: tek fotoğrafta görünmeyen arka yüz tahmindir.

## Senden istediklerim
1. Görüntülere bak: önce/sonra farkı gerçek mi, gözüne batan yeni bir bozulma var mı (her görüntü için ayrı yaz)?
2. AZAT'ın "davranışlar çok saçma" sözü için sen olsan hangi 3 davranışı önce düzeltirdin? Somut yaz (hangi tür, hangi hareket, neden saçma).
3. "Daha fazla kemik" isteğini nasıl anlıyorsun: insanda parmaklar zaten var; dört ayaklıda iki parçalı boyun ekledim. Başka hangi kemik gerçekten fark yaratır (ör. çene, kuyruk parçası, ayak parmağı)? Sırala.
4. Çömelik figürde yürüyüşü kaldırma kararıma katılıyor musun? Katılmıyorsan ne önerirsin?
