import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
def al(k):
    return lambda P,N,q:dict(r=np.full(len(P),k,np.float32)+(q['n1']-.5)*.07+(q['n2']-.5)*.04,m=np.ones(len(P)))
M('altin','metal',(.93,.63,.23),fn=al(.17),kir=.10);M('mat','metal',(.80,.52,.18),fn=al(.36),kir=.15);M('mermer','mermer',(.010,.010,.012),pur=.12,kir=.05,damarrenk=(.30,.29,.27),damar=40);M('plaka','metal',(.90,.62,.25),pur=.25,firca='x',kir=0)
I=[torna([(.066,0),(.070,.003),(.070,.024),(.067,.028),(.062,.030),(.062,.068),(.059,.072),(.040,.0725)],'mermer',32,aci=50)]
zb=.0715
# burgulu gövde: 5 loblu, yukarı doğru dönen
def g(z):
    t=(z-zb)/.255;return t
def lob(a,z,r):
    t=np.clip(g(z),0,1);k=math.sin(PI*min(1,t*1.12+.02))**.8;return r*(1+.17*k*math.cos(5*(a-2.6*t)))
pr=[(.050,zb),(.0515,zb+.004),(.049,zb+.009),(.040,zb+.016),(.032,zb+.028),(.0265,zb+.045)]
for t in np.linspace(.22,1,15): pr.append((.0245+.030*math.sin((t-.18)/.82*PI*.62)**1.5+.004*(1-t),zb+.255*t))
I.append(torna(pr,'altin',40,fn=lob,aci=80,ust=False))
zt=zb+.255;I.append(torna([(.0475,zt-.004),(.054,zt),(.0555,zt+.005),(.0525,zt+.010),(.044,zt+.013),(.032,zt+.011)],'mat',30,alt=False,ust=False))
I.append(torna([(.040,zt+.009),(.040,zt+.016),(.030,zt+.020)],'altin',26,alt=False,ust=False))
rk=.0535;zc=.45-rk;bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=30,v_segments=18,radius=rk);import ur
I.append(koy(ur._ob(bm,'altin',aci=80),(0,0,zc)))
# küreyi tutan üç kavis
for i in range(5):
    a=i/5*2*PI;P=[]
    for t in np.linspace(0,1,7): e=-1.15+1.05*t;rr=rk+.0035-.003*t;P.append((rr*math.cos(e)*math.cos(a+t*.7),rr*math.cos(e)*math.sin(a+t*.7),zc+rr*math.sin(e)))
    I.append(boru(P,np.linspace(.0052,.0016,7),'mat',5))
a=np.linspace(-.42,.42,7);I.append(yuzey([[(.0637*math.sin(t),-.0637*math.cos(t),z) for z in(.037,.061)] for t in a],'plaka',.0018))
k=birles(I,'kupa');pisir('saha_kupa_turnuva','kupa',[k],2048,.0008);bitir('saha_kupa_turnuva','saha',4000,gor=((20,8),(110,24)),yakin=[((15,10),(0,0,.33),.11)])
