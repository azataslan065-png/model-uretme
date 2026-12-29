import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
M('kasa','plastik',onalti('1f3f7a'),pur=.45,esk=.35);M('sise','plastik',(.62,.70,.76),pur=.30,esk=.05,kir=.12);M('kapak','plastik',onalti('b8180f'),pur=.4);M('uc','plastik',(.75,.75,.74),pur=.4);M('metal','metal',(.6,.6,.61),pur=.35)
def hv(P,N,q):
    y=P[:,1];k=np.exp(-((np.abs(P[:,0]-HX)-.105)/.006)**2)+np.exp(-((np.abs(P[:,0]-HX)-.088)/.003)**2);n=gur(P,700.,2,5);return dict(c=kar(q['c'],np.array([.08,.16,.42]),np.clip(k,0,1)),h=q['h']+n*.0011,r=np.full(len(P),.95))
HX=.40;M('havlu','kumas',(.72,.72,.70),fn=hv,ip=800,kir=.15)
I=[];w,d,h=.45,.30,.17
# kasa: taban, 4 köşe, üst/alt kuşak, bölmeler
I.append(kut((w,d,.012),(0,0,.006),'kasa',0))
for z,hh in((.040,.05),(.148,.044)):
    for s in(-1,1): I.append(kut((w,.010,hh),(0,s*(d/2-.005),z),'kasa',0));I.append(kut((.010,d-.02,hh),(s*(w/2-.005),0,z),'kasa',0))
for sy in(-1,1): I.append(kut((.024,.012,h+.002),(0,sy*(d/2-.0048),h/2+.001),'kasa',0))
for sx in(-1,1):
    for sy in(-1,1):
        q=[(0,0),(-.036,0),(-.036,-.012),(-.012,-.012),(-.012,-.036),(0,-.036)];I.append(cek([(sx*(w/2+.0012+u),sy*(d/2+.0012+v)) for u,v in q],h+.002,'kasa',(0,0,h/2+.001)))
for x in(-.074,.074): I.append(kut((.006,d-.02,.07),(x,0,.10),'kasa',0))
I.append(kut((w-.02,.006,.07),(0,0,.10),'kasa',0))
I.append(boru([(-w/2+.004,0,.12),(-w/2+.004,0,.30),(-w/2+.03,0,.338),(-.06,0,.345),(.06,0,.345),(w/2-.03,0,.338),(w/2-.004,0,.30),(w/2-.004,0,.12)],1,'kasa',profil=[(-.013,-.006),(.013,-.006),(.013,.006),(-.013,.006)],yukari=(0,1,0) if 0 else None))
I.append(boru([(-.06,0,.345),(.06,0,.345)],.012,'metal',6))
def sis(p,e=(0,0,0)): 
    a=torna([(.0325,0),(.0335,.075),(.0300,.09),(.0335,.105),(.0325,.150),(.022,.172)],'sise',8,ust=False,aci=80);b=torna([(.0245,.168),(.0245,.190),(.010,.198)],'kapak',8,alt=False,aci=60);c=torna([(.0085,.197),(.0085,.219)],'uc',7,alt=False);return kop([a,b,c],p,e),[a,b,c]
S=[]
for i in range(3):
    for j in(-1,1): q,r=sis(((i-1)*.145,j*.072,.0125));S+=q;[bpy.data.objects.remove(x) for x in r]
q,r=sis((.40,-.17,0.0));S+=q;[bpy.data.objects.remove(x) for x in r]
# katlanmış havlu: 3 kat rulo kenarlı
T=[]
pr=[(-.070,.004),(-.078,.012),(-.070,.020),(.066,.021),(.074,.029),(.066,.037),(-.066,.038),(-.074,.046),(-.066,.054),(.066,.055),(.080,.046),(.083,.028),(.080,.010),(.070,.002),(-.060,.001)]
T.append(loft([[(HX+x+.002*math.sin(yy*30),.03+yy,z+(.002*math.sin(yy*25+x*30) if z>.05 else 0)) for yy,z in pr] for x in np.linspace(-.125,.125,5)],'havlu',aci=60))
g=birles(I+S+T,'su_seti');pisir('saha_su_seti','su_seti',[g],1024,.002);bitir('saha_su_seti','saha',1500,gor=((28,20),(200,26)),yakin=[((30,24),(.36,0,.07),.2)])
