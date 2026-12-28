import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from bina import *
from bina import silindir,disk
yeni();mal()
k_sac('dis',(.50,.54,.56),2.,.20,kir=.35);k_sac('ic',(.62,.63,.62),2.,.20,kir=.15);k_sac('kap',(.10,.20,.33),2.,.25,kir=.4);k_beton('zemin',(.40,.40,.39),3.,True,panel=(3.,3.),pur=.5);k_beton('beton',(.42,.41,.39))
M('celik','boya',(.45,.47,.48),pur=.45,kir=.4);M('sari','boya',(.78,.50,.02),pur=.4,kir=.3);M('led','isik',(.85,.9,.95),isik=(.9,.95,1.));M('kirm','boya',(.50,.02,.02),pur=.35,kir=.3);M('mavi','boya',(.04,.14,.30),pur=.4,kir=.3);M('beyaz','boya',(.72,.73,.72),pur=.4,kir=.3);M('ahs','ahsap',(.42,.29,.17),pur=.75,kir=.4)
B=Bina('hangar');D=B.D;B.b=3.2;W=14.;L0,L1=-13.,13.;HE=6.2;HR=10.2
z=lambda x:HE+(HR-HE)*math.cos(x/W*PI/2)**1.0*1.0 if 0 else HE+(HR-HE)*(1-(abs(x)/W)**2.0)
# yan duvarlar (üst bantta camlı şerit)
for s in(1,-1):
    a,b=((W,L0),(W,L1)) if s>0 else((-W,L1),(-W,L0));AC=[(2+i*5.6,3.6,6.4+i*5.6,5.0) for i in range(4)];P=B.duvar(a,b,0,HE,'dis','ic',.18,AC,'ic');[B.pencere(P,q[0],q[1],q[2],q[3],3,1,'celik',.08) for q in AC]
    B.kk((.10,26,.9),(s*(W+.03),0,.45),'beton','xXyYZ')
# tonoz çatı: dış ve iç kabuk + ışıklık bandı
xs=np.linspace(-W-.5,W+.5,19);zz=[z(min(W,abs(x)))-(.0 if abs(x)<=W else .25) for x in xs]
for i in range(18):
    if i in(5,12):
        for k in range(5): y0=L0+.0+k*5.2;B.camd([(xs[i],y0+.1,zz[i]+.02),(xs[i+1],y0+.1,zz[i+1]+.02),(xs[i+1],y0+5.1,zz[i+1]+.02),(xs[i],y0+5.1,zz[i]+.02)]);[D.append(boru([(xs[i],y,zz[i]),(xs[i+1],y,zz[i+1])],.05,'celik',4)) for y in((y0,) if k<4 else (y0,y0+5.2))]
        continue
    B.yz([(xs[i],L0-.4,zz[i]),(xs[i+1],L0-.4,zz[i+1]),(xs[i+1],L1+.3,zz[i+1]),(xs[i],L1+.3,zz[i])],'dis',4.);B.yz([(xs[i],L1+.3,zz[i]-.12),(xs[i+1],L1+.3,zz[i+1]-.12),(xs[i+1],L0-.4,zz[i+1]-.12),(xs[i],L0-.4,zz[i]-.12)],'ic',4.)
for y,s in((L0-.4,-1),(L1+.3,1)): D.append(boru([(x,y,q-.06) for x,q in zip(xs,zz)],1,'mavi',profil=[(-.04,-.16),(.04,-.16),(.04,.12),(-.04,.12)],yukari=(0,0,1)))
# arka duvar kemerli
def alin(y,mat,ters,x0=-W,x1=W,z0=0.,ac=()):
    X=sorted({*np.linspace(x0,x1,15),*[a for q in ac for a in(q[0],q[2])]})
    for a,b in zip(X,X[1:]):
        m=(a+b)/2;alt=max([z0]+[q[3] for q in ac if q[0]<m<q[2]]);Q=[(a,y,alt),(b,y,alt),(b,y,z(b)-.1),(a,y,z(a)-.1)];B.yz(Q if not ters else [Q[1],Q[0],Q[3],Q[2]],mat)
alin(L1,'dis',True,ac=[(9.5,0,10.5,2.2)]);alin(L1-.18,'ic',False,ac=[(9.5,0,10.5,2.2)])
# ön: üst alınlık (7.0 üstü) + sürgülü kapı panelleri iki yana açık
for a,b in((-W,-11.6),(11.6,W)): 
    for y,m,t in((L0,'dis',False),(L0+.18,'ic',True)): Q=[(a,y,0),(b,y,0),(b,y,z(b)-.1),(a,y,z(a)-.1)];B.yz(Q if not t else [Q[1],Q[0],Q[3],Q[2]],m)
    x=b if a<0 else a;B.yz([(x,L0+.18,0),(x,L0,0),(x,L0,z(x)-.1),(x,L0+.18,z(x)-.1)][::(1 if a>0 else -1)],'ic')
X=np.linspace(-11.6,11.6,11)
for a,b in zip(X,X[1:]):
    for y,m,t in((L0,'dis',False),(L0+.18,'ic',True)): Q=[(a,y,6.6),(b,y,6.6),(b,y,z(b)-.1),(a,y,z(a)-.1)];B.yz(Q if not t else [Q[1],Q[0],Q[3],Q[2]],m)
    B.yz([(a,L0+.18,6.6),(b,L0+.18,6.6),(b,L0,6.6),(a,L0,6.6)],'ic')
for s in(-1,1):
    for k in range(2):
        x=s*(9.45-k*.35);yy=L0-.18-k*.22;B.kk((3.9,.10,6.5),(x+s*.0,yy,3.32),'kap')
        for zq in(.08,6.55): D.append(kut((3.9,.14,.12),(x,yy,zq),'celik',.006))
        for xq in(-1.93,1.93): D.append(kut((.10,.14,6.5),(x+xq,yy,3.32),'celik',.006))
        D+=[boru([(x-1.85,yy-.07,.2),(x+1.85,yy-.07,3.2)],.03,'celik',5),kut((.05,.06,.6),(x-s*1.75,yy-.09,1.2),'sari',.01)]
D+=[kut((27.4,.62,.10),(0,L0-.28,6.75),'celik',.01),kut((27.4,.05,.05),(0,L0-.18,.025),'celik',0),kut((27.4,.05,.05),(0,L0-.40,.025),'celik',0)]
B.zemin(-W+.18,L0,W-.18,L1-.18,.03,'zemin')
B.kk((2*W,.12,.03),(0,L0+.0-.06,.015),'beton','yZ')
# çelik makaslar (kafes)
for y in np.linspace(L0+.6,L1-.6,6):
    N=14;XS=np.linspace(-W+.35,W-.35,N+1);U=[(x,y,z(x)-.22) for x in XS];A=[(x,y,z(x)-.95-.15*(1-abs(x)/W)) for x in XS]
    D+=[boru(U,1,'celik',profil=[(-.07,-.05),(.07,-.05),(.07,.05),(-.07,.05)],yukari=(0,0,1)),boru(A,1,'celik',profil=[(-.06,-.045),(.06,-.045),(.06,.045),(-.06,.045)],yukari=(0,0,1))]+[boru([U[i],A[i+1]] if i%2 else [A[i],U[i+1]],.035,'celik',4) for i in range(N)]+[kut((.30,.24,z(W-.35)-.3),(q*(W-.36),y,(z(W-.35)-.3)/2),'celik',0) for q in(-1,1)]
for x in(-9.3,-4.7,0,4.7,9.3): D.append(kut((.07,25,.14),(x,0,z(x)-.17),'celik',0))
for x in(-7.5,0,7.5):
    for y in(-8,-2.5,3,8.5): D+=[torna([(.05,.30),(.12,.22),(.34,0),(.32,0),(.10,.20)],'beyaz',14,(x,y,z(x)-1.75)),sil(.28,.02,(x,y,z(x)-1.74),'led',14),sil(.010,.6,(x,y,z(x)-1.15),'siyah',4)]
# zemin çizgileri: taksi hattı + kanat sınırları
D+=[kut((.16,24,.006),(0,-.6,.034),'sari',0)]+[kut((.12,22,.006),(q*10.5,.3,.034),'kirm',0) for q in(-1,1)]+[kut((21,.12,.006),(0,11.3,.034),'kirm',0)]
# donanım: takım dolapları, tezgâh, bakım platformu, yangın dolabı, variller, GPU arabası, takoz, sandık
rg=np.random.default_rng(5)
for i in range(3): D+=[kut((.55,1.3,1.0),(-W+.75,-6+i*1.6,.55),'kirm',.02)]+[kut((.02,1.2,.13),(-W+1.03,-6+i*1.6,.22+j*.2),'kirm',.008) for j in range(4)]+[kut((.03,.8,.02),(-W+1.045,-6+i*1.6,.27+j*.2),'krom',0) for j in range(4)]
D+=[kut((.8,5.,.07),(W-.95,-2,.95),'ahs',.01)]+[kut((.08,.08,.9),(W-.95+a*.3,-2+b*2.3,.48),'celik',0) for a in(-1,1) for b in(-1,0,1)]+[kut((.35+.2*rg.random(),.35,.2+.2*rg.random()),(W-.95,-4+k*.9,1.12),('kirm','mavi','siyah','beyaz','ahs')[k],.02) for k in range(5)]
def plat(x,y):
    for a in(-1,1):
        for b in(-1,1): D.append(boru([(x+a*.7,y+b*1.0,.15),(x+a*.6,y+b*.8,2.4)],.03,'sari',7));D.append(sil(.09,.06,(x+a*.7,y+b*1.0,.10),'siyah',12,'x'))
    D.append(kut((1.4,1.9,.06),(x,y,2.42),'celik',.006));D.extend(korkuluk([(x-.68,y-.93,2.45),(x-.68,y+.93,2.45),(x+.68,y+.93,2.45),(x+.68,y-.93,2.45)],1.05,'sari',.95,.02,(.5,)))
    D.extend(merdiven((x,y-2.6,.1),(x,y-.95,2.42),.8,9,'celik','sari',.03,.22));D.extend(korkuluk([(x+q*.42,y-2.5,.2),(x+q*.42,y-.95,2.42)],.95,'sari',1.0,.018,(.5,))) if 0 else [D.append(boru([(x+q*.42,y-2.5,.15),(x+q*.42,y-2.5,1.1),(x+q*.42,y-.95,3.4)],.02,'sari',6)) for q in(-1,1)]
plat(-7.2,6.8)
D+=[kut((1.3,2.2,.9),(8.4,7.5,.75),'sari',.06,seg=2),kut((1.1,.7,.5),(8.4,7.0,1.42),'sari',.05,seg=2),kut((.9,.02,.4),(8.4,6.39,.9),'siyah',.0)]+[sil(.26,.18,(8.4+a*.62,7.5+b*.7,.29),'lastik',16,'x') for a in(-1,1) for b in(-1,1)]+[boru([(8.4,6.4,.45),(8.4,5.5,.2)],.03,'celik',6)]
for x,y,m in((-W+1,3.,'mavi'),(-W+1,3.8,'mavi'),(-W+1.75,3.4,'kirm')): D.append(torna([(0,0),(.29,0),(.30,.29),(.29,.31),(.29,.58),(.30,.60),(.29,.88),(0,.88)],m,16,(x,y,.03)))
for x,y,h in((11.8,9.2,1.),(11.6,10.6,1.2),(12.6,8.0,.8)): D.append(kut((1.2,1.1,h),(x,y,h/2+.03),'ahs',.02))
D+=[kut((.25,.8,.9),(W-.32,4.2,1.35),'kirm',.02),sil(.10,.55,(W-.5,5.1,.32),'kirm',14),sil(.10,.55,(-W+.5,9.,.32),'kirm',14),kut((.95,.05,2.15),(-10,L1-.10,1.09) if 0 else (10,L1-.10,1.09),'mavi',.01)]
D+=[kut((1.8,.08,1.0),(q*0+12.6,L0-.05,7.0),'beyaz',0) for q in()]
B.bitir(40000,dilim=5.,grup=2,pahr=.012,yakin=[((20,6),(0,-13,4.),13),((6,3),(-3,-4,3.),8.5),((210,25),(0,5,5),16)])
