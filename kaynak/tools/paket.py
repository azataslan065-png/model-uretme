# Sohbette verilen inceleme paketlerinin kod bölümünü güncel kopyayla yeniler: python3 paket.py <kod klasörü> <paketler...>
import re,sys
K=sys.argv[1].rstrip('/')+'/';RED="""
DAHA ÖNCE İNCELENİP GEÇERSİZ BULUNANLAR (yeniden yazma)
- Promise kurucusu içindeki `postMessage` hatası: kurucuda fırlatılan hata Promise'i zaten reddeder.
- `motor.js` 200 yanıtında `top`: `n = 0` satırı `top` hesabından önce çalışır.
- `ayir` içinde `W[ust]`: `ust` yalnızca var olan kemiklerden gelir. `hs` sıfır olamaz (kaydırıcı en az 0,5).
- `kova` komşu sınırı: kenar hücresine gelindiği an döngü biter. Geri al sonrası `sakla()` çağrılır.
- `boyaDoku` CORS ya da 0 boyutlu görüntü: dokular dosyanın içinden gelir, 0 boyutlu görüntü açılamaz.
"""
for y in sys.argv[2:]:
    s=open(y).read();i=s.index("\n======== DOSYA");bas=s[:i].split("\nDAHA ÖNCE")[0];ad=re.findall(r"======== DOSYA: (.+?) \(\d+ satır\)",s);o=bas.rstrip()+"\n"+RED
    for a in ad:
        f=a.split(' ')[0];kod=open(K+f).read()
        if 'yalnız' in a:
            t=''
            for n in re.findall(r"(\w+) ve (\w+)",a)[0]:
                m=re.search(r"^(async )?function "+n+r"\(",kod,re.M);t+=kod[m.start():m.start()+kod[m.start():].index("\n}\n")+3]+"\n"
            kod=t
        l=kod.rstrip().split("\n");o+=f"\n\n======== DOSYA: {a} ({len(l)} satır) ========\n"+"\n".join(f"{q+1}| {x}" for q,x in enumerate(l))
    open(y,'w').write(o+"\n");print(y.split('/')[-1],len(o)//1024,'KB')
