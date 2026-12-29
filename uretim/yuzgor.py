# yüzleri hızlı karşılaştır: yalnız baş
import sys,re,ast;sys.path[:0]=['/root/fab','/root/fab/m']
from kisi import *
ads=sys.argv[1:];D=[]
import subprocess
for ad in ads:
    src=open(f'/root/fab/m/{ad}.py').read()
    if ad=='is_adami': kw=dict(yas=40,kas=.55,kilo=.48,boy=.6);cins='male';ten='skin_middleage_caucasian_male.jpg';u=1.82;b=''
    else:
        K=ad=='polis_kadin';a=re.search(r"^s=Kisi\((.*?)\);?",[l for l in src.split('\n') if l.startswith('s=Kisi(')][0]+';').group(0)
        i=src.index('s=Kisi(');q=src[i+7:];dp=1;j=0
        while dp: dp+={'(':1,')':-1}.get(q[j],0);j+=1
        A_,kw=eval('(lambda *a,**k:(a,k))('+q[:j-1]+')',dict(K=K));cins=A_[2];u=A_[1]
        t=re.findall(r"bitir_kisi\('([^']+)'",src);ten=t[0] if K or len(t)==1 else t[1]
        b=src
    g=lambda k,d,z: (eval(m.group(1)) if (m:=re.search(k+r"=("+z+")",b)) else d)
    s=Kisi(ad,u,cins,**kw);sk=re.search(r"sakal=(sakalci\(s,[^)]*\)[^)]*\))",b);skl=eval(sk.group(1)) if sk and cins=='male' else None
    YZ=yuz_atlas(s,None,kas='eyebrow010' if cins=='male' else 'eyebrow001',goz=g('goz','brown',"'[^']+'"),kir='eyelashes01' if cins=='male' else 'eyelashes02')
    te=s.ten(ek=lambda V:V[:,1]>s.boyun[1]-.02);te.data.materials[0]=tenmat(s,ten,g('tenrenk',None,r'\([^)]*\)'),skl)
    bpy.data.objects.remove(s.carp);dunya(1.);studyo();hd=s.E['Head'];R=[]
    for gg in((0,0),(38,0),(90,0)): kamera(gg,30,[te],hedef=(0,-.03,hd[1]+.045),boy=.155);f='/root/fab/tmp/y.jpg';ciz(f,300,300,10);R.append(cv2.imread(f))
    R=np.hstack(R);cv2.putText(R,ad,(6,20),0,.6,(0,0,0),1);D.append(R)
while len(D)%2: D.append(D[-1]*0)
cv2.imwrite('/root/fab/tmp/yuzler.jpg',np.vstack([np.hstack(D[i:i+2]) for i in range(0,len(D),2)]))
