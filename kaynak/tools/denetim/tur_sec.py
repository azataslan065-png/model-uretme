# Tur, 0. adım: Gemini daha önce hiç denenmemiş konular seçer. tur_sec.py gecmis.json cikti.json [sayı]
import sys,json,os,re;sys.path.insert(0,os.path.dirname(__file__));from gem import *
G=json.load(open(sys.argv[1])) if os.path.exists(sys.argv[1]) else [];N=int(sys.argv[3]) if len(sys.argv)>3 else 6
P=f"""Bir telefon uygulaması, yazılan Türkçe tarife göre internette (Wikimedia Commons) fotoğraf arıyor, nesneyi kırpıyor ve tek fotoğraftan 3B model kuruyor. Bu uygulamayı zorlayacak {N} yeni konu seç. AZAT'ın kuralı: her turda farklı nesne.
Daha önce denenenler, bunları ve çok benzerlerini SEÇME: {', '.join(G) or 'yok'}
Dağılım: tam 1 sahne (şehir manzarası, liman, köy meydanı, kale ve çevresi gibi çok nesneli yer), 2 canlı (farklı iskelet türleri: dört ayaklı, kuş, böcek, balık, insan…), 1 araç, kalanı ev eşyası, alet, yiyecek, yapı, bitki gibi değişik nesneler. Gerçek hayatta kullanıcıların yazacağı gibi kısa Türkçe yaz (1-4 sözcük); en az ikisinde renk ya da özellik olsun. Telifli karakter ve gerçek kişi adı yok.
ad: yalnız a-z ve rakamdan kısa kimlik."""
S=ob(['konular'],konular=ar(ob(['ad','yazi','tur'],ad=s(),yazi=s(),tur=s('sahne','canli','arac','nesne'))));R,m=sor([{'text':P}],S,.9)
L=[];
for k in R['konular'][:N]:k['ad']=re.sub('[^a-z0-9]','',k['ad'].lower())[:18] or f'n{len(L)}';L.append(k)
json.dump(L,open(sys.argv[2],'w'),ensure_ascii=False,indent=1);print(m,L)
