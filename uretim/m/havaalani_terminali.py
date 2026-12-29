import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from bina import *
from bina import silindir,disk
yeni();mal()
k_beton('beton',(.62,.61,.58),3.,panel=(1.5,1.5));k_siva('ic',(.70,.70,.68));k_karo('zem',(.46,.46,.45),2.4,.60,pur=.15);k_sac('cati',(.60,.63,.65),2.,.40,kir=.12,kesit='trapez');k_karo('tavan',(.72,.72,.70),2.4,.60,(.35,.35,.35),True,.8,.004);k_ahsap('ahsap',(.42,.27,.14),2.4,.12,pur=.45);k_karo('koyu',(.11,.13,.15),2.4,.60,(.03,.03,.04),False,.35,.004)
M('gri','boya',(.30,.32,.34),pur=.4,kir=.15);M('bey','boya',(.75,.76,.76),pur=.3,kir=.12);M('mavi','boya',(.03,.17,.36),pur=.35,kir=.1);M('sari','boya',(.80,.52,.02),pur=.35);M('led','isik',(.9,.93,1.),isik=(.9,.93,1.));M('oturak','deri',(.05,.055,.065),pur=.5);M('bant','kaucuk',(.03,.03,.032));M('yesil','ahsap',(.05,.18,.04),pur=.7);MATS['yesil']['tur']='plastik'
def tb(P,N,q): x,z=P[:,0],P[:,2];s=np.floor(z/.10);k=((z/.10)%1>.30)&((z/.10)%1<.72)&(rnd2(np.floor(x/.05),s)>.35)&(((x/.62)%1)>.10);q['c']=np.where(k[:,None],np.where((((x/3.1)%1)>.72)[:,None],np.array([.15,.6,.2]),np.array([.75,.50,.06])),np.array([.008,.01,.014]));return q
M('tabela','isik',(.01,.01,.015),isik=(.0,.0,.0),fn=tb)
B=Bina('havaalani_terminali');D=B.D;B.b=2.6;W=22.;Y0,Y1=-9.,9.;zf=lambda y:6.6+1.9*math.sin((y+12)/24*PI)   # dalga çatı
H0=zf(Y0)
# yan duvarlar (beton) – üst kenar çatı eğrisini izler
def yandv(x,s):
    ys=np.linspace(Y0,Y1,8)
    for a,b in zip(ys,ys[1:]):
        for xx,m,t in((x,'beton',s>0),(x-s*.3,'ic',s<0)): Q=[(xx,a,0),(xx,b,0),(xx,b,zf(b)-.05),(xx,a,zf(a)-.05)];B.yz(Q if t else [Q[1],Q[0],Q[3],Q[2]],m)
    B.yz([(x-.3 if s>0 else x,Y0,0),(x if s>0 else x+.3,Y0,0),(x if s>0 else x+.3,Y0,zf(Y0)),(x-.3 if s>0 else x,Y0,zf(Y0))],'beton');B.yz([(x if s>0 else x+.3,Y1,0),(x-.3 if s>0 else x,Y1,0),(x-.3 if s>0 else x,Y1,zf(Y1)),(x if s>0 else x+.3,Y1,zf(Y1))],'beton')
yandv(W,1);yandv(-W,-1)
B.zemin(-W+.3,Y0,W-.3,Y1,.04,'zem')
# cam cepheler: ön ve arka, dikmeler + kayıtlar, ön ortada döner/sürgülü giriş açıklığı
def camcep(y,s,kap):
    global D
    n=22;X=np.linspace(-W+.3,W-.3,n+1);h=zf(y)-.37;Z=[.04,.45,2.75,4.7,h]
    for i,x in enumerate(X): D.append(kut((.07,.18,h),(x,y,h/2),'gri',0))
    for i,(a,b) in enumerate(zip(X,X[1:])):
        k=any(p<=i<q for p,q in kap)
        for j,(z0,z1) in enumerate(zip(Z,Z[1:])):
            if k and j<2: continue
            B.camd([(a,y,z0),(b,y,z0),(b,y,z1),(a,y,z1)][::1 if s<0 else -1])
    for z in Z[:-1]:
        if z>1: D.append(kut((2*W-.6,.10,.07),(0,y,z),'gri',0))
        else:
            for p,q in _bos(kap,n): D.append(kut((X[q]-X[p],.10,.08),((X[q]+X[p])/2,y,z),'gri',0))
    for p,q in kap:
        for i in range(p,q):   # yana kaymış cam kanatlar
            pass
        xm=(X[p]+X[q])/2;D.append(kut((X[q]-X[p],.34,.30),(xm,y,2.90),'gri',.02))
        for sg in(-1,1): xk=xm+sg*((X[q]-X[p])/2-.02+.45*0);B.camd([(xk-sg*.05,y+.12,.06),(xk-sg*.85,y+.12,.06),(xk-sg*.85,y+.12,2.7),(xk-sg*.05,y+.12,2.7)]);D+=[kut((.05,.05,2.66),(xk-sg*t,y+.12,1.38),'gri',0) for t in(.05,.85)]
def _bos(kap,n):
    o=[];s=0
    for p,q in kap: o.append((s,p));s=q
    o.append((s,n));return [(a,b) for a,b in o if b>a]
camcep(Y0+.15,-1,[(5,7),(15,17)]);camcep(Y1-.15,1,[(3,4),(8,9),(13,14),(18,19)])
# çatı: dalgalı kabuk, geniş ön saçak
ys=np.linspace(-13.2,11.,15);zz=[zf(max(-12,min(12,y)))+.12 for y in ys];zz=[z if y>-12 else z for z,y in zip(zz,ys)]
for i in range(14): B.yz([(-W-1.2,ys[i],zz[i]),(W+1.2,ys[i],zz[i]),(W+1.2,ys[i+1],zz[i+1]),(-W-1.2,ys[i+1],zz[i+1])],'cati',3.2);B.yz([(-W-1.2,ys[i+1],zz[i+1]-.45),(W+1.2,ys[i+1],zz[i+1]-.45),(W+1.2,ys[i],zz[i]-.45),(-W-1.2,ys[i],zz[i]-.45)],'ahsap',3.2)
for q in(-1,1): D.append(boru([(q*(W+1.2),y,z-.22) for y,z in zip(ys,zz)],1,'bey',profil=[(-.05,-.26),(.05,-.26),(.05,.26),(-.05,.26)],yukari=(0,0,1)))
for i in(0,-1): D.append(kut((2*W+2.4,.10,.52),(0,ys[i],zz[i]-.22),'bey',.01))
# V kolonlar (ön saçak) + iç kolonlar
for x in np.linspace(-18,18,7):
    for q in(-1,1): D.append(boru([(x,-11.6,0),(x+q*1.6,-11.6,zf(-11.6)-.33)],[.15,.10],'bey',10))
    D.append(sil(.32,.12,(x,-11.6,.06),'gri',14))
for x in np.linspace(-15,15,5):
    D.append(sil(.22,zf(0)-.3,(x,1.,(zf(1)-.3)/2),'bey',14,kapak=False));D+=[boru([(x,1.,zf(1)-2.),(x+a*2.4,1.+b*2.4,zf(1+b*2.4)-.36)],[.09,.06],'bey',7) for a in(-1,1) for b in(-1,1)]
# asma kat gövdesi: arka-orta servis bloğu, tabelalar, check-in, bagaj, koltuk sıraları, güvenlik, bitki, kafe
B.kk((10,3.2,3.0),(-15,6.9-.6,1.54),'koyu','xXyYZ') if 0 else B.kk((8,3.,3.2),(-16.5,3.5,1.64),'koyu','xXyYZ');D+=[kut((1.0,.06,2.15),(-18.6,1.98,1.12),'bey',.01),kut((1.0,.06,2.15),(-14.6,1.98,1.12),'bey',.01),kut((.5,.03,.5),(-18.6,1.97,2.6),'mavi',.01),kut((.5,.03,.5),(-14.6,1.97,2.6),'mavi',.01)]
for i in range(8):  # check-in bankoları
    x=-9.6+i*2.5;D+=[kut((1.35,.65,1.08),(x,2.6,.58),'bey',.03),kut((1.45,.75,.05),(x,2.6,1.14),'gri',.01),kut((1.35,.02,.30),(x,2.27,.62),'mavi',0),kut((.42,.05,.30),(x-.2,2.75,1.34),'siyah',.01),kut((.75,1.2,.35),(x+1.1,2.7,.20),'gri',.02),kut((.62,1.15,.03),(x+1.1,2.7,.39),'bant',0),koltuk((x,3.7,.04),g=.46,h=.46,bas=False,yon=0)]
D+=[kut((21,.9,.32),(-.6,4.8,.30),'gri',.02),kut((21,.7,.03),(-.6,4.8,.48),'bant',0),kut((21.6,.18,2.7),(-.6,5.6,1.40),'bey',.02),kut((19.5,.05,.75),(-.6,2.35,3.55),'tabela',0),kut((19.7,.12,.95),(-.6,2.43,3.55),'siyah',.01)]+[boru([(x,2.43,4.0),(x,2.43,7.6)],.02,'gri',4) for x in(-8,-.6,6.8)]
def sira(x,y,n=5,yon=0):
    L=[kut((n*.62,.08,.06),(0,.05,.36),'krom',.01)]+[kut((.06,.5,.34),(q*(n*.62/2-.35),.05,.18),'krom',.01) for q in(-1,1)]
    for i in range(n): u=(i-(n-1)/2)*.62;L+=[kut((.54,.48,.06),(u,0,.44),'oturak',.02),kut((.54,.06,.52),(u,.26,.72),'oturak',.02,rot=(-14,0,0))]
    for i in range(n+1): u=(i-n/2)*.62;L.append(kut((.04,.36,.03),(u,0,.64),'krom',.006))
    return koy(birles(L),(x,y,.04),(0,0,yon))
for y in(-6.6,-4.6): D+=[sira(x,y,5,180 if y<-6 else 0) for x in(-18.5,-14.5)]
for y in(-5.0,-3.0): D+=[sira(x,y,5,0) for x in(15.5,19)]
for y in(6.7,): D+=[sira(x,y+.6,5,180) for x in(-10,-3,4,10.5)]
D+=[kut((.12,1.0,2.2),(14.0+q*.55,3.2,1.14),'gri',.02) for q in(-1,1)]+[kut((1.22,1.0,.22),(14.0,3.2,2.32),'gri',.02),kut((.9,3.2,.9),(16.2,3.4,.5),'gri',.03),kut((1.0,1.3,.75),(16.2,3.4,1.32),'bey',.04),kut((.7,3.0,.03),(16.2,3.4,.965),'bant',0)]
D+=[kut((4.4,.8,1.1),(18.2,7.0,.6),'ahs2' if 0 else 'mavi',.02),kut((4.6,.95,.06),(18.2,7.0,1.18),'bey',.01),kut((.6,.45,.5),(17.2,7.05,1.46),'krom',.03),kut((1.2,.5,.42),(18.8,7.05,1.42),'camk',.02)]
def saksi(x,y): return [torna([(.24,0),(.34,.55),(.30,.55),(.29,.48),(0,.48)],'bey',14,(x,y,.04),ust=False)]+[boru([(x,y,.5),(x+math.cos(a)*.25,y+math.sin(a)*.25,1.1+.25*(i%3)),(x+math.cos(a)*.62,y+math.sin(a)*.62,1.15+.3*(i%3))],[.02,.055,.006],'yesil',4) for i,a in enumerate(np.arange(12)*2.4)]
for x,y in((-20.5,-7.6),(-6,-7.6),(6,-7.6),(20.5,-7.6),(12,7.2)): D+=saksi(x,y)
for i in range(3): D+=[kut((.55,.42,1.45),(-3.2+i*1.1,-3.2,.77),'bey',.04,seg=2),kut((.40,.03,.34),(-3.2+i*1.1,-3.42,1.2),'camk',.01)]
def valiz(x,y,m,yon=0): L=[kut((.42,.24,.62),(0,0,.40),m,.04,seg=2),boru([(-.12,.10,.7),(-.12,.10,1.0),(.12,.10,1.0),(.12,.10,.7)],.010,'krom',5)]+[sil(.03,.03,(a*.16,b*.08,.05),'siyah',8,'x') for a in(-1,1) for b in(-1,1)];return koy(birles(L),(x,y,.04),(0,0,yon))
D+=[valiz(-16.4,-5.6,'mavi',20),valiz(3.2,1.2,'stop',-15),valiz(3.8,1.1,'sari',10)]
for y in(-6,-2.5,): 
    for x in np.linspace(-18,18,7): D.append(kut((2.4,.16,.05),(x,y,zf(y)-.36),'led',0,rot=(math.degrees(math.atan2(zf(y+.1)-zf(y),.1)),0,0)))
# dış: kaldırım taşı yok; bagaj arabaları, babalar, saçak altı aydınlatma, yangın merdiveni yok
for x in np.linspace(-20,20,11): D.append(sil(.07,.9,(x,-12.6,.45),'krom',10,pah=.01))
def ara(x,y): L=[boru([(q*.28,-.45,.14),(q*.28,.40,.14),(q*.28,.52,.98)],.016,'krom',5) for q in(-1,1)]+[sil(.016,.56,(0,.52,.98),'mavi',6,'x'),kut((.56,.80,.02),(0,-.02,.16),'krom',0),kut((.50,.22,.02),(0,.42,.72),'krom',0)]+[sil(.07,.04,(q*.26,yy,.07),'siyah',10,'x') for q in(-1,1) for yy in(-.36,.38)];return koy(birles(L),(x,y,0))
D+=[ara(-3+i*.02,-10.2+i*.34) for i in range(4)]
B.bitir(40000,dilim=5.,grup=3,pahr=.012,yakin=[((25,9),(-8,-9,3.5),11.),((6,4),(2,-2,2.6),7.),((205,16),(0,6,4),16)])
