import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from bina import *
from bina import silindir,disk
yeni();mal()
k_ahsap('beyaz',(.42,.30,.19),2.4,.15,dik=False,boya_=(.74,.74,.70),yip=.55);k_ahsap('kirm',(.40,.27,.17),2.4,.15,dik=False,boya_=(.52,.05,.035),yip=.45);k_ahsap('dos',(.42,.31,.20),2.4,.14,yatay=True,pur=.8)
M('ahs','ahsap',(.40,.28,.17),pur=.75,kir=.4);M('bah','boya',(.73,.73,.69),pur=.55,kir=.4,esk=.5,altrenk=(.40,.29,.18));M('kah','boya',(.52,.05,.035),pur=.5,kir=.3,esk=.4,altrenk=(.40,.28,.18));M('simit','plastik',(.75,.16,.03),pur=.45);M('ip','kumas',(.7,.68,.6),ip=400);M('sari','plastik',(.80,.60,.03),pur=.4);M('kum','kumas',(.62,.10,.05),ip=500);M('sac','boya',(.52,.05,.035),pur=.4,kir=.4)
M('yesilh','boya',(.02,.35,.12),pur=.4);B=Bina('cankurtaran_kulesi');D=B.D;zf=2.3;W=1.25;Y0,Y1=-.55,1.75;H=2.35
# ayaklar + çapraz
for x in(-1.35,1.35):
    for y in(-1.55,1.65): D.append(boru([(x*1.12,y*1.08,0),(x,y,zf-.10)],1,'ahs',profil=[(-.08,-.08),(.08,-.08),(.08,.08),(-.08,.08)],yukari=(0,1,0)))
    D+=[boru([(x*1.09,-1.62,.35),(x*1.02,1.68,zf-.35)],1,'ahs',profil=[(-.05,-.025),(.05,-.025),(.05,.025),(-.05,.025)],yukari=(1,0,0)),boru([(x*1.05,1.72,.35),(x*1.05,-1.60,zf-.35)],1,'ahs',profil=[(-.05,-.025),(.05,-.025),(.05,.025),(-.05,.025)],yukari=(1,0,0))]
D+=[boru([(-1.5,1.76,.35),(1.4,1.70,zf-.35)],1,'ahs',profil=[(-.05,-.025),(.05,-.025),(.05,.025),(-.05,.025)],yukari=(0,1,0)),boru([(1.5,1.79,.35),(-1.4,1.73,zf-.35)],1,'ahs',profil=[(-.05,-.025),(.05,-.025),(.05,.025),(-.05,.025)],yukari=(0,1,0))]
for y in(-1.75,-.6,.6,1.75): D.append(kut((3.3,.08,.18),(0,y,zf-.14),'ahs',.008))
B.kk((3.4,3.9,.05),(0,-.05,zf-.025),'dos')
# kabin: ön ve yan açıklıklar
F=B.duvar((-W,Y0),(W,Y0),zf,zf+H,'beyaz','beyaz',.09,[(.12,zf,.95,zf+2.0),(1.12,zf+.95,2.38,zf+2.0)],'beyaz',uc=(1,1))
Pr=B.duvar((W,Y0),(W,Y1),zf,zf+H,'beyaz','beyaz',.09,[(.35,zf+.95,1.95,zf+2.0)],'beyaz',uc=(1,1));Pl=B.duvar((-W,Y1),(-W,Y0),zf,zf+H,'beyaz','beyaz',.09,[(.35,zf+.95,1.95,zf+2.0)],'beyaz',uc=(1,1));Pb=B.duvar((W,Y1),(-W,Y1),zf,zf+H,'beyaz','beyaz',.09,[(.6,zf+1.2,1.9,zf+1.95)],'beyaz',uc=(1,1))
B.pencere(F,1.12,zf+.95,2.38,zf+2.0,2,1,'kah',.045,.05);B.pencere(Pr,.35,zf+.95,1.95,zf+2.0,2,1,'kah',.045,.05);B.pencere(Pl,.35,zf+.95,1.95,zf+2.0,2,1,'kah',.045,.05);B.pencere(Pb,.6,zf+1.2,1.9,zf+1.95,2,1,'kah',.045,.05)
for x in(-W,W):
    for y in(Y0,Y1): D.append(kut((.12,.12,H),(x,y,zf+H/2),'kah',.01))
D+=[koy(birles([kut((.80,.045,1.95),(.40,0,.99),'kah',.006),kut((.56,.05,.6),(.40,0,1.45),'bah',.006),sil(.02,.08,(.72,-.05,.98),'krom',8,'y')]),(-W+.14,Y0+.05,zf),(0,0,115))]
# açık kepenkler (yanlar)
for q in(-1,1): D.append(koy(kut((.03,1.65,.60),(0,0,.30),'kah',.008),(q*(W+.05),.60,zf+2.04),(0,q*96,0)))
# çatı: kırma, saçaklı
ov=.45;zt=zf+H;A=[(-W-ov,Y0-ov-.35),(W+ov,Y0-ov-.35),(W+ov,Y1+ov),(-W-ov,Y1+ov)];ym=(Y0+Y1)/2-.18;R0,R1=(0,ym-.35,zt+.85),(0,ym+.35,zt+.85);zq=zt-.02
a=[(*p,zq) for p in A]
B.yz([a[0],a[1],R0,R0],'kirm');B.yz([a[1],a[2],R1,R0],'kirm');B.yz([a[2],a[3],R1,R1],'kirm');B.yz([a[3],a[0],R0,R1],'kirm');B.yz([a[3],a[2],a[1],a[0]],'beyaz')
for i in range(4): p,q_=np.array(a[i]),np.array(a[(i+1)%4]);D.append(boru([p,q_],1,'bah',profil=[(-.03,-.09),(.03,-.09),(.03,.05),(-.03,.05)],yukari=(0,0,1)))
for p,r_ in((a[0],R0),(a[1],R0),(a[2],R1),(a[3],R1),(R0,R1)): D.append(boru([p,r_],1,'kah',profil=[(-.06,-.02),(.06,-.02),(.05,.03),(-.05,.03)],yukari=(0,0,1)))
# teras korkuluğu, merdiven (rampa+basamak), flama direği
K=[(-1.62,-1.92),(-1.62,1.80)];kp=lambda P,**k:korkuluk(P,1.0,'bah',.95,.035,(.35,.68),4)
D+=kp([(-1.62,1.82,zf),(-1.62,-1.92,zf),(-.62,-1.92,zf)]);D+=kp([(.62,-1.92,zf),(1.62,-1.92,zf),(1.62,1.82,zf)])
D+=merdiven((0,-4.2,.0),(0,-2.05,zf-.02),1.05,10,'ahs','bah',.045,.27);D+=[boru([(q*.55,-4.2,.95),(q*.55,-2.0,zf+.98)],.03,'bah',6) for q in(-1,1)]+[boru([(q*.55,y,.05+(y+4.2)*1.06),(q*.55,y,.95+(y+4.2)*.93+.02)],.028,'bah',5) for q in(-1,1) for y in(-4.1,-3.1)]
D+=[boru([(1.45,1.9,zf),(1.45,1.9,zt+2.6)],.03,'bah',7),yuzey([[(1.45+t*1.0,1.9+.09*math.sin(t*7),zt+2.5-.06*t),(1.45+t*1.0,1.9+.09*math.sin(t*7+.5),zt+1.95-.02*t)] for t in np.linspace(0,1,9)],'kum',.008)]
# donanım: simit, kurtarma tahtası, şamandıra, dürbün, megafon, sandık, sandalye
D+=[simit((-1.70,-.9,zf+.62),.30),torna([(.19,-.02),(.21,-.02),(.21,.02),(.19,.02)],'ip',12,(-1.70,-.9,zf+.62),(0,90,0),alt=False,ust=False)]
sb=loft([[(x*w,y,z) for x,z in((-1,.0),(-.6,-.05),(.6,-.05),(1,0),(.7,.045),(-.7,.045))] for y,w in((-1.45,.03),(-1.3,.17),(-.8,.28),(0,.31),(.8,.27),(1.25,.17),(1.4,.04))],'sari',aci=60);koy(sb,(0,0,0),(76,0,0));koy(sb,(0,0,0),(0,0,90));koy(sb,(1.86,.6,1.62));D.append(sb);D+=[kut((.30,.05,.06),(1.78,y,1.0),'ahs',.005) for y in(.2,1.0)]
D+=[loft([[(x*r_,y,z*r_) for x,z in((-1,-.6),(1,-.6),(1.2,0),(1,.6),(-1,.6),(-1.2,0))] for y,r_ in((-.42,.04),(-.36,.085),(.36,.085),(.42,.04))],'simit',aci=60)];koy(D[-1],(0,0,0),(90,0,0));koy(D[-1],(-W-.13,1.35,zf+.75))
D+=[kut((.9,.42,.40),(.55,Y1-.35,zf+.20),'kah',.015),kut((.94,.46,.05),(.55,Y1-.35,zf+.42),'bah',.01),kut((1.2,.34,.04),(.55,Y0+.30,zf+.92),'ahs',.006),kut((.18,.14,.07),(.4,Y0+.28,zf+.98),'siyah',.02),torna([(.03,0),(.035,.12),(.10,.24),(.09,.24)],'bah',14,(.85,Y0+.3,zf+.95),alt=False),koltuk((.5,.45,zf),'kum',g=.46,h=.44,bas=False),kut((.40,.10,.28),(-.95,Y1-.16,zf+1.35),'bah',.01),kut((.05,.11,.16),(-.95,Y1-.17,zf+1.35),'yesilh',.0),kut((.16,.11,.05),(-.95,Y1-.17,zf+1.35),'yesilh',.0)]
B.bitir(40000,dilim=2.5,pahr=.006,yakin=[((28,10),(0,-1,3.5),2.6),((215,15),(0,.6,3.4),2.8)])
