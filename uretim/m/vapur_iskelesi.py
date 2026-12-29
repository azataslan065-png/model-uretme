import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from bina import *
from bina import silindir,disk
yeni();mal()
k_ahsap('lamb',(.40,.28,.17),2.4,.12,dik=False,boya_=(.66,.60,.46),yip=.35);k_ahsap('ici',(.42,.30,.18),2.4,.12,dik=True,boya_=(.70,.68,.60),yip=.2);k_ahsap('dos',(.30,.22,.14),2.4,.16,yatay=True,pur=.85);k_kiremit('kir');k_beton('beton',(.38,.37,.34),yatay=True)
M('soz','boya',(.045,.19,.15),pur=.45,kir=.4,esk=.4,altrenk=(.38,.27,.17));M('kaz','ahsap',(.17,.12,.08),pur=.85,kir=.8);M('ahs','ahsap',(.33,.19,.09),pur=.5,kir=.3);M('demir','boya',(.03,.035,.04),pur=.5,kir=.4);M('amp','isik',(.95,.8,.5),isik=(1.,.75,.35));M('simit','plastik',(.75,.18,.03),pur=.5);M('ip','kumas',(.5,.43,.30),ip=300);M('beyaz','boya',(.72,.70,.64),pur=.45,kir=.3,esk=.3);M('pano','boya',(.03,.12,.28),pur=.35,kir=.2)
B=Bina('vapur_iskelesi');D=B.D;zd=1.6;W=9.;Y0,Y1=-3.6,3.6;H=4.0
# platform + kazıklar (deniz tarafı +y; ön = −y kara tarafı)
B.kk((26,15,.16),(0,1.5,zd-.08),'dos')
for x in np.arange(-12,12.1,3): 
    for y in(-5.4,-1.8,1.8,5.4,8.4): D.append(sil(.17,zd-.15,(x,y,(zd-.15)/2),'kaz',10,kapak=False))
    D.append(kut((.22,14.6,.24),(x,1.5,zd-.28),'kaz',0))
for x in np.arange(-12,12.1,3): D+=[sil(.16,3.1,(x,9.15,1.55),'kaz',10),torna([(.0,3.18),(.12,3.16),(.18,3.10),(.18,3.02)],'demir',10,(x,9.15,0),alt=False)]
for z in(.75,1.35): D.append(kut((25.6,.14,.20),(0,9.02,z),'kaz',.02))
for x in(-10.5,-4.5,4.5,10.5): D+=[torna([(.16,0),(.13,.06),(.11,.24),(.17,.30),(.17,.36),(0,.38)],'demir',14,(x,8.5,zd)),]
for x in(-7.5,0,7.5): D.append(torna([(.22,-.12),(.42,-.14),(.46,0),(.42,.14),(.22,.12)],'lastik',14,(x,9.32,1.0),(90,0,0),aci=70))
# rampa/basamak kara tarafı
B.yz([(-2.2,-9.2,.02),(2.2,-9.2,.02),(2.2,-6,zd),(-2.2,-6,zd)],'dos');B.yz([(-2.2,-6,zd-.15),(2.2,-6,zd-.15),(2.2,-9.1,0),(-2.2,-9.1,0)],'dos')
for q in(-1,1): D+=korkuluk([(q*2.15,-9.1,.02),(q*2.15,-6,zd),(q*12.9,-6,zd)],1.0,'soz',1.8,.035,(.35,.68),5);D+=korkuluk([(q*12.9,-6,zd),(q*12.9,8.7,zd)],1.0,'soz',2.1,.035,(.35,.68),5);B.yz([(q*2.2,-9.2,0),(q*2.2,-6,0),(q*2.2,-6,zd),(q*2.2,-9.2,.02)][::q],'dos')
# bina: kemerli pencereler, orta giriş; zemin
def kemer(P,u0,z0,u1,zs,mat='soz',nx=2,kapi=False): # pencere üst kemer dolgusu ve doğrama
    um=(u0+u1)/2;R=(u1-u0)/2;K=[(um+math.cos(a)*R,zs+math.sin(a)*R*.62) for a in np.linspace(0,PI,11)]
    for (a,b),(c,d) in zip(K,K[1:]): B.camd([P(c,.10,zs),P(a,.10,zs),P(a,.10,b),P(c,.10,d)]) if 0 else 0
    D.append(boru([P(a,.02,b) for a,b in K],1,mat,profil=[(-.05,-.06),(.05,-.06),(.05,.06),(-.05,.06)],yukari=(0,0,1)) if 0 else boru([P(a,.03,b) for a,b in K],.05,mat,5))
    zt=zs+R*.62+.0
    # köşe dolguları (dış/iç)
    for (a,b),(c,d) in zip(K,K[1:]): B.yz([P(c,.0,d),P(a,.0,b),P(a,.0,zt+.001),P(c,.0,zt+.001)],'lamb');B.yz([P(a,.18,b),P(c,.18,d),P(c,.18,zt+.001),P(a,.18,zt+.001)],'ici');B.yz([P(a,.0,b),P(c,.0,d),P(c,.18,d),P(a,.18,b)],'lamb')
    for i in range(1,nx): u=u0+(u1-u0)*i/nx;B.dogr(P(u,.09,z0),P(u,.09,zs+R*.62*math.sqrt(max(0,1-((u-um)/R)**2))),mat,.05,.05)
    B.dogr(P(u0,.09,zs),P(u1,.09,zs),mat,.06,.06)
    if not kapi:
        B.dogr(P(u0,.09,z0+.03),P(u1,.09,z0+.03),mat,.06,.06);B.dogr(P(u0-.08,-.04,z0-.05),P(u1+.08,-.04,z0-.05),mat,.16,.08);B.dogr(P(u0,.09,(z0+zs)/2),P(u1,.09,(z0+zs)/2),mat,.035,.035);B.camd([P(u0,.09,z0),P(u1,.09,z0),P(u1,.09,zs),P(u0,.09,zs)])
        [B.camd([P(c,.09,zs),P(a,.09,zs),P(a,.09,b),P(c,.09,d)]) for (a,b),(c,d) in zip(K,K[1:])]
    for u in(u0-.07,u1+.07): B.dogr(P(u,-.02,z0),P(u,-.02,zs),mat,.12,.05)
    return zt
def cephe(a,b,PN,KP,uc):
    ac=[];
    for u0,u1 in PN: ac.append((u0,zd+.95,u1,zd+2.35+(u1-u0)/2*.62))
    for u0,u1 in KP: ac.append((u0,zd,u1,zd+2.35+(u1-u0)/2*.62))
    P=B.duvar(a,b,zd,zd+H,'lamb','ici',.18,ac,uc=uc)
    for u0,u1 in PN: kemer(P,u0,zd+.95,u1,zd+2.35)
    for u0,u1 in KP: kemer(P,u0,zd,u1,zd+2.35,nx=1,kapi=True)
    return P
cephe((-W,Y0),(W,Y0),[(1.0,2.5),(3.4,4.9),(13.1,14.6),(15.5,17.0)],[(5.9,7.5),(8.1,9.9),(10.5,12.1)],(1,1))
cephe((W,Y1),(-W,Y1),[(1.0,2.5),(3.4,4.9),(13.1,14.6),(15.5,17.0)],[(5.9,7.5),(8.1,9.9),(10.5,12.1)],(1,1))
cephe((W,Y0),(W,Y1),[(.9,2.4),(2.85,4.35),(4.8,6.3)],[],(1,1));cephe((-W,Y1),(-W,Y0),[(.9,2.4),(2.85,4.35),(4.8,6.3)],[],(1,1))
B.zemin(-W+.18,Y0+.18,W-.18,Y1-.18,zd+.01,'dos');B.tavan(-W+.18,Y0+.18,W-.18,Y1-.18,zd+H-.1,'ici')
for q in(-1,1):
    for y in(Y0,Y1): D.append(kut((.24,.24,H),(q*W,y,zd+H/2),'soz',.02))
for y,s in((Y0,-1),(Y1,1)): D+=[kut((2*W+.2,.10,.22),(0,y+s*.05,zd+H-.12),'soz',.01),kut((W-3.4,.08,.20),(-(W+3.4)/2+.0,y+s*.04,zd+.12),'soz',0),kut((W-3.4,.08,.20),((W+3.4)/2,y+s*.04,zd+.12),'soz',0)]
for q in(-1,1): D+=[kut((.10,2*Y1,.22),(q*(W+.05),0,zd+H-.12),'soz',.01),kut((.08,2*Y1,.20),(q*(W+.04),0,zd+.12),'soz',0)]
# geniş saçaklı kırma çatı + eliböğründe payandalar + ahşap dantel
ov=1.35;ze=zd+H+.02;zr=ze+2.35;a=[(-W-ov,Y0-ov,ze-.28),(W+ov,Y0-ov,ze-.28),(W+ov,Y1+ov,ze-.28),(-W-ov,Y1+ov,ze-.28)];R0,R1=(-W+2.6,0,zr),(W-2.6,0,zr)
for Q in([a[0],a[1],R1,R0],[a[1],a[2],R1,R1],[a[2],a[3],R0,R1],[a[3],a[0],R0,R0]): B.yz(Q,'kir',2.)
B.yz([a[3],a[2],a[1],a[0]],'ici',2.2)
for i in range(4):
    p,q=np.array(a[i]),np.array(a[(i+1)%4]);D.append(boru([p,q],1,'soz',profil=[(-.04,-.14),(.04,-.14),(.04,.06),(-.04,.06)],yukari=(0,0,1)));L=np.linalg.norm(q-p);n=int(L/.30);d=(q-p)/n
    bm=bmesh.new()
    for k in range(n): u=p+d*k;bm.faces.new([bm.verts.new(tuple(x)) for x in(u-[0,0,.13],u+d-[0,0,.13],u+d*.78-[0,0,.22],u+d*.5-[0,0,.30],u+d*.22-[0,0,.22])][::-1])
    o=ur._ob(bm,'soz',duz=True);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.03;m.offset=0;uygula(o);D.append(o)
for p,r_ in((a[0],R0),(a[1],R1),(a[2],R1),(a[3],R0),(R0,R1)): D.append(boru([np.array(p)+[0,0,.03],np.array(r_)+[0,0,.05]],.11,'kaz' if 0 else 'mahya',7))
M('mahya','boya',(.44,.15,.08),pur=.85,kir=.4)
for y,s in((Y0,-1),(Y1,1)):
    for x in(-W+.4,-5.5+.0,-3.4,3.4,5.5,W-.4): D.append(boru(egri([(x,y+s*.05,zd+2.55),(x,y+s*.35,zd+3.0),(x,y+s*1.05,zd+H-.32)],3),1,'soz',profil=[(-.05,-.05),(.05,-.05),(.05,.05),(-.05,.05)],yukari=(1,0,0)))
# orta kule (saat kulesi değil: feneri olan küçük cihannüma)
zz=zr-.75;D+=[kut((2.0,2.0,1.6),(0,0,zz+.8),'beyaz',.02)];D+=[kut((.70,.06,.85),(0,s*1.0,zz+.95),'camk',.01) for s in(-1,1)]+[kut((.06,.70,.85),(s*1.0,0,zz+.95),'camk',.01) for s in(-1,1)]+[kut((2.2,2.2,.10),(0,0,zz+1.62),'soz',.02)]
b=[(q*1.45,w*1.45,zz+1.66) for q,w in((-1,-1),(1,-1),(1,1),(-1,1))];tp=(0,0,zz+2.75)
for i in range(4): B.yz([b[i],b[(i+1)%4],tp,tp],'kir')
B.yz(b[::-1],'ici');D+=[torna([(.10,0),(.14,.10),(.06,.20),(.10,.32),(.02,.70),(0,.72)],'demir',12,(0,0,zz+2.70))]
# iç: bilet gişesi, turnike, banklar, fener; dış: lambalar, simit, bank, pano, tekne halatı
D+=[kut((2.4,1.8,1.05),(-6.6,1.9,zd+.53),'ahs',.02),kut((2.6,2.0,.06),(-6.6,1.9,zd+1.08),'soz',.01),kut((2.4,1.8,.35),(-6.6,1.9,zd+2.45),'ahs',.02)]+[kut((.08,.08,1.2),(-6.6+q*1.16,1.9+w*.86,zd+1.68),'ahs',0) for q in(-1,1) for w in(-1,1)];B.camd([(-7.7,1.02,zd+1.1),(-5.5,1.02,zd+1.1),(-5.5,1.02,zd+2.28),(-7.7,1.02,zd+2.28)]);B.camd([(-5.42,1.05,zd+1.1),(-5.42,2.75,zd+1.1),(-5.42,2.75,zd+2.28),(-5.42,1.05,zd+2.28)])
for x in(-1.5,-.3,.9): D+=[kut((.22,.9,.95),(x,1.4,zd+.48),'demir',.03)]+[boru([(x+.11,1.4,zd+.85),(x+.11+math.cos(t)*.42*0+.38,1.4+math.cos(t)*.30,zd+.85+math.sin(t)*.30-.12)],.018,'krom',6) for t in(PI/2,PI*7/6,PI*11/6)]
def bank(p,yon=0,u=1.9): L=[kut((u,.07,.04),(0,-.18+i*.12,.44),'ahs',.005) for i in range(4)]+[kut((u,.03,.09),(0,.24+.03*i,.60+i*.14),'ahs',.005,rot=(-12,0,0)) for i in range(3)]+[boru(egri([(x,-.20,0),(x,-.16,.40),(x,.18,.42),(x,.30,.92)],3),.022,'demir',5) for x in(-u/2+.2,u/2-.2)]+[boru([(x,.18,.42),(x,.26,0)],.022,'demir',5) for x in(-u/2+.2,u/2-.2)];return koy(birles(L),p,(0,0,yon))
for y in(-2.4,-.9,.6): D+=[bank((5.2,y,zd)),bank((7.4,y,zd))]
D+=[bank((x,-4.5,zd)) for x in(-7,-4.4,4.4,7)]+[bank((x,5.0,zd),180) for x in(-7,-4.4,4.4,7)]
for x in(-6,-2,2,6): D+=[sil(.008,.7,(x,0,zd+H-.45),'demir',4),torna([(.03,.16),(.20,0),(.18,0),(.02,.14)],'soz',14,(x,0,zd+H-.95)),kure(.07,(x,0,zd+H-.93),'amp',8)]
for x,y in((-12.6,-5.6),(12.6,-5.6),(-12.6,8.4),(12.6,8.4)): D+=[torna([(.14,0),(.12,.35),(.06,.42),(.045,2.9),(.06,3.0)],'demir',10,(x,y,zd)),torna([(.06,3.0),(.10,3.05),(.16,3.35),(.19,3.40),(.05,3.60),(.02,3.70),(0,3.70)],'demir',8,(x,y,zd)),kure(.10,(x,y,zd+3.2),'amp',10,(1,1,1.3))]
D+=[simit((q*(W-.05-1.3),Y1+.09,zd+1.2),.32,'y') for q in(-1,1)]+[kut((1.6,.08,1.0),(-12.0+.0,-5.0,zd+1.55),'pano',.01),kut((1.7,.10,.06),(-12.0,-5.0,zd+2.08),'soz',.01)]+[kut((.07,.07,2.1),(-12+q*.8,-5.0,zd+1.05),'soz',.0) for q in(-1,1)]+[torna([(.16,0),(.40,0),(.40,.12),(.16,.12)],'ip',16,(x,7.9,zd)) for x in(-9.6,5.4)]
D+=[kut((3.2,.08,.62),(0,Y0-.06,zd+3.62) if 0 else (0,Y0-ov+.02,ze-.28+.10),'pano',.01)] if 0 else []
B.bitir(40000,dilim=4.,grup=2,pahr=.008,yakin=[((22,8),(0,-3.6,4.),7.),((8,4),(1.5,-2.,3.),3.4),((205,18),(2,4,3.6),9.)])
