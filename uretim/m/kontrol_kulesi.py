import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from bina import *
from bina import silindir,disk
yeni();mal()
k_beton('beton',(.55,.54,.51),3.,panel=(1.5,3.));k_siva('ic',(.66,.66,.63));k_karo('fayans',(.50,.50,.48),2.4,.60);k_beton('cati',(.26,.26,.26),3.,True,pur=.9);k_karo('kapl',(.13,.20,.27),2.4,.60,(.04,.05,.06),False,.35,.005);k_karo('tavan',(.70,.70,.68),2.4,.60,(.35,.35,.35),True,.8,.004)
M('gri','boya',(.32,.34,.36),pur=.4,kir=.3);M('koyu','boya',(.05,.06,.07),pur=.4,kir=.2);M('beyaz','boya',(.75,.75,.73),pur=.35,kir=.2);M('kirm','boya',(.55,.03,.02),pur=.4);M('kisik','isik',(.8,.03,.02),isik=(1.,.03,.02));M('led','isik',(.85,.9,.95),isik=(.85,.9,1.))
def ek(P,N,q):
    x,y,z=P.T;r=np.hypot(((x*1.7)%1-.5),((z*1.7+y*1.7)%1-.5));k=(np.abs(r-.18)<.012)|(np.abs(r-.36)<.012)|(rnd2(np.floor(x*40),np.floor(z*40)+np.floor(y*40))>.985);q['c']=np.where(k[:,None],np.array([.10,.70,.30]),np.array([.01,.06,.05]));return q
M('ekr','ekran',(.01,.06,.05),pur=.12,fn=ek)
B=Bina('kontrol_kulesi');D=B.D;H=24.;S=2.7
def cok(R,n=8,sek=PI/8): return [(math.cos(sek+i*2*PI/n)*R,math.sin(sek+i*2*PI/n)*R) for i in range(n)]
# şaft (kare, köşeleri pahlı), asansör-merdiven çekirdeği
Pf=B.duvar((-S,-S),(S,-S),0,H-2.2,'beton','ic',.25,[(1.85,0,3.55,2.4)]+[(2.35,z,3.05,z+1.8) for z in(4.6,8.2,11.8,15.4,19.)],uc=(1,1),ust=False)
for z in(4.6,8.2,11.8,15.4,19.): B.pencere(Pf,2.35,z,3.05,z+1.8,1,1,'koyu')
for a,b in(((S,-S),(S,S)),((S,S),(-S,S)),((-S,S),(-S,-S))): 
    AC=[(2.35,z,3.05,z+1.8) for z in(6.4,13.6)];P=B.duvar(a,b,0,H-2.2,'beton','ic',.25,AC,uc=(1,1),ust=False);[B.pencere(P,*q,1,1,'koyu') for q in AC]
for q in(-1,1): 
    for w_ in(-1,1): B.kk((.55,.55,H-2.2),(q*(S+.0),w_*(S+.0),(H-2.2)/2),'kapl','xXyY')
B.zemin(-S+.25,-S+.25,S-.25,S-.25,.03,'fayans')
D+=[kut((1.8,.9,.12),(0,-S-.45,2.75),'gri',.02)]
def kanat(x,y,w,yon): L=[kut((.06,.045,2.3),(.03,0,1.17),'koyu',.0),kut((.06,.045,2.3),(w-.03,0,1.17),'koyu',0),kut((w,.045,.08),(w/2,0,2.30),'koyu',0),kut((w,.045,.18),(w/2,0,.11),'koyu',0),sil(.013,.6,(w-.10,-.05,1.1),'krom',7)];D.append(koy(birles(L),(x,y,0),(0,0,yon)));B.CM.append(koy(kut((w-.1,.01,2.0),(w/2,0,1.22),'cam',0),(x,y,0),(0,0,yon)))
kanat(-.84,-S+.12,.83,80);kanat(.84,-S+.12,.83,180)
# merdiven: sahanlıklı, her 1.8 m yarım kat
fz=H-2.2;kat=int(fz/1.8)
for k in range(kat):
    z0=.03+k*1.8;s=1 if k%2==0 else -1;D+=merdiven((s*.95,-s*1.3,z0),(s*.95,s*1.2,z0+1.75),1.1,9,'gri','koyu',.04,.28)
    if k<kat: D.append(kut((2*S-.6,.95,.10),(0,s*(S-.25-.48),z0+1.8-.05),'gri',.0))
    D.append(boru([(s*.36,-s*1.3,z0+.95),(s*.36,s*1.2,z0+2.7)],.02,'krom',5))
# genişleyen baş + teknik kat + kabin
def halka(R0,R1,z0,z1,mat,ters=False,n=8):
    a,b=cok(R0,n),cok(R1,n)
    for i in range(n):
        j=(i+1)%n;Q=[(*a[i],z0),(*a[j],z0),(*b[j],z1),(*b[i],z1)];B.yz(Q if not ters else [Q[1],Q[0],Q[3],Q[2]],mat)
def cokz(R,z,mat,ters=False,ic=0,n=8):
    if ic:
        a,b=cok(ic,n),cok(R,n)
        for i in range(n): j=(i+1)%n;Q=[(*a[i],z),(*b[i],z),(*b[j],z),(*a[j],z)];B.yz(Q if not ters else Q[::-1],mat)
    else: disk(B,0,R,z,mat,n,alt=ters,sek=PI/8)
z1=H-2.2;halka(3.9,5.2,z1-1.6,z1,'kapl');cokz(3.9,z1-1.6,'beton',True,2.6);halka(5.2,5.2,z1,z1+1.2,'beton');cokz(6.0,z1+1.2,'cati',False,4.0);cokz(6.0,z1+1.02,'beton',True,5.2);halka(6.0,6.0,z1+1.02,z1+1.2,'beton')
zk=z1+1.2;P=cok(5.88);D+=korkuluk([(*P[i%8],zk) for i in range(9)],1.05,'gri',1.5,.022,(.33,.66),6)
# kabin: alt parapet + eğik cam
Rk=4.4;halka(Rk,Rk,zk,zk+.85,'kapl');halka(Rk-.18,Rk-.18,zk,zk+.85,'ic',True);cokz(Rk,zk+.85,'ic',False,Rk-.18)
cokz(Rk-.1,zk+.03,'fayans',False,1.1)
a,b=cok(Rk-.08),cok(Rk+.55);zc=zk+3.35
for i in range(8):
    j=(i+1)%8;p0,p1=np.array([*a[i],zk+.85]),np.array([*a[j],zk+.85]);q0,q1=np.array([*b[i],zc]),np.array([*b[j],zc]);D.append(boru([p0,q0],.055,'koyu',6))
    for t in(1/3,2/3): D.append(boru([p0+(p1-p0)*t,q0+(q1-q0)*t],.022,'koyu',4))
    D.append(boru([p0,p1],.05,'koyu',5));D.append(boru([q0,q1],.05,'koyu',5))
    if i==1: B.camd([p0,p0+(p1-p0)/3,q0+(q1-q0)/3,q0]);B.camd([p0+(p1-p0)*2/3,p1,q1,q0+(q1-q0)*2/3]);B.camd([p0+(p1-p0)/3,p0+(p1-p0)*2/3,q0+(q1-q0)*2/3,q0+(q1-q0)/3])
    else: B.camd([p0,p1,q1,q0])
halka(5.6,5.6,zc,zc+.55,'kapl');cokz(5.6,zc,'tavan',True);cokz(5.6,zc+.55,'cati')
P=cok(5.4);D+=korkuluk([(*P[i%8],zc+.55) for i in range(9)],.55,'gri',2.2,.02,(),5)
# kabin içi: konsollar, ekranlar, koltuklar
for i in(4,5,6,7,3):
    am=PI/8+(i+.5)*2*PI/8;L=[kut((2.3,.75,.08),(0,0,.80),'gri',.02),kut((2.2,.06,.75),(0,.25,.40),'koyu',.0)]
    for x in(-.68,0,.68): L+=[kut((.58,.05,.40),(x,.10,1.10),'koyu',.012,rot=(-12,0,0)),kut((.53,.008,.35),(x,.073,1.10),'ekr',0,rot=(-12,0,0)),kut((.42,.16,.02),(x,-.20,.85),'koyu',.004)]
    L+=[boru([(1.0,-.1,.84),(1.02,-.12,1.05),(.95,-.25,1.12)],.009,'koyu',5)];o=koy(birles(L),(0,0,0),(0,0,math.degrees(am)-90));koy(o,(math.cos(am)*3.35,math.sin(am)*3.35,zk+.03));D.append(o)
    if i in(4,5,6,7): D.append(koltuk((math.cos(am)*2.35,math.sin(am)*2.35,zk+.03),g=.52,h=.46,yon=math.degrees(am)+90))
D+=[torna([(1.15,zk),(1.15,zk+.05),(1.05,zk+.05)],'koyu',16,alt=False,ust=False)]+korkuluk([(math.cos(a)*1.12,math.sin(a)*1.12,zk+.04) for a in np.linspace(.9,2*PI,12)],.95,'krom',.9,.018,(.5,),5)
for i in range(8): am=i*2*PI/8;D.append(kut((.7,.16,.03),(math.cos(am)*2.4,math.sin(am)*2.4,zc-.02),'led',0,rot=(0,0,math.degrees(am)+90)))
# çatı: radar, antenler, uçak ikaz lambası, klima
zr=zc+.55;D+=[sil(.35,.8,(1.2,1.0,zr+.4),'gri',14,pah=.03),sil(.12,.6,(1.2,1.0,zr+1.0),'koyu',10)];rd=birles([yuzey([[(x,-.25+.22*(x/1.7)**2+.35*((z-.45)/.5)**2*.5,z) for z in np.linspace(0,.9,5)] for x in np.linspace(-1.7,1.7,13)],'beyaz',.05),kut((3.3,.08,.08),(0,.05,.45),'gri',.01),boru([(0,-.2,.05),(0,-.95,.15),(0,-1.0,.45)],.03,'gri',6),kut((.34,.12,.14),(0,-1.0,.48),'gri',.02)]);D.append(koy(rd,(1.2,1.0,zr+1.3),(0,0,25)))
D+=[boru([(-1.8,1.6,zr),(-1.8,1.6,zr+4.8)],[.07,.03],'beyaz',7),sil(.09,.18,(-1.8,1.6,zr+4.9),'kisik',10)]+[boru([(-1.8+q*.0,1.6,zr+h),(-1.8+q*.8,1.6,zr+h)],.02,'beyaz',5) for q in(-1,1) for h in(2.6,3.3,4.0)]+[boru([(x,y,zr),(x,y,zr+h)],[.025,.008],'beyaz',5) for x,y,h in((-3.2,-1.8,3.2),(3.0,-2.4,2.6),(3.4,2.2,3.0),(-2.2,-3.2,2.2))]+[kut((1.3,.9,.9),(-.8,-1.8,zr+.5),'gri',.04),torna([(.06,0),(.34,0),(.34,.03),(.30,.03)],'koyu',18,(-.8,-1.8,zr+.95))]
for i in range(0,8,2): D.append(sil(.07,.14,(*cok(5.45)[i],zr+.62),'kisik',9))
# zeminde alçak teknik ek bina
Pa=B.duvar((S+.28,-1.9),(S+5.2,-1.9),0,3.3,'beton','ic',.2,[(.6,0,1.6,2.15),(2.3,1.0,4.2,2.2)],uc=(0,1));B.pencere(Pa,2.3,1.0,4.2,2.2,2,1,'koyu');Pa=B.duvar((S+5.2,-1.9),(S+5.2,2.3),0,3.3,'beton','ic',.2,[(1.2,1.0,3.1,2.2)],uc=(1,1));B.pencere(Pa,1.2,1.0,3.1,2.2,2,1,'koyu');B.duvar((S+5.2,2.3),(S+.28,2.3),0,3.3,'beton','ic',.2,uc=(1,0))
B.zemin(S+.2,-1.7,S+5.0,2.1,.03,'fayans');B.tavan(S+.2,-1.7,S+5.0,2.1,2.9,'tavan');B.zemin(S+.2,-1.7,S+5.0,2.1,3.05,'cati');D+=[kut((.98,.05,2.1),(S+.28+1.1,-1.80,1.07),'gri',.006),kut((.03,.07,.12),(S+.28+1.45,-1.85,1.05),'krom',.005),kut((.8,.5,1.9),(S+4.5,1.7,.98),'gri',.01),kut((.8,.5,1.9),(S+3.5,1.7,.98),'gri',.01),kut((1.2,.9,.8),(S+2.6,.5,3.5),'gri',.03)]
B.bitir(40000,dilim=4.,grup=2,pahr=.01,yakin=[((20,8),(0,0,24.5),7.5),((14,5),(1.5,-3,2.2),4.),((210,30),(0,0,25),8.)])
