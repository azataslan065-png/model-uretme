import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from arac import *
yeni();W=1.24;y0=-4.0;R=.50;yA=-2.62;yB=1.75;zt=2.86;b0=-1.52;b1=3.95
SA=np.array([.74,.82,.05]);BE=np.array([.78,.78,.76])
def bf(P,N,q):
    x,y,z=P.T;yn=np.abs(N[:,0])>.5;q['c']=np.where((yn*(z>1.13)*(z<1.27))[:,None]>0,BE,q['c']);q['c']=np.where((yn*(z>1.27)*(z<1.32))[:,None]>0,SA,q['c'])
    ar=(N[:,1]>.6)*(y>3.5);s=np.floor((np.abs(x)+z)/.20)%2==0;q['c']=np.where((ar*s)[:,None]>0,SA,q['c']);q['c']=np.where((N[:,2]>.7)[:,None]*(z>2.6)[:,None]>0,q['c']*.92,q['c']);return q
def kepenk(P,N,q):
    z=P[:,2];t=(z/.05)%1;q['h']=q['h']+.006*np.sqrt(np.clip(1-(2*t-1)**2,0,1));q['c']=q['c']*(.72+.28*yum(0,.2,np.minimum(t,1-t)))[:,None];return q
mal((.50,.012,.010),fn=bf);M('kepenk','metal',(.60,.61,.62),pur=.34,kir=.3,fn=kepenk);M('mavi','isik',(.02,.10,.75),isik=(.004,.05,.50));M('hortum','kumas',(.55,.50,.38),ip=500);M('sari','boya',(.70,.48,.03),pur=.35)
T=Tasit('itfaiye',kabin_govde(y0,2.45,W,zt));kabin(T,y0,2.45,W,zt=zt,ay=yA,crew=True);D=T.D;D+=sasi_kamyon(y0+.4,b1-.05,R,[yB])
# üst yapı
L=b1-b0;cy=(b0+b1)/2;D.append(kut((2*W-.04,L,.10),(0,cy,.98),'govde_b',.01));D.append(kut((2*W-.02,L,.36),(0,cy,2.70),'govde_b',.04,seg=2));D.append(kut((2*W-.30,L-.12,1.62),(0,cy,1.76),'sasi',0))
yk=[b0,b0+.10,b0+1.36,b0+1.48,yB-.02+.70,yB+.82,b1-.06,b1]
for y in(b0+.05,-.10,1.05,2.52,b1-.05):
    for q in(-1,1): D.append(kut((.10,.10,1.60),(q*(W-.06),y,1.78),'govde_b',.012))
def kep(ya,yb,za):
    for q in(-1,1): D.append(kut((.04,yb-ya,2.52-za),(q*(W-.05),(ya+yb)/2,(za+2.52)/2),'kepenk',0));D.append(kut((.03,.50,.03),(q*(W-.022),(ya+yb)/2,za+.10),'siyah',.008));D.append(kut((.06,yb-ya+.02,.035),(q*(W-.04),(ya+yb)/2,za+.015),'alum',.006))
kep(b0+.10,-.15,1.03);kep(-.05,1.00,1.03);kep(1.10,2.47,1.20);kep(2.57,b1-.10,1.03)
for q in(-1,1):
    D.append(camurluk(yB,R,q,W-.0,.55,'siyah',.0))
    for ya,yb in((b0,yB-.62),(yB+.62,b1)):  # alt dolaplar
        D.append(kut((.50,yb-ya-.02,.44),(q*(W-.27),(ya+yb)/2,.71),'govde_b',.02))
        for k in range(1,int((yb-ya)/.8)+1): y=ya+k*(yb-ya)/(int((yb-ya)/.8)+1);D.append(kut((.012,.012,.40),(q*(W-.016),y,.71),'sasi',0)) if k<int((yb-ya)/.8)+1 else 0
        D.append(kut((.02,.14,.04),(q*(W-.012),(ya+yb)/2+.18,.80),'krom',.008))
    D+=stop_kutu((q*(W-.12),b1+.01,1.24),.14,.44);D.append(kut((.14,.06,.12),(q*(W-.12),b1+.02,2.70),'mavi',.02));D.append(boru([(q*.66,b1-.01,1.28),(q*.66,b1+.07,1.30),(q*.66,b1+.07,2.60),(q*.66,b1-.01,2.62)],.014,'krom',7))
    for y in(b0+.3,1.2,b1-.35): D.append(kut((.04,.16,.08),(q*(W-.0),y,2.72),'mavi',.012))
    # tepe korkuluğu
    D.append(boru([(q*(W-.12),b0+.1,2.88),(q*(W-.12),b0+.1,3.06),(q*(W-.12),b1-.1,3.06),(q*(W-.12),b1-.1,2.88)],.018,'alum',8))
    for y in np.linspace(b0+.9,b1-.9,4): D.append(sil(.014,.19,(q*(W-.12),y,2.97),'alum',6))
# arka: pompa paneli
D.append(kut((1.50,.05,1.44),(0,b1-.02,1.82),'alum',.01));D.append(kut((1.3,.03,.55),(0,b1+.012,2.12),'siyah',.01))
for i in range(6): x=-.50+i*.20;D.append(sil(.075,.03,(x,b1+.035,2.26),'krom',16,'y'));D.append(sil(.062,.034,(x,b1+.035,2.26),'plaka',16,'y'))
for i in range(5): x=-.44+i*.22;D.append(sil(.028,.05,(x,b1+.04,2.02),'stop' if i%2 else 'krom',10,'y'))
for x in(-.5,-.17,.17,.5): D+=[sil(.055,.14,(x,b1+.06,1.62),'alum',14,'y'),sil(.066,.05,(x,b1+.13,1.62),'krom',10,'y')]
D+=[sil(.085,.14,(0,b1+.06,1.34),'alum',16,'y'),sil(.10,.05,(0,b1+.13,1.34),'krom',12,'y')];D.append(kut((2*W-.06,.20,.16),(0,b1+.06,.62),'sasi',.02));D.append(plaka(b1+.17,.62));D.append(kut((1.6,.34,.04),(0,b1+.14,.86),'alum',.01))
# merdiven (2 kademe, tepe)
def merdiven(x0,g,ya,yb,z,dz=.09):
    for q in(-1,1): D.append(kut((.045,yb-ya,.11),(x0+q*g/2,(ya+yb)/2,z),'alum',.008))
    for y in np.arange(ya+.18,yb-.05,.32): D.append(sil(.017,g,(x0,y,z),'alum',6,'x'))
merdiven(.35,.56,b0-1.35,b1+.25,3.14);merdiven(.35,.42,b0-1.05,b1-.1,3.26)
for y in(b0+.4,b1-.6): D.append(kut((.80,.08,.10),(.35,y,3.04),'sasi',.01));
D.append(kut((.80,.08,.24),(.35,y0+1.5,2.98),'sasi',.01))
# rulo hortumlar + kutu
for y in(.3,1.0): D+=[torna([(.08,-.07),(.27,-.07),(.27,.07),(.08,.07)],'hortum',18,(-.62,y,3.16),(0,90,0)),sil(.05,.2,(-.62,y,3.16),'krom',10,'x')]
D.append(kut((.62,1.5,.30),(-.62,2.5,3.03),'alum',.02));D.append(kut((.62,1.3,.30),(-.62,-.55,3.03),'alum',.02))
# tepe lambası
D.append(kut((1.9,.32,.05),(0,y0+.75,zt+.06),'siyah',.02))
for q in(-1,1): D.append(kut((.70,.28,.15),(q*.56,y0+.75,zt+.155),'mavi',.05,seg=2));D.append(kut((.16,.05,.07),(q*.45,y0-.035,1.02),'mavi',.012))
D.append(kut((.36,.26,.12),(0,y0+.75,zt+.14),'alum',.03))
T.TK=tekerler('itfaiye',{'teker_on_sol':(1.06,yA),'teker_on_sag':(-1.06,yA)},R,.29,.30,'kamyon')+tekerler('itfaiye_a',{'teker_arka_sol':(1.06,yB,1),'teker_arka_sag':(-1.06,yB,1)},R,.27,.30,'kamyon_arka')
T.bitir(30000,yakin=[((60,6),(.8,-3.2,1.5),1.7),((180,8),(0,3.9,1.8),2.0)])
