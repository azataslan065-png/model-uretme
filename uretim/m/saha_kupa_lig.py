import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
def temizm(k): 
    def f(P,N,q): r=np.full(len(P),k,np.float32)+(q['n1']-.5)*.08+(q['n2']-.5)*.05;return dict(r=r,m=np.ones(len(P)))
    return f
M('gumus','metal',(.78,.78,.77),pur=.16,kir=.12,fn=temizm(.15));M('mat','metal',(.62,.62,.61),pur=.34,kir=.2,fn=temizm(.34));M('altin','metal',(.90,.62,.22),pur=.16,kir=.1,fn=temizm(.16));M('ahsap','ahsap',onalti('3b2116'),eks='x',pur=.30,kir=.15,esk=.2);M('keçe','kumas',(.03,.05,.03));M('plaka','metal',(.80,.79,.74),pur=.22,firca='x',kir=.05)
I=[]
I.append(torna([(.105,0),(.112,.004),(.112,.030),(.1105,.0345),(.106,.038),(.1015,.0405),(.100,.045),(.100,.082),(.0985,.088),(.094,.0925),(.087,.0950),(.070,.096)],'ahsap',30,aci=60))
z=.096
pr=[(.074,z),(.076,z+.006),(.066,z+.014),(.050,z+.026),(.034,z+.045),(.024,z+.068),(.021,z+.085),(.029,z+.092),(.034,z+.101),(.029,z+.110),(.022,z+.117),(.025,z+.128),(.045,z+.146),(.070,z+.168),(.088,z+.196)]
# gövdede yatay yivler
zz=np.linspace(z+.206,z+.330,7)
for i,h in enumerate(zz):
    r=.094+.012*math.sin((h-zz[0])/(zz[-1]-zz[0])*PI*.9);pr+=[(r,h),(r+.0035,h+.006),(r,h+.0125)]
pr+=[(.098,z+.352),(.086,z+.395),(.080,z+.440),(.082,z+.490),(.092,z+.545),(.105,z+.585)]
I.append(torna(pr,'gumus',30,ust=False));I.append(torna([(.105,z+.583),(.111,z+.588),(.113,z+.594),(.110,z+.600),(.103,z+.601),(.099,z+.597)],'altin',40,ust=False,alt=False))
I.append(torna([(.099,z+.597),(.087,z+.545),(.077,z+.490),(.075,z+.44),(.08,z+.40),(.06,z+.36),(0,z+.35)],'gumus',20,alt=False))
def fl(a,zv,r): return r
I.append(torna([(.0215,z+.0915),(.0355,z+.101),(.0215,z+.1105)],'altin',28,alt=False,ust=False)) if 0 else None
# uzun kavisli kulplar
kp=egri([(.079,0,z+.455),(.110,0,z+.500),(.150,0,z+.515),(.180,0,z+.480),(.183,0,z+.415),(.165,0,z+.330),(.142,0,z+.245),(.118,0,z+.190),(.088,0,z+.182),(.072,0,z+.176)],4)
t=np.linspace(0,1,len(kp));rr=.0058+.0042*np.sin(t*PI)**.7;h=boru(kp,rr,'gumus',8,yukari=(0,1,0));I+=[h,ayna(h)]
for s in(1,): 
    sp=boru(np.array([(.150+.0205*k*math.cos(a)-.014,0,z+.538+.0205*k*math.sin(a)) for a,k in zip(np.linspace(-.9,5.2,20),np.linspace(1.25,.35,20))]),np.linspace(.0062,.0030,20),'altin',5,yukari=(0,1,0));I+=[sp,ayna(sp)]
I.append(torna([(.0290,z+.0925),(.0365,z+.0965),(.0385,z+.101),(.0365,z+.1055),(.0290,z+.1095)],'altin',30,alt=False,ust=False));I.append(torna([(.0745,z-.001),(.0785,z+.0015),(.0785,z+.0055),(.0735,z+.0085)],'altin',34,alt=False,ust=False))
# boş plaka: kaideye saran kavisli levha
a=np.linspace(-.42,.42,9);I.append(yuzey([[(.1035*math.sin(t),-.1035*math.cos(t),zq) for zq in(.049,.076)] for t in a],'plaka',.0025,aci=50))
g=birles([x for x in I if x],'kupa');pisir('saha_kupa_lig','kupa',[g],2048,.0012,cift=True);bitir('saha_kupa_lig','saha',6000,gor=((20,6),(75,20)),yakin=[((15,10),(0,0,.17),.11)])
