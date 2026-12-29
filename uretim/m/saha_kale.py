import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
M('beyaz','boya',(.80,.80,.79),pur=.34,altrenk=(.55,.55,.54),esk=.25);M('gri','boya',(.55,.56,.57),pur=.4);M('metal','metal',(.55,.55,.56),pur=.35);M('kanca','plastik',(.75,.75,.74),pur=.4);M('kauc','kaucuk',(.03,.03,.03))
W,H=7.32,2.44;gx,gy=.10,.12;I=[]   # oval kesit: 100 mm yüz, 120 mm derinlik
ov=[(.5*math.cos(a),.5*math.sin(a)) for a in np.arange(16)/16*2*PI];y0=gy/2
xd=W/2+gx/2;zd=H+gx/2
pv=[(gx*u,gy*v) for u,v in ov]
def dik(x):
    bm=boru([(x,y0-1+0,0),(x,y0-1+0,H-.10)],1,'beyaz',profil=pv,yukari=(0,1,0));return bm
yc=-1+gy/2
for s in(-1,1): I.append(boru([(s*xd,yc,0),(s*xd,yc,H-.09)],1,'beyaz',profil=pv,yukari=(0,1,0)))
I.append(boru([(-W/2+.09,yc,zd),(W/2-.09,yc,zd)],1,'beyaz',profil=[(gx*u,gy*v) for u,v in ov],yukari=(0,1,0)))
# köşe birleşimleri: gönye (iç ölçüyü bozmaz)
def kose(s):
    L=[];
    for (px,pz),(dx,dz) in (((s*xd,H-.09),(0,1)),((s*xd,H+gx*.5),(s*.5,.5)),((s*(W/2-.09),zd),(1,0))):pass
    A=[];B=[]
    for u,v in pv: A.append((s*(xd)+s*u,yc+v,H-.09));
    M_=[(s*xd+s*u,yc+v,zd+u) for u,v in pv];C=[(s*(W/2-.09),yc+v,zd+u) for u,v in pv];return loft([A,M_,C],'beyaz',kapak=False,aci=50)
I+=[kose(-1),kose(1)]
for s in(-1,1):   # birleşim halkaları ve vidalar
    I.append(boru([(s*xd,yc,H-.115),(s*xd,yc,H-.065)],1,'gri',profil=[(1.06*a,1.05*b) for a,b in pv],yukari=(0,1,0),aci=50))
    I.append(boru([(s*(W/2-.115),yc,zd),(s*(W/2-.065),yc,zd)],1,'gri',profil=[(1.06*a,1.05*b) for a,b in pv],yukari=(0,1,0),aci=50))
    I.append(kut((.17,.19,.012),(s*xd,yc,.006),'metal',.003))
    # yer çerçevesi, gerdirme direği
    I.append(boru(egri([(s*xd,yc+.05,.045),(s*xd,.5,.045),(s*xd,.86,.045),(s*(xd-.03),.95,.045),(s*(xd-.12),.97,.045)],3),.028,'gri',8))
    I.append(sil(.034,2.30,(s*(xd-.55),.96,1.15),'gri',10));I.append(kure(.036,(s*(xd-.55),.96,2.30),'gri',8));I.append(sil(.075,.012,(s*(xd-.55),.96,.006),'metal',12))
    I.append(boru([(s*(xd-.55),.94,2.22),(s*(xd-.55),.90,2.22),(s*(xd-.55),.89,2.18)],.007,'metal',5))
    I.append(kut((.08,.12,.05),(s*(xd-.55),.97,.045),'metal',.006))
I.append(boru([(-xd+.12,.97,.045),(xd-.12,.97,.045)],.028,'gri',8))
for x in(-2.4,0,2.4): I.append(kut((.09,.012,.09),(x,1-.006,.045),'kauc',0)) if 0 else I.append(boru([(x,.94,.045),(x,.94,.02)],.034,'kauc',6))
# ağ kancaları: direk arkasında ve üst direkte
def kanca(p,d):
    x,y,z=p;return boru([(x,y,z),(x+d[0]*.0,y+.028,z),(x+d[0]*.018,y+.034,z+d[1]*.018),(x+d[0]*.026,y+.020,z+d[1]*.026)],.0045,'kanca',4)
for x in np.linspace(-W/2+.2,W/2-.2,19): I.append(kanca((x,yc+gy/2-.004,zd),(0,1)))
for s in(-1,1):
    for z in np.linspace(.2,H-.2,8): I.append(kanca((s*xd,yc+gy/2-.004,z),(s,0)))
g=birles(I,'kale')
print('iç genişlik',2*(xd-gx/2),'iç yükseklik',zd-gx/2)
pisir('saha_kale','kale',[g],2048,.003,pay=.002,cift=True);bitir('saha_kale','saha',4000,gor=((25,12),(200,16)),yakin=[((25,5),(3.6,-.8,2.35),.5),((205,14),(3.4,.8,.4),.8)])
