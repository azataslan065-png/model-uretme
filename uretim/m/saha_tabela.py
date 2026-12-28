import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
M('kasa','plastik',onalti('16181a'),pur=.5,esk=.35);M('tutma','kaucuk',(.022,.022,.024),pur=.75);M('metal','metal',(.5,.5,.52),pur=.35);M('ekran','ekran',(.003,.003,.004),pur=.14);M('dugme','plastik',(.45,.05,.04),pur=.4)
w,h=.60,.45;zc=h/2+0;bw=.44;I=[]
dis=[(-.225,-.200),(-.205,-.219),(.205,-.219),(.225,-.200),(.225,.190),(.205,.210),(-.205,.210),(-.225,.190)]
I.append(cek(dis,.038,'kasa',(0,0,.219),(90,0,0),pah=.005,seg=2))
I.append(cek([(x*.90,z*.88) for x,z in dis],.012,'kasa',(0,.0235,.219),(90,0,0),pah=.003))
for i in range(4): I.append(kut((.18,.003,.006),(0,.0305,.27+i*.013),'tutma',0))
ek=cek([(x*.915,z*.905) for x,z in dis],.004,'ekran',(0,-.0195,.219),(90,0,0),ad='ekran')
for s in(-1,1):
    P=egri([(s*.215,0,.100),(s*.262,0,.104),(s*.288,0,.135),(s*.2885,0,.215),(s*.288,0,.300),(s*.262,0,.331),(s*.215,0,.335)],2);I.append(boru(P,.0098,'metal',8))
    I.append(boru([(s*.2885,0,z) for z in(.145,.152,.215,.283,.290)],[.0112,.0148,.0156,.0148,.0112],'tutma',10))
    for z in(.10,.335): I.append(kut((.016,.036,.034),(s*.228,0,z),'kasa',.003))
for i in range(3): I.append(sil(.0085,.007,(-.03+i*.03,.031,.075),'dugme' if i==1 else 'tutma',7,'y'))
for x,z in((-.19,.04),(.19,.04),(-.19,.395),(.19,.395)): I.append(sil(.0045,.003,(x,.0305,z),'metal',6,'y'))
g=birles(I,'govde');pisir('saha_tabela','govde',[g],1024,.002);pisir('saha_tabela','ekran',[ek],256,0)
bitir('saha_tabela','saha',1500,gor=((25,10),(205,12)),yakin=[((30,10),(.24,0,.22),.13)])
