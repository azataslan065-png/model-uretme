import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from arac import *
yeni();W=1.24;y0=-4.35;R=.50;yA=-3.02;yB=1.05;yC=2.40;zt=2.84;b0=-2.25
YE=np.array([.05,.24,.09]);TU=np.array([.78,.36,.03])
def bf(P,N,q):
    x,y,z=P.T;q['c']=np.where(((z<1.22)*(np.abs(N[:,2])<.7))[:,None]>0,YE,q['c']);return q
def kf(P,N,q):
    x,y,z=P.T;yn=np.abs(N[:,0])>.6;s=yn*(z>2.0)*(z<2.16);q['c']=np.where(s[:,None]>0,np.array([.72,.73,.70]),q['c']);pa=yum(.35,.8,gur(P,[2.5,2.5,.5],4,5))*yum(2.2,1.0,z);q['c']=kar(q['c'],np.array([.10,.085,.06]),pa*.45);q['r']=np.clip(q['r']+pa*.25,0,1);return q
mal((.76,.77,.74),kir=.6,fn=bf);M('kasa','boya',(.05,.24,.09),pur=.38,esk=.35,kir=.9,fn=kf);M('kasa_ic','metal',(.30,.29,.27),pur=.55,kir=1.,esk=.5);M('turuncu','boya',(.75,.30,.03),pur=.35);M('tepe','isik',(.9,.42,.02),isik=(1.,.38,.02))
T=Tasit('cop_kamyonu',kabin_govde(y0,1.95,W,zt));kabin(T,y0,1.95,W,zt=zt,ay=yA,tip=2);D=T.D;D+=sasi_kamyon(y0+.4,3.2,R,[yB,yC])
# gövde: hafif bombeli sıkıştırma kasası + dikmeler
def kesit(w,z0,z1): return [(-w+.06,z0),(-w,z0+.10),(-w-.0,z0+.9),(-w+.05,z1-.16),(-w+.20,z1),(w-.20,z1),(w-.05,z1-.16),(w,z0+.9),(w,z0+.10),(w-.06,z0)]
D.append(onp(kesit(1.18,1.06,3.12),b0,2.62,'kasa',pah=.0))
for y in np.linspace(b0+.06,2.56,7): D.append(onp(kesit(1.235,1.03,3.17),y-.045,y+.045,'kasa',pah=.012))
for q in(-1,1): D.append(kut((.05,4.8,.12),(q*1.20,.2,1.10),'kasa',.01));D.append(kut((.05,4.8,.09),(q*1.215,.2,1.86),'kasa',.012))
# arka yükleyici: haznesi içi boş
Lw=1.16
hz=yan([(2.66,1.10),(2.66,3.10),(3.05,3.16),(3.62,2.78),(4.22,1.92),(4.36,1.36),(4.30,.98),(4.05,.70),(3.40,.66),(2.95,.86)],-Lw,Lw,'kasa',pah=.02);bol(hz,yan(yv([(3.02,1.02),(3.30,.80),(3.98,.80),(4.18,1.00),(4.60,1.36),(4.60,2.05),(4.05,2.24),(3.52,2.10),(3.10,1.70)],.05),-Lw+.07,Lw-.07,'kasa_ic'));D.append(hz)
D.append(yan([(3.52,2.06),(3.62,2.10),(3.92,1.56),(3.62,1.12),(3.52,1.16),(3.72,1.56)],-Lw+.09,Lw-.09,'kasa_ic',pah=.01))   # süpürge plakası
for q in(-1,1):
    D.append(yan([(2.70,1.20),(2.70,3.0),(2.82,3.0),(2.82,1.20)],q*1.17,q*1.24,'kasa',pah=.01));D.append(yan([(3.55,2.68),(3.66,2.82),(4.30,1.94),(4.42,1.34),(4.30,1.32),(4.18,1.86)],q*1.17,q*1.23,'kasa',pah=.01))
    D+=[boru([(q*1.21,2.95,2.96),(q*1.21,3.50,2.05)],.055,'turuncu',10),boru([(q*1.21,3.50,2.05),(q*1.21,3.88,1.42)],.032,'krom',10),sil(.07,.10,(q*1.21,2.95,2.96),'sasi',10,'x'),sil(.06,.10,(q*1.21,3.88,1.42),'sasi',10,'x')]
    # personel basamağı + tutamak
    D.append(kut((.34,.42,.05),(q*1.02,4.42,.52),'alum',.008));D+=[boru([(q*1.02+k*.12,4.30,.52),(q*1.02+k*.12,4.08,.80)],.022,'sasi',6) for k in(-1,1)];D.append(boru([(q*1.26,4.18,1.30),(q*1.34,4.24,1.34),(q*1.34,3.86,2.20),(q*1.26,3.80,2.16)],.017,'turuncu',8))
    D+=stop_kutu((q*.98,4.335,1.14),.13,.34);D.append(kut((.16,.10,.10),(q*.95,3.15,3.22),'tepe',.03));D+=[camurluk(yB,R,q,1.23,.56,aci0=.25),camurluk(yC,R,q,1.23,.56,aci0=.25)]
    # konteyner kaldırma kolları
    D.append(yan(yv([(4.24,1.02),(4.62,.94),(4.66,1.02),(4.34,1.18)],.02),q*.66,q*.74,'turuncu',pah=.008));D.append(boru([(q*.70,4.10,.76),(q*.70,4.44,1.00)],.028,'krom',8))
D.append(sil(.035,1.6,(0,4.58,.99),'turuncu',10,'x'));D.append(kut((2.2,.07,.10),(0,4.34,.94),'sasi',.02));D.append(plaka(4.40,.94));D+=yandemir(-2.0,.40,1.23,.60)
# deposu, egzoz, tepe lambası, hidrolik hat
D.append(sil(.27,.95,(.90,-1.60,.76),'alum',18,'y',pah=.03));D.append(kut((.50,.9,.44),(-.92,-1.55,.76),'sasi',.05,seg=2));D.append(boru([(-1.02,-2.30,.9),(-1.02,-2.30,2.9),(-1.02,-2.24,3.06)],.055,'alum',10));D.append(kut((1.5,.26,.05),(0,y0+.8,zt+.06),'siyah',.02))
for q in(-1,1): D.append(kut((.46,.22,.12),(q*.46,y0+.8,zt+.14),'tepe',.04,seg=2))
for x in(-.2,0,.2): D.append(boru([(x,b0+.1,3.18),(x,2.6,3.18),(x,2.95,3.12)],.018,'siyah',6))
tekerler('cop_kamyonu',{'teker_on_sol':(1.06,yA),'teker_on_sag':(-1.06,yA)},R,.29,.30,'kamyon')+tekerler('cop_kamyonu_a',{'teker_arka1_sol':(1.06,yB,1),'teker_arka1_sag':(-1.06,yB,1),'teker_arka2_sol':(1.06,yC,1),'teker_arka2_sag':(-1.06,yC,1)},R,.27,.30,'kamyon_arka')
T.bitir(30000,yakin=[((60,6),(.8,-3.4,1.5),1.7),((200,10),(0,3.7,1.7),2.0)])
