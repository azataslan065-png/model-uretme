# Cansız nesnelerin oyundaki kendi denemelerini oynatıp levha yapar. kullanım: deneme.py çıktı_klasörü
import json,subprocess,sys,os
from PIL import Image,ImageDraw
B={1:[803,919],2:[803,855],3:[803,791]};st=lambda x,y:[236,872,236+x*150,872+y*70]
J=[('Futbol topu',[([st(0,-1)],1),([B[1]],1)]),('Altın kabzalı kılıç',[([B[1]],.45),([B[2]],.6)]),('Kupa bardak',[([[803,681]],1.5),([[840,895,840,760]],1.5)]),('Gaz lambası',[([B[1]],.6),([B[2]],.6)]),('Klasik gitar',[([[110,935]],.3),([[400,935]],.3)]),('Koltuk',[([B[1]],.6),([B[2]],1)]),('Kovboy şapkası',[([st(1,0)],1),([B[1]],1)]),('Mor spor ayakkabı',[([B[2]],2)]),('El arabası',[([st(1,-1)],1.5),([B[1]],1)]),('Dürbün',[([[803,681]],.3),([[850,895,850,800]],1)]),('Yangın söndürücü',[([B[1]],1.5)]),('Hamburger',[([B[1]],1.6),([B[1]],1.6)]),('Aloe vera',[([B[1]],2),([B[2]],1)]),('Eski ahşap ev',[([st(0,-1)],1.5)]),('Satranç takımı',[([B[1]],2)]),('Dart tahtası',[([B[1]],1)]),('Karpuz zar',[([B[1]],2.5)]),('Çalar saat',[([B[1]],.6)]),('Eski televizyon',[([B[1]],1)]),('Bovling topu',[([B[1]],1.6)])]
q=[json.dumps(dict(tip='oyun',model=a,adimlar=[dict(dokun=d,sure=s) for d,s in l],cik=f'/tmp/dn_{i}.jpg')) for i,(a,l) in enumerate(J)]
r=subprocess.run(['node','tools/denetim/oynat.mjs'],input='\n'.join(q),capture_output=True,text=True);print('\n'.join(x[:240] for x in r.stdout.split('\n') if x.startswith('#') or 'ERROR' in x))
os.makedirs(sys.argv[1]+'/levha',exist_ok=True)
for s in range(0,len(J),5):
    S=Image.new('RGB',(1300,5*370));D=ImageDraw.Draw(S)
    for k in range(s,min(s+5,len(J))):
        f=f'/tmp/dn_{k}.jpg'
        if os.path.exists(f):m=Image.open(f).crop((0,0,1300,563));m.thumbnail((1300,370));S.paste(m,(0,(k-s)*370))
    S.save(f'{sys.argv[1]}/levha/6_nesne_denemesi_{s//5}.jpg',quality=80)
