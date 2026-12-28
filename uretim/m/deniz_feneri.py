import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from bina import *
from bina import silindir,disk
yeni();mal()
def bant(P,N,q,g): return q
k_siva('beyaz',(.72,.71,.67),ince=2.);k_siva('kirm',(.48,.06,.045),ince=2.);k_tas('tas',(.44,.41,.35));k_siva('ic',(.60,.58,.52));k_beton('zemin',(.40,.39,.36),3.,True)
M('kirmizi','boya',(.45,.03,.022),pur=.35,kir=.5,esk=.4);M('demir','boya',(.05,.055,.06),pur=.45,kir=.4,esk=.3);M('ahs','ahsap',(.24,.13,.06),pur=.6,kir=.5);M('mercek','ekran',(.55,.65,.62),pur=.05);M('isk','isik',(.9,.8,.5),isik=(1.,.85,.45));M('pirinc','metal',(.75,.55,.22),pur=.3)
B=Bina('deniz_feneri');D=B.D;H=19.;r=lambda z:3.0-1.15*(z/H)**.85
# taş kaide
n=32;kap_=[(PI*1.5-.17,PI*1.5+.17)]
at=[(PI*1.5-.24,PI*1.5+.24,0,2.5)]
silindir(B,3.75,3.55,0,1.3,'tas',n,nz=1,at=[(PI*1.5-.24,PI*1.5+.24,0,2)]);disk(B,2.9,3.55,1.3,'tas',n,bos=[(PI*1.5-.24,PI*1.5+.24)])
# gövde bantları (kırmızı-beyaz), pencere boşluklu
W_=[(PI*1.5,6.2),(PI*.5,9.2),(PI*1.5,12.2),(PI*.5,15.2)]
zb=[0,4,7,10,13,16,H]
for i,(a,b) in enumerate(zip(zb,zb[1:])):
    m='beyaz' if i%2==0 else 'kirm';nz=max(2,int((b-a)/.5));at=[]
    if i==0: at=[(PI*1.5-.24,PI*1.5+.24,0,2.5)]
    for aa,zz in W_:
        if a<=zz<b: at.append((aa-.20,aa+.20,zz-.52,zz+.98))
    silindir(B,r(a),r(b),a,b,m,n,nz=nz,at=at);silindir(B,r(a)-.42,r(b)-.42,a,b,'ic',n,nz=nz,ic=True,at=at)
# pencere/kapı söveleri
def sove(aa,z0,z1,w,kapi=False):
    R=r((z0+z1)/2);c,s=math.cos(aa),math.sin(aa);yn=math.degrees(aa)-90;L=[]
    kal=.62;rr=R-.18
    for q in(-1,1): L.append(kut((.14,kal,z1-z0+.14),(q*(w/2+.05),0,(z0+z1)/2),'beyazd',.01))
    L.append(kut((w+.24,kal,.16),(0,0,z1+.06),'beyazd',.01));L.append(kut((w+.30,kal+.08,.12),(0,.04,z0-.05),'beyazd',.01)) if not kapi else 0
    if not kapi: L+=[kut((w,.05,.05),(0,.05,(z0+z1)/2),'demir',0),kut((.05,.05,z1-z0),(0,.05,(z0+z1)/2),'demir',0)];g=kut((w,.01,z1-z0),(0,.05,(z0+z1)/2),'cam',0);B.CM.append(koy(g,(c*rr,s*rr,0),(0,0,yn)))
    D.append(koy(birles(L),(c*rr,s*rr,0),(0,0,yn)))
M('beyazd','boya',(.70,.69,.64),pur=.6,kir=.5)
for aa,zz in W_: sove(aa,zz-.5,zz+.95,.62)
sove(PI*1.5,0,2.42,1.25,True);D.append(koy(birles([kut((.60,.07,2.3),(.30,0,1.17),'ahs',.01),kut((.60,.09,.10),(.30,0,.6),'demir',.004),kut((.60,.09,.10),(.30,0,1.8),'demir',.004),torna([(.05,-.01),(.07,0),(.05,.01),(.035,0),(.05,-.01)],'pirinc',12,(.52,.07,1.1),(90,0,0),alt=False,ust=False)]),(-.62,-3.0,0),(0,0,-105)))
D.append(koy(birles([kut((.60,.07,2.3),(-.30,0,1.17),'ahs',.01),kut((.60,.09,.10),(-.30,0,.6),'demir',.004),kut((.60,.09,.10),(-.30,0,1.8),'demir',.004)]),(.62,-3.0,0),(0,0,105)))
for q in(-1,1): B.kk((.5,1.0,1.38),(q*1.02,-3.35,.69),'tas','xXyZ') 
B.kk((1.7,.7,.0+.12),(0,-4.1,.06),'tas','xXyZ')
disk(B,0,2.6,.05,'zemin',n)
# içeride sarmal merdiven
N_=78;zt=H-.35
D.append(sil(.13,zt,(0,0,zt/2),'demir',10,kapak=False))
for i in range(N_):
    a=PI*1.5+.7+i*.30;z=.25+(zt-.45)*i/N_;R=min(r(z)-.55,1.65);c,s=math.cos(a),math.sin(a);p=np.array([-s,c,0]);d=np.array([c,s,0]);bm=bmesh.new();v=[bm.verts.new(tuple(q)) for q in(d*.12-p*.03+[0,0,z],d*R-p*R*.17+[0,0,z],d*R+p*R*.17+[0,0,z],d*.12+p*.03+[0,0,z])];f=bm.faces.new(v);ex=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(0,0,-.04),verts=[x for x in ex['geom'] if isinstance(x,bmesh.types.BMVert)]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);D.append(ur._ob(bm,'demir'))
D.append(boru([(math.cos(PI*1.5+.7+i*.30)*(min(r(.25+(zt-.45)*i/N_)-.55,1.65)-.04),math.sin(PI*1.5+.7+i*.30)*(min(r(.25+(zt-.45)*i/N_)-.55,1.65)-.04),1.15+(zt-.45)*i/N_) for i in range(N_)],.022,'demir',5))
# galeri: konsol, döşeme, korkuluk
g=torna([(1.80,H-.75),(1.95,H-.55),(2.05,H-.30),(2.75,H-.12),(2.80,H-.10),(2.80,H+.05),(1.35,H+.05)],'beyazd',32,alt=False,ust=False);D.append(g)
for i in range(16): a=i/16*2*PI;c,s=math.cos(a),math.sin(a);D.append(koy(yan([(1.78,H-1.05),(1.86,H-1.05),(2.62,H-.16),(1.80,H-.16)],-.05,.05,'beyazd',pah=.01),(0,0,0),(0,0,math.degrees(a)-90)))
D+=korkuluk([(math.cos(a)*2.68,math.sin(a)*2.68,H+.05) for a in np.linspace(0,2*PI,33)],1.05,'demir',.70,.022,(.33,.66),6)
# fener odası
lz=H+.05;R=1.35;D+=[torna([(R+.05,lz),(R+.05,lz+.75),(R-.08,lz+.75),(R-.08,lz)],'kirmizi',16,alt=False,ust=False),torna([(R+.08,lz+.75),(R+.08,lz+.83),(R-.10,lz+.83)],'demir',16,alt=False,ust=False),torna([(R+.08,lz+2.55),(R+.08,lz+2.68),(R-.10,lz+2.68)],'demir',16,alt=False,ust=False)]
for i in range(16):
    a,b=i/16*2*PI,(i+1)/16*2*PI;P=lambda t,z,rr=R:(math.cos(t)*rr,math.sin(t)*rr,z);D.append(boru([P(a,lz+.83),P(a,lz+2.55)],.028,'demir',5));D.append(boru([P(a,lz+1.68),P(b,lz+1.68)],.016,'demir',4));B.camd([P(a,lz+.83),P(b,lz+.83),P(b,lz+2.55),P(a,lz+2.55)])
D+=[torna([(R+.28,lz+2.62),(R+.30,lz+2.70),(R+.10,lz+2.86),(.95,lz+3.20),(.55,lz+3.55),(.24,lz+3.75),(.22,lz+3.95),(.30,lz+4.02),(.30,lz+4.18),(.12,lz+4.36),(.04,lz+4.45)],'kirmizi',32,alt=False),boru([(0,0,lz+4.4),(0,0,lz+5.5)],[.03,.012],'demir',6)]
# mercek (Fresnel) + kaide
D+=[torna([(.40,lz),(.34,lz+.10),(.20,lz+.20),(.20,lz+.85),(.50,lz+.95),(.50,lz+1.02),(0,lz+1.02)],'demir',18),torna([(.42,lz+1.05)]+[(.42+.16*math.sin(PI*(k+.5)/9)+(.05 if e else 0),lz+1.05+1.15*(k+(1 if e else .15))/9) for k in range(9) for e in(0,1)]+[(.42,lz+2.22)],'mercek',20,alt=False,ust=False),kure(.16,(0,0,lz+1.62),'isk',12),torna([(.48,lz+2.20),(.50,lz+2.26),(.20,lz+2.40),(0,lz+2.42)],'pirinc',18),torna([(.48,lz+1.02),(.50,lz+1.07),(.44,lz+1.08)],'pirinc',18,alt=False,ust=False)]
B.bitir(40000,dilim=3.,grup=2,pahr=.008,yakin=[((20,10),(0,-1.5,20.3),3.4),((12,6),(0,-3,2.2),3.0),((215,18),(0,0,10),11)])
