import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from arac import *
yeni();W=1.24;y0=-8.2;R=.50;yA=-6.85;yB=-3.35;zt=3.55
def bf(P,N,q): return q
def kf(P,N,q):
    x,y,z=P.T;yn=np.abs(N[:,0])>.6;t=(y/.61)%1;q['h']=cz(q['h'],(t-.5)*.61,yn,.006,.002);pa=yum(.45,.85,gur(P,[1.5,1.5,.4],4,3))*yum(3.2,1.2,z);q['c']=kar(q['c'],np.array([.32,.30,.26]),pa*.35);return q
mal((.04,.13,.36),kir=.35,fn=bf);M('kasa','boya',(.76,.77,.76),pur=.40,kir=.5,fn=kf);M('yans','ekran',(.70,.02,.015),pur=.25);M('yansb','boya',(.85,.85,.82),pur=.3)
G=Govde([y0+t for t in(0,.06,.12,.18,.24,.32,.42,.55,.8,1.2,1.7,2.28)],(np.array([y0,y0+.04,y0+.36,y0+.75,y0+1.1,y0+2.28]),np.array([1.72,1.80,2.72,3.30,zt-.03,zt])),.50,(np.array([y0,y0+.15,y0+.4,y0+2.28]),np.array([W-.10,W-.03,W,W])),bel=1.70,tum=.10,rt=.16,rb=.06,ro=.09,ra=.06,bomb=.05,karin=.008,kal=.04)
T=Tasit('tir',G);kabin(T,y0,2.28,W,zt=3.0,zc=1.70,ay=yA,zemin=1.16,cam_ust=2.66,tip=1);D=T.D
# yatak + tepe rüzgârlığı farları, güneşlik, yan rüzgârlıklar
D.append(kut((2.1,.62,.14),(0,y0+1.90,1.62),'koltuk',.04,seg=2));D.append(kut((2.0,.5,.06),(0,y0+1.95,2.62),'ic2',.01))
for q in(-1,1):
    D+=lamba_kutu((q*.62,y0+.62,3.04),.34,.13,1,2);D.append(kut((.05,.46,2.10),(q*(W-.03),y0+2.52,2.05),'govde_b',.02));D.append(kut((.10,.04,.05),(q*.9,y0+.80,3.36),'sinyal',.012))
    D.append(boru([(q*.95,y0+2.40,.95),(q*.95,y0+2.40,3.1),(q*.95,y0+2.50,3.28)],.062,'krom',12));D.append(boru([(q*.95,y0+2.40,1.4),(q*.95,y0+2.40,2.8)],.085,'alum',12))
    D.append(sil(.31,1.35,(q*.88,-5.05,.84),'alum',20,'y',pah=.03));D+=[kut((.03,.04,.66),(q*1.19,y,.84),'sasi',0) for y in(-5.45,-4.65)];D.append(sil(.06,.05,(q*.98,-5.0,1.15),'krom',10))
    D.append(kut((.05,1.5,.18),(q*1.18,-5.05,.55),'govde_b',.02));D.append(camurluk(yB,R,q,1.23,.56,aci0=.05));D+=stop_kutu((q*.85,-2.42,.86),.36,.12,False);D.append(kut((.48,.03,.42),(q*.94,-2.62,.42),'kaucuk' if 0 else 'lastik',.0))
D+=sasi_kamyon(y0+.5,-2.45,R,[yB]);D.append(torna([(.0,0),(.46,0),(.46,.05),(.18,.06),(.0,.03)],'sasi',20,(0,yB+.05,1.06)));D.append(kut((.95,.55,.10),(0,yB+.05,1.02),'sasi',.02));D.append(kut((.8,.9,.04),(0,-4.8,1.02),'alum',.005))
for i,x in enumerate((-.16,-.05,.05,.16)): D.append(boru([(x+math.cos(a)*0,y0+2.36+t*.55,1.75-.28*math.sin(t*PI)+.0) for t in np.linspace(0,1,8) for a in(0,)],.014,['siyah','stop','siyah','sinyal'][i],6))
ur._LR=R
# dorse: içi boş kutu, arka çift kapı kapalı
b0,b1=-5.10,8.35;z0,z1=1.18,4.0;w=1.27;L=[];cy=(b0+b1)/2
L.append(kut((2*w,b1-b0,z1-z0),(0,cy,(z0+z1)/2),'kasa',.03,seg=2))
for q in(-1,1):
    for y in np.linspace(b0+.03,b1-.03,2): L.append(kut((.10,.10,z1-z0+.02),(q*(w-.035),y,(z0+z1)/2),'alum',.015))
    L.append(kut((.06,b1-b0,.13),(q*(w-.01),cy,z0+.03),'alum',.01));L.append(kut((.06,b1-b0,.09),(q*(w-.01),cy,z1-.03),'alum',.01));L.append(kut((.10,b1-b0-.2,.20),(q*.48,cy,z0-.12),'sasi',.01))
    for y in np.arange(b0+1.2,b1,1.6): L.append(kut((.012,.30,.05),(q*(w+.022),y,z0+.03),'yansb',0));L.append(kut((.03,.09,.05),(q*(w+.012),y+.5,z0-.06),'sinyal',.008))
    # arka kapı kilit çubukları
    for x in(q*.30,q*.95):
        L.append(sil(.02,z1-z0-.12,(x,b1+.035,(z0+z1)/2),'krom',8));
        for z in(z0+.35,z1-.35,2.5): L.append(kut((.08,.04,.06),(x,b1+.02,z),'alum',.006))
        L.append(kut((.24,.025,.035),(x+q*.10,b1+.055,2.05),'krom',.006))
    for z in(1.6,2.6,3.6): L.append(kut((.16,.03,.07),(q*(w-.12),b1+.015,z),'alum',.006))
    L+=stop_kutu((q*.95,b1+.05,.92),.46,.14,False);L.append(kut((.5,.03,.06),(q*.72,b1+.02,z0+.02),'yans',0))
    # yan darbe koruması, destek ayakları
    for z in(.62,.90): L.append(kut((.03,4.1,.11),(q*1.20,.55,z),'alum',.008))
    for y in(-1.3,.5,2.4): L.append(kut((.05,.06,.62),(q*1.16,y,.86),'sasi',0))
    L+=[kut((.14,.14,.75),(q*.72,-2.05,.80),'sasi',.01),kut((.10,.10,.35),(q*.72,-2.05,.30),'sasi',.005),kut((.30,.24,.04),(q*.72,-2.05,.12),'sasi',.008)]
    for y in(3.85,5.18,6.51): L.append(camurluk(y,R,q,1.25,.42,aci0=.45))
    L.append(kut((.46,.03,.42),(q*.98,7.25,.50),'lastik',0))
L.append(kut((.022,.02,z1-z0-.1),(0,b1+.004,(z0+z1)/2),'siyah',0));L.append(sil(.035,1.5,(0,-2.05,.95),'sasi',8,'x'));L.append(kut((2.3,.12,.14),(0,b1-.08,.55),'alum',.015));L.append(plaka(b1+.06,.78))
for y in(3.85,5.18,6.51): L+=[sil(.075,1.9,(0,y,R),'sasi',10,'x')]+[kut((.09,.9,.09),(q*.5,y-.1,R+.18),'sasi',.01) for q in(-1,1)]
for y in np.arange(b0+.6,b1,1.9): L.append(kut((2.4,.07,.11),(0,y,z0-.05),'sasi',0))
L.append(kut((.9,.36,.40),(0,-.6,.90),'sasi',.02));L.append(sil(.05,.12,(0,yB+.05,1.10),'sasi',10));L.append(sil(.32,1.0,(-.72,1.3,.82),'sari' if 0 else 'alum',14,'y',pah=.03))
from arac import ayir;ayir(L);dr=birles(L,'dorse');pisir('tir','dorse',[dr],2048,.006)
tekerler('tir',{'teker_on_sol':(1.06,yA),'teker_on_sag':(-1.06,yA)},R,.29,.30,'kamyon');tekerler('tir_a',{'teker_arka_sol':(1.06,yB,1),'teker_arka_sag':(-1.06,yB,1)},R,.27,.30,'kamyon_arka')
DT=tekerler('tir_d',{f'dorse_teker{i+1}_{n}':(q*1.07,y) for i,y in enumerate((3.85,5.18,6.51)) for q,n in((1,'sol'),(-1,'sag'))},R,.36,.30,'kamyon',n=20,bij=False)
pv=(0,yB+.05,1.12);tut(dr,pv)
for t in DT: t.parent=dr;t.location=np.array(t.location)-np.array(pv)
T.bitir(30000,yakin=[((60,6),(.8,-7.1,1.8),1.9),((200,10),(0,7.4,2.0),2.6)])
