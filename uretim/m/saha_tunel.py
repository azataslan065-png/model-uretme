import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
def bez(P,N,q):
    c,h,r=q['c'],q['h'],q['r'];y=P[:,1]
    for y0 in RY: h-=np.exp(-((y-y0)/.03)**2)*.004*-1;c*=(1-.25*np.exp(-((np.abs(y-y0)-.034)/.005)**2))[:,None]
    h+=np.sin(y*9+gur(P,(1.5,1,1.5),3,3)*9)*.004*(1-np.abs(P[:,2]-1.6)/1.8);return dict(c=c,h=h,r=r)
M('tente','kumas',onalti('1d2126'),ip=900,fn=bez,kivrim=.010,pur=.8);M('kaburga','metal',(.50,.51,.53),pur=.38);M('koyu','boya',onalti('24282d'),pur=.45)
def hali(P,N,q):
    n=gur(P,420.,2,3);k=np.exp(-((np.abs(P[:,0])-1.62)/.03)**2);c=kar(q['c'],np.array([.16,.17,.19]),k)*(.7+n*.6)[:,None];return dict(c=c,h=q['h']+n*.0012,r=np.full(len(P),.95))
M('hali','kaucuk',(.022,.028,.045),fn=hali);M('isikserit','isik',(.9,.95,1.),isik=(.85,.93,1.));M('pano','boya',(.035,.038,.045),pur=.28,esk=.1);M('zemin','kaucuk',(.05,.05,.052));M('civata','metal',(.5,.5,.5),pur=.35)
W=2.0;RY=np.linspace(-2.9,2.94,6);I=[]
def kemer(k=0,n=18):
    a=np.linspace(PI,0,n-5);u=[(-W-k,.06),(-W-k,.75),(-W-k,1.45)];return np.array(u+[((W+k)*math.cos(t),1.78+(.80+k)*math.sin(t)) for t in a]+[(-x,z) for x,z in u[::-1]])
K0=kemer();ys=[]
for a,b in zip(RY,RY[1:]): ys+=[a,(a+b)/2]
ys+=[RY[-1]];G=[]
for i,y in enumerate(ys):
    s=.035 if i%2 else 0;nn=K0-np.array([0,1.2]);nn/=np.linalg.norm(nn,axis=1,keepdims=True);G.append([(p[0]-n[0]*s*(p[1]>.1),y,p[1]-n[1]*s*(p[1]>.1)) for p,n in zip(K0,nn)])
I.append(yuzey(G,'tente',.014,aci=70))
for y in RY:
    k=kemer(-.045,18);I.append(boru([(x,y,z) for x,z in k],.026,'kaburga',6))
    for s in(-1,1): I.append(kut((.14,.14,.014),(s*(W-.045),y,.053),'kaburga',0))
for x,z in((-W+.05,1.5),(W-.05,1.5),(0,2.52)): I.append(boru([(x,RY[0],z),(x,RY[-1],z)],.017,'kaburga',6))
# taban, halı, ışık
I+=[kut((4.3,6,.04),(0,0,.02),'zemin',.008),kut((3.46,5.98,.012),(0,0,.047),'hali',0)]
for s in(-1,1):
    I.append(kut((.05,5.8,.10),(s*1.885,0,.20),'koyu',.006));I.append(kut((.016,5.7,.045),(s*1.853,0,.21),'isikserit',0))
    I.append(kut((.05,5.8,.06),(s*1.72,0,1.98+.12),'koyu',0,rot=(0,s*38,0)));I.append(kut((.034,5.7,.014),(s*1.703,0,2.078),'isikserit',0,rot=(0,s*38,0)))
# ağız çerçevesi ve pano
k=kemer(.03,24);I.append(boru([(x,-2.94,z) for x,z in k],1,'koyu',profil=[(-.055,-.04),(.055,-.04),(.055,.05),(-.055,.05)],yukari=None,aci=50))
I.append(kut((3.3,.09,.62),(0,-2.95,2.69),'koyu',.012,seg=2));I.append(kut((3.18,.02,.50),(0,-2.992,2.69),'pano',.004))
for x in(-1.2,1.2): I.append(boru([(x,-2.90,2.95),(x,-2.45,2.44)],.018,'kaburga',6))
# korkuluk: ağızda iki yanda kısa
for s in(-1,1):
    x=s*2.16;P=egri([(x,-1.75,.06),(x,-1.75,.86),(x,-1.83,.98),(x,-1.95,1.02),(x,-2.8,1.02),(x,-2.92,.98),(x,-2.975,.86),(x,-2.975,.06)],3);I.append(boru(P,.021,'kaburga',8))
    I.append(boru([(x,-1.75,.52),(x,-2.975,.52)],.014,'kaburga',6))
    for y in(-1.75,-2.93): I.append(kut((.10,.10,.012),(x,y,.046),'kaburga',0))
I.append(kut((.24,1.4,.04),(2.13,-2.3,.02),'zemin',0));I.append(kut((.24,1.4,.04),(-2.13,-2.3,.02),'zemin',0))
g=birles(I,'govde');pisir('saha_tunel','govde',[g],2048,.004,isikguc=6)
bitir('saha_tunel','saha',8000,gor=((28,10),(205,18)),yakin=[((12,4),(0,-2.0,1.3),2.0)])
