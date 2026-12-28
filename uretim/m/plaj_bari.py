import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from bina import *
from bina import silindir,disk
yeni();mal()
def szf(P,N,q,g): 
    x,z=P[:,0],P[:,2];t=(z/.30)%1;l=g(P,[70,3,3],4,3);b=g(P,[24,3,4],4,6);c=np.array([.46,.35,.19])*(.55+.55*l+.35*(b-.5))[:,None]*(.62+.45*yum(.0,.35,t))[:,None];q['c']=c;q['h']=(1-t)*.03+(l-.5)*.022+(b-.5)*.012;q['r']=.95;return q
karo('saz','beton',(.46,.35,.19),2.4,fn=szf);k_ahsap('dos',(.36,.25,.15),2.4,.14,yatay=True,pur=.8);k_ahsap('bam',(.52,.38,.18),2.4,.08,dik=True,pur=.55,derz=.006)
M('ahs','ahsap',(.36,.23,.12),pur=.6,kir=.3);M('kutuk','ahsap',(.33,.23,.14),pur=.8,kir=.4);M('sazd','kumas',(.44,.33,.17),ip=200);M('ip','kumas',(.50,.40,.24),ip=300);M('beyaz','boya',(.75,.74,.70),pur=.4,kir=.2);M('mavi','boya',(.03,.30,.36),pur=.5,kir=.2,esk=.5);M('amp','isik',(.95,.75,.35),isik=(1.,.70,.28))
for i,c in enumerate([(.03,.16,.05),(.28,.11,.02),(.50,.04,.03),(.55,.40,.05),(.05,.12,.30),(.55,.55,.52)]): M(f's{i}','ekran',c,pur=.12)
B=Bina('plaj_bari');D=B.D;W,L=3.0,2.2
B.kk((2*W+1.6,2*L+1.8,.18),(0,-.2,.09),'dos')
for x in(-W,W):
    for y in(-L,L): D.append(boru([(x,y,.18),(x*1.01,y,1.4),(x,y*1.01,2.75)],[.12,.105,.10],'kutuk',10));D+=[torna([(.115,z),(.135,z+.03),(.115,z+.06)],'ip',10,(x,y,0),alt=False,ust=False) for z in(2.35,2.44)]
for y in(-L,L): D.append(boru([(-W-.5,y,2.78),(W+.5,y,2.78)],.085,'kutuk',8))
for x in(-W,W): D.append(boru([(x,-L-.4,2.86),(x,L+.4,2.86)],.08,'kutuk',8))
# saz çatı: iki kademeli kırma, püsküllü saçak
def cat(w,l,z0,z1,sr,dl):
    a=[(-w,-l,z0),(w,-l,z0),(w,l,z0),(-w,l,z0)];R=[(-sr,0,z1),(sr,0,z1)]
    for Q in([a[0],a[1],R[1],R[0]],[a[1],a[2],R[1],R[1]],[a[2],a[3],R[0],R[1]],[a[3],a[0],R[0],R[0]]): B.yz(Q,'saz',.9);B.yz([(p[0]*.985,p[1]*.985,p[2]-.14) for p in(Q[1],Q[0],Q[3],Q[2])],'saz',1.2)
    rg=np.random.default_rng(3)
    for i in range(4):
        p,q=np.array(a[i]),np.array(a[(i+1)%4]);n=int(np.linalg.norm(q-p)/.075);d=(q-p)/n;o=np.array([d[1],-d[0],0])/np.linalg.norm(d)
        bm=bmesh.new()
        for k in range(n):
            u=p+d*(k+rg.random()*.4);h=dl*(.65+.6*rg.random());w_=.065+.03*rg.random();e=o*(.02+.05*rg.random());bm.faces.new([bm.verts.new(tuple(x)) for x in(u+[0,0,.03]-o*.03,u+d/np.linalg.norm(d)*w_+[0,0,.03]-o*.03,u+d/np.linalg.norm(d)*w_*.7+e-[0,0,h],u+d/np.linalg.norm(d)*w_*.2+e-[0,0,h*.93])])
        ob_=ur._ob(bm,'sazd',duz=True);m=ob_.modifiers.new('s','SOLIDIFY');m.thickness=.03;m.offset=-1;uygula(ob_);D.append(ob_)
cat(W+1.05,L+1.05,2.62,4.35,1.3,.26);cat(1.75,1.0,4.02,4.95,.9,.20)
D.append(boru([(-1.0,0,4.97),(1.0,0,4.97)],.09,'sazd',8));D+=[boru([(q*x,-L*.0+s*L,2.80),(q*x*.42,s*.2,4.12)],.04,'kutuk',6) for q in(-1,1) for x in(1.2,2.6) for s in(-1,1)]
# bar tezgâhı U biçimli
zc=1.12
B.kk((4.4,.12,.92),(0,-1.55,.64),'bam','yYxX');[B.kk((.12,2.1,.92),(q*2.14,-.56,.64),'bam','xXyY') for q in(-1,1)]
D+=[kut((4.95,.62,.07),(0,-1.62,zc+.02),'ahs',.02,seg=2)]+[kut((.62,1.85,.07),(q*2.165,-.38,zc+.02),'ahs',.02,seg=2) for q in(-1,1)]+[boru([(-2.2,-1.80,.36),(2.2,-1.80,.36)],.028,'kutuk',7)]
for x in(-2.14,-.7,.7,2.14): D.append(boru([(x,-1.63,.18),(x,-1.63,1.08)],.055,'kutuk',8))
# arka raf + şişeler, buzdolabı, blender, bardaklar
B.kk((4.2,.08,1.95),(0,1.62,1.15),'bam','yYxXZ')
for z in(1.15,1.55,1.95): D.append(kut((3.6,.26,.035),(0,1.45,z),'ahs',.006))
rg=np.random.default_rng(8)
def sise(x,y,z,c,h=.28,r_=.036): return torna([(0,0),(r_,0),(r_*1.03,.01),(r_,h*.58),(r_*.42,h*.76),(r_*.36,h*.95),(r_*.44,h*.96),(r_*.44,h),(0,h)],c,8,(x,y,z),aci=50)
for z in(1.168,1.568,1.968):
    x=-1.7
    while x<1.7:
        if rg.random()>.12: D.append(sise(x,1.45+rg.normal(0,.015),z,f's{int(rg.integers(6))}',.24+.09*rg.random(),.030+.012*rg.random()))
        x+=.115+.05*rg.random()
D+=[kut((3.6,.55,.05),(0,1.28,.98),'ahs',.01),kut((.75,.52,.76),(-1.3,1.28,.58),'beyaz',.02),kut((.70,.03,.68),(-1.3,1.01,.58),'siyah',.01),kut((1.9,.05,.74),(.55,1.04,.58),'mavi',.01),kut((.02,.06,.40),(-1.02,.98,.62),'krom',.004)]+[torna([(.07,0),(.075,.10),(.05,.13),(.055,.15),(.085,.34),(.07,.35),(.07,.38),(0,.38)],'siyah' if i else 'krom',12,(.2+i*.3,1.25,1.005)) for i in range(2)]
for i in range(7): D.append(torna([(0,0),(.028,.002),(.036,.13),(.033,.13),(.026,.01)],'far' if 0 else 's5',9,(1.0+(i%4)*.09,1.18+(i//4)*.09,1.005),ust=False))
# tezgâh üstü: ananas, meyve kâsesi, içecekler
def ananas(x,y,z): return [kure(.075,(x,y,z+.11),'sazd' if 0 else 's3',10,(1,1,1.4))]+[boru([(x,y,z+.20),(x+math.cos(a)*.05,y+math.sin(a)*.05,z+.32),(x+math.cos(a)*.10,y+math.sin(a)*.10,z+.36)],[.016,.013,.003],'s0',4) for a in np.arange(7)/7*2*PI]
D+=ananas(-1.9,-1.6,1.18)+ananas(-1.7,-1.5,1.18);D+=[torna([(.05,0),(.06,.01),(.14,.09),(.135,.09),(.05,.015)],'ahs',14,(1.75,-1.55,1.175),ust=False)]+[kure(.045,(1.75+math.cos(a)*.06,-1.55+math.sin(a)*.06,1.24),('s2','s3','s1')[i%3],8) for i,a in enumerate(np.arange(5)/5*2*PI)]
for x,c in((-.6,'s2'),(.35,'s3'),(.55,'s1')): D+=[torna([(0,0),(.03,.003),(.034,.05),(.040,.15),(0,.145)],c,10,(x,-1.72,1.175)),boru([(x,-1.72,1.25),(x+.03,-1.74,1.38)],.004,'beyaz',4)]
# tabureler
for x in(-1.75,-.88,0,.88,1.75): D+=[torna([(0,.92),(.17,.92),(.18,.935),(.18,.955),(.165,.975),(0,.98)],'ahs',16,(x,-2.35,0))]+[boru([(x+a*.10,-2.35+b*.10,.93),(x+a*.19,-2.35+b*.19,.18)],.020,'kutuk',6) for a in(-1,1) for b in(-1,1)]+[boru([(x+a*.155,-2.35-.155,.45),(x+a*.155,-2.35+.155,.45)],.012,'kutuk',5) for a in(-1,1)]+[boru([(x-.155,-2.35+a*.155,.45),(x+.155,-2.35+a*.155,.45)],.012,'kutuk',5) for a in(-1,1)]
# ışık dizisi, sörf tahtası, basamak, varil masa, kova
P=[]
for i in range(6):
    x0,x1=-W+i*1.0,-W+(i+1)*1.0
    for t in np.linspace(0,1,5)[:-1]: x=x0+(x1-x0)*t;P.append((x,-L-.12,2.62-.16*math.sin(t*PI)))
P.append((W,-L-.12,2.62));D.append(boru(P,.007,'siyah',4));D+=[kure(.035,(p[0],p[1],p[2]-.05),'amp',7) for i,p in enumerate(P) if i%2==1]
sb=loft([[(x*w,z,y) for x,z in((-1,0),(-.6,-.035),(.6,-.035),(1,0),(.7,.03),(-.7,.03))] for y,w in((0,.04),(.12,.15),(.6,.25),(1.2,.28),(1.8,.22),(2.15,.09),(2.25,.02))],'mavi',aci=60);koy(sb,(0,0,0),(-8,0,0));koy(sb,(W+.28,-L+.65,.19),(0,0,70));D.append(sb)
D+=[kut((1.6,.35,.09),(0,-3.17,.045),'ahs',.01)]+[torna([(0,0),(.27,0),(.33,.38),(.27,.80),(0,.80)],'kutuk',14,(-3.3,-1.7,.18))]+[torna([(r_-.0,z),(r_+.012,z),(r_+.012,z+.05),(r_,z+.05)],'siyah',14,(-3.3,-1.7,.18),alt=False,ust=False) for r_,z in((.302,.12),(.312,.60))]
B.bitir(40000,dilim=2.5,grup=2,pahr=.005,yakin=[((25,8),(0,-1.5,1.6),2.7),((180,14),(0,.6,1.7),2.5),((40,25),(0,0,3.6),4.)])
