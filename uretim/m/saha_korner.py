import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
M('direk','plastik',onalti('e8c416'),pur=.38,esk=.2);M('yay','boya',(.02,.02,.022),pur=.4);M('kok','kaucuk',(.025,.025,.027))
def dik(P,N,q):
    x=P[:,0];c=q['c'];k=np.exp(-((x-.032)/.0016)**2);c=c*(1-.35*k)[:,None]
    for z0,s in((1.485,-1),(1.145,1)): 
        d=np.abs(P[:,2]-(z0+s*(x-.015)*.17/.40)-0);
    return dict(c=c,h=q['h']+np.sin(x*60+P[:,2]*25)*.0004)
M('bayrakk','kumas',onalti('c4161c'),ip=1500,fn=dik,kivrim=.003,kir=.15)
I=[sil(.0155,1.22,(0,0,.875),'direk',12,kapak=False),kure(.0165,(0,0,1.484),'direk',10,s=(1,1,.8))]
I.append(torna([(.055,0),(.058,.006),(.050,.016),(.030,.024),(.024,.060),(.024,.075)],'kok',12))
t=np.arange(0,43)/7;I.append(boru([(.0205*math.cos(a*2*PI),.0205*math.sin(a*2*PI),.078+a*.0285) for a in t],.0038,'yay',4,yukari=(0,0,1)))
I.append(sil(.012,.20,(0,0,.17),'yay',6,kapak=False));I.append(torna([(.024,.25),(.0245,.268),(.0175,.285)],'kok',10))
# bayrak: çok bölmeli üçgen
n=11;bm=bmesh.new();V={}
for i in range(n+1):
    for j in range(n+1-i): V[i,j]=bm.verts.new((.0165+.42*i/n,.010*math.sin(i*.9+j*.35)*i/n,1.47-.34*((j+i*.5)/n)))
for i in range(n):
    for j in range(n-i):
        bm.faces.new((V[i,j],V[i,j+1],V[i+1,j]))
        if j<n-i-1: bm.faces.new((V[i+1,j],V[i,j+1],V[i+1,j+1]))
b=_ob(bm,'bayrakk',ad='bayrak',aci=180) if 0 else None
import ur
b=ur._ob(bm,'bayrakk',ad='bayrak',aci=180)
g=birles(I,'direk')
pisir('saha_korner','direk',[g],1024,.0012);pisir('saha_korner','bayrak',[b],1024,0,cift=True);bitir('saha_korner','saha',800,gor=((20,6),(140,10)),yakin=[((15,8),(.18,0,1.32),.24),((20,18),(0,0,.14),.17)])
