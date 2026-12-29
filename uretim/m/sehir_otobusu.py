import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from arac import *
yeni();W=1.27;L=11.9;y0=-L/2;R=.48;yA=-3.35;yB=2.55;zt=2.98
BE=np.array([.74,.75,.74]);KO=np.array([.015,.10,.20])
def bf(P,N,q):
    x,y,z=P.T;yn=np.abs(N[:,2])<.75;d=.42*np.sin((y+1.5)*.42)*.5;q['c']=np.where((yn*(z<.62+d*.4+yum(1.,5.5,y)*1.1))[:,None]>0,KO,q['c']);a=np.abs(z-(.66+d*.4+yum(1.,5.5,y)*1.1));q['c']=np.where((yn*(a<.045))[:,None]>0,BE,q['c'])
    for yy in(-4.6,-1.6,.2,1.5,3.7,4.9): q['h']=cz(q['h'],y-yy,(np.abs(N[:,0])>.5)*(z<1.0))
    q['h']=cz(q['h'],z-.62,np.abs(N[:,0])>.5);return q
mal((.02,.27,.42),kir=.35,fn=bf);M('direk','metal',(.80,.50,.02),pur=.3,kir=.1);M('gosterge','isik',(.02,.02,.02),isik=(.30,.14,.0));M('kolt','plastik',(.03,.13,.24),pur=.6,kir=.2);M('dos','kumas',(.10,.20,.30),ip=600)
Y=[y0,y0+.05,y0+.12,y0+.2,y0+.32,y0+.5,y0+.8,-4.5,-3,-1,1,3,4.5,5.4,5.75,L/2]
G=Govde(Y,(np.array([y0,y0+.05,y0+.18,y0+.32,y0+.6,L/2-.3,L/2]),np.array([2.62,2.72,2.86,2.93,zt,zt,zt-.06])),.30,(np.array([y0,y0+.1,y0+.35,y0+.8,L/2-.2,L/2]),np.array([W-.10,W-.05,W-.01,W,W,W-.03])),bel=1.05,tum=.05,rt=.14,rb=.06,ro=.12,ra=.08,bomb=.03,karin=.0,kal=.045,nc=4)
T=Tasit('sehir_otobusu',G);D=T.D
T.teker_bosluk([yA,yB],.56,R+.02,.78,W=W)
T.cam_y(yv([(-W+.13,.98),(-W+.14,2.26),(W-.14,2.26),(W-.13,.98)],.10,4),y0-.2,y0+.45);T.cam_y(yv([(-W+.24,1.50),(-W+.26,2.45),(W-.26,2.45),(W-.24,1.50)],.10),L/2-.3,L/2+.1)
# kapılar (sağ = −x): çift kanat ön, orta, arka
kap=[(-5.42,-4.36),(-1.55,-.25),(3.62,4.72)]
for i,(a,b) in enumerate(kap):
    m=(a+b)/2
    for j,(u,v) in enumerate(((a,m-.006),(m+.006,b))): T.kapi(f'kapi{i+1}_{"on" if j==0 else "arka"}',yv([(u,.38),(u,2.36),(v,2.36),(v,.38)],.03),-1,(-W+.02,a if j==0 else b,1.3),[yv([(u+.06,.50),(u+.06,2.28),(v-.06,2.28),(v-.06,.50)],.05)],x=(1.0,1.6))
# yan camlar
def cl(a,b,sg,z=1.02,zu=2.34): T.cam_yan(yv([(a,z),(a,zu),(b,zu),(b,z)],.06),sag=sg==-1,sol=sg==1,x=(1.0,1.6))
for a,b in((-4.22,-2.98),(-2.92,-1.68),(-.12,1.10),(1.16,2.36),(2.42,3.50),(4.84,5.66)): cl(a,b,-1)
for a,b in((-5.45,-4.62),(-4.52,-3.18),(-3.12,-1.78),(-1.72,-.38),(-.32,1.02),(1.08,2.42),(2.48,3.82),(3.88,5.22)): cl(a,b,1)
# siyah cam çerçevesi hissi: kayıtlar
for y in(-4.57,-3.15,-1.75,-.35,1.05,2.45,3.85): D.append(kut((.02,.11,1.36),(W-.028,y,1.68),'camk',.0))
for y in(-2.95,1.13,2.39,): D.append(kut((.02,.11,1.36),(-W+.028,y,1.68),'camk',.0))
# ön: hat göstergesi, farlar, tampon, silecek; aynalar
D.append(kut((1.9,.05,.27),(0,y0+.022,2.50),'camk',.02))
D.append(kut((1.30,.02,.16),(-.1,y0-.008,2.50),'gosterge',.0));D.append(kut((.9,.02,.14),(-W-.0,-3.9,2.55),'gosterge',0) if 0 else kut((.02,.9,.16),(-W+.01,-3.6,2.52),'gosterge',0))
T.far([(.70,.62),(.72,.80),(1.04,.86),(1.10,.80),(1.10,.64)],y0-.2,y0+.5,[(.82,y0+.12,.72,.062),(.99,y0+.17,.73,.062)],drl=[(.75,y0+.09,.80),(1.04,y0+.17,.835)],ic='alum')
D.append(kut((1.0,.03,.10),(0,y0-.005,.50),'siyah',.03));D.append(plaka(y0-.02,.62));D.append(kut((.24,.03,.05),(.85,y0+.01,.46),'far',.01));D.append(kut((.24,.03,.05),(-.85,y0+.01,.46),'far',.01))
for x,q in((-.75,1),(.75,-1)): D.append(boru([(x,y0-.02,.92),(x+q*.10,y0-.03,1.00),(x+q*.16,y0-.022,1.55)],.010,'siyah',5));D.append(boru([(x+q*.165,y0-.028,1.12),(x+q*.10,y0-.022,1.92)],.012,'siyah',5))
for q in(-1,1): D+=[boru([(q*(W-.12),y0+.25,2.72),(q*(W+.10),y0-.18,2.70),(q*(W+.12),y0-.24,2.55)],.022,'siyah',7),kut((.22,.10,.44),(q*(W+.10),y0-.24,2.30),'siyah',.04,seg=2),kut((.17,.006,.36),(q*(W+.10),y0-.187,2.30),'ayna',.004)]
for q in(-1,1):
    D.append(kut((.10,.05,.62),(q*(W-.10),L/2-.0,1.05),'siyah',.03));
    for z,m in((1.24,'stop'),(1.06,'sinyal'),(.88,'far')): D.append(sil(.042,.03,(q*(W-.10),L/2+.03,z),m,14,'y'))
    for y in((-4.4,-1.6,.2,1.9,3.6,5.2) if q>0 else (-2.35,.6,1.8,5.2)): D.append(kut((.02,.10,.04),(q*(W+.002),y,.66),'sinyal',.006))
D.append(kut((1.75,.04,.80),(0,L/2-.005,.98),'govde_b',.03));
for i in range(7): D.append(kut((1.5,.02,.03),(0,L/2+.02,.74+i*.085),'siyah',.006))
D.append(kut((2.3,.12,.24),(0,L/2-.0,.44),'siyah',.05,seg=2));D.append(plaka(L/2+.066,.44));D.append(kut((1.0,.02,.13),(0,L/2-.04,2.62),'gosterge',0))
# tavan: klima, kapaklar
D.append(kut((1.7,2.6,.24),(0,-2.6,zt+.11),'govde_b',.08,seg=2));D.append(kut((1.6,1.6,.20),(0,3.6,zt+.10),'govde_b',.07,seg=2))
for x in(-.4,.4): D.append(sil(.30,.03,(x,-2.6,zt+.235),'siyah',20));D.append(sil(.24,.03,(x,3.6,zt+.20),'siyah',18))
D.append(kut((.7,.6,.06),(0,.6,zt+.04),'siyah',.02))
# içerisi
zf=.36;D.extend([kut((1.30,L-.3,.04),(0,0,zf),'zemin',0),*[kut((.60,b_-a_,.04),(q_*.93,(a_+b_)/2,zf),'zemin',0) for q_ in(-1,1) for a_,b_ in((-L/2+.15,yA-.57),(yA+.57,yB-.57),(yB+.57,L/2-.15))]]);D.append(kut((2.44,2.9,.42),(0,4.35,zf+.21),'zemin',.0));D.append(kut((2.44,1.0,.20),(0,2.45,zf+.10),'zemin',0)) if 0 else 0
D.append(kut((2.36,L-.5,.03),(0,0,2.80),'ic2',0))
for y in(yA,yB):
    for q in(-1,1): D.append(birles([kut((.24,1.24,.74),(q*.65,y,zf+.39),'ic2',.03),kut((.68,1.24,.04),(q*.88,y,1.115),'ic2',.01),kut((.44,.04,.74),(q*.98,y-.60,zf+.39),'ic2',0),kut((.44,.04,.74),(q*.98,y+.60,zf+.39),'ic2',0)]))
D.append(kut((1.0,.42,.34),(.62,y0+.62,1.02),'ic',.06,seg=2));D.append(direksiyon((.62,y0+.98,1.13),62,.235));D.append(koltuk((.62,y0+1.55,zf+.24),g=.52,h=.42));D.append(kut((1.0,1.2,.24),(.70,y0+1.15,zf+.12),'zemin',0));D.append(kut((.04,.9,1.0),(.10,y0+1.55,1.1),'ic2',.01));D.append(kut((1.1,.04,1.1),(.66,y0+2.0,1.15),'ic2',.01))
def kl(x,y,z,yon=0): 
    o=[kut((.42,.40,.05),(0,0,.44),'kolt',.02),kut((.42,.05,.62),(0,.20,.74),'kolt',.02,rot=(-8,0,0)),kut((.34,.03,.42),(0,.165,.74),'dos',.0,rot=(-8,0,0)),kut((.36,.32,.02),(0,-.01,.47),'dos',.0),kut((.05,.30,.42),(0,.0,.21),'sasi',0)];return koy(birles(o),(x,y,z),(0,0,yon))
for y in(-2.35,-1.5,-.7,.1,.9): D+=[kl(x,y,zf) for x in(.98,.54)]
for y in(.9,1.55): D+=[kl(-.98,y,zf)]
for y in(3.5,4.3,5.1): D+=[kl(x,y,zf+.42) for x in(.98,.54)]
D+=[kl(x,5.35,zf+.42) for x in(-.98,-.54)];D+=[kl(q*1.0,y,1.12-.02) for q in(-1,) for y in(yA+.2,)]
for x,y in((-.35,-4.4),(-.35,-1.6),(-.35,-.2),(.28,-2.0),(.28,.5),(-.35,1.3),(.28,2.4),(-.35,3.5),(-.35,4.8)): D.append(sil(.017,2.42,(x,y,zf+1.21),'direk',7))
for x in(-.35,.28): D.append(sil(.017,8.6,(x,.2,2.22),'direk',7,'y'))
for y in(-1.2,.0,1.0,2.0,3.0):
    for x in(-.35,.28): D.append(torna([(.055,-.01),(.075,0),(.055,.01),(.042,0),(.055,-.01)],'siyah',8,(x,y,2.06),(90,0,0),alt=False,ust=False))
D.append(kut((1.36,L-.8,.08),(0,0,.28),'sasi',0))
for y in(yA,yB): D.append(sil(.07,2.0,(0,y,R),'sasi',8,'x'))
tekerler('sehir_otobusu',{'teker_on_sol':(1.08,yA),'teker_on_sag':(-1.08,yA)},R,.28,.29,'kamyon');tekerler('sehir_otobusu_a',{'teker_arka_sol':(1.09,yB,1),'teker_arka_sag':(-1.09,yB,1)},R,.26,.29,'kamyon_arka')
T.bitir(30000,yakin=[((-55,6),(-.7,-4.6,1.5),2.0),((200,8),(0,5.0,1.5),2.0)])
