import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from tekne import *
yeni()   # Boğaz tipi yolcu vapuru, 46 m
TK=Tekne([(-23,2.0,.02,2.6,.10,5.0),(-22.4,.9,.10,2.0,.75,4.85),(-20.5,.25,.55,1.6,2.0,4.55),(-17,.0,1.9,1.3,3.4,4.15),(-11,.0,3.5,1.1,4.45,3.85),(0,.0,4.2,1.0,4.75,3.70),(12,.0,3.9,1.1,4.70,3.75),(18,.35,2.6,1.7,4.25,3.95),(21.5,1.3,1.4,2.5,3.3,4.15),(23,2.2,.6,3.1,2.3,4.30)],nu=46,bomb=.12,kemer=.25,bas=1.25)
WL=2.05
def bf(P,N,q):
    x,y,z=P.T;F=TK.fl(y);d=F[:,4]-z;K=np.array([.018,.018,.022]);q['c']=np.where((d>.55)[:,None],K,q['c']);q['c']=np.where((z<WL)[:,None],np.array([.32,.035,.025]),q['c']);q['c']=np.where((np.abs(z-WL-.10)<.07)[:,None],np.array([.75,.75,.73]),q['c']);q['h']=cz(q['h'],((y/1.8)%1-.5)*1.8,1.,.02,.004);pa=yum(.55,.85,gur(P,[1.2,1.2,.18],4,2))*yum(0,1.2,d);q['c']=kar(q['c'],np.array([.22,.09,.04]),pa*.35);return q
def df(P,N,q): 
    x=P[:,0];c=((x+9)/.14)%1;q['h']=cz(q['h'],(c-.5)*.14,N[:,2]>.6,.008,.004);q['c']=q['c']*(1-.5*np.exp(-((c-.5)/.05)**2)*(N[:,2]>.6))[:,None];return q
def wf(P,N,q):
    y=P[:,1];q['h']=cz(q['h'],((y/1.2)%1-.5)*1.2,np.abs(N[:,0])>.5,.012,.003);return q
def bcf(P,N,q):
    z=P[:,2];q['c']=np.where((z>12.35)[:,None],np.array([.02,.02,.022]),q['c']);return q
mal((.76,.77,.75),kir=.5,fn=bf);M('duvar','boya',(.76,.77,.75),pur=.4,kir=.5,esk=.12,fn=wf);M('beyaz','boya',(.76,.77,.75),pur=.4,kir=.45,esk=.12);M('ahs','ahsap',(.30,.16,.075),pur=.5,kir=.3);M('gvr','ahsap',(.36,.27,.18),pur=.75,kir=.6,fn=df);M('baca','boya',(.78,.50,.03),pur=.35,kir=.4,fn=bcf);M('yesil','boya',(.09,.22,.17),pur=.6,kir=.6);M('simit','plastik',(.75,.20,.03),pur=.5);M('bot','plastik',(.75,.24,.04),pur=.45);M('ip','kumas',(.55,.48,.36),ip=300);M('sasi','boya',(.03,.03,.034),pur=.5,kir=.5)
T=Tasit('vapur',None);D=T.D;D.append(TK.govde('govde_b',.0));D+=TK.kupeste(-22.95,22.95,'ahs',.22,.09,.06,.04,44);D+=yanserit(TK,-22,22.4,.60,'sasi',.16,.16,40)
z1=3.05;z2=5.75;z3=8.35  # ana güverte, üst kat, tepe
D.append(TK.guverte(-22.6,22.9,lambda y:max(z1,TK.kup(y)[1]-.95),'gvr',.05,34,0,2))
W1=4.35
# ---- salonlar: alt/üst kat camlı bölmeler
def salon(ya,yb,w,z,h,kapi=(),uc=(True,True),bol_=1.45,al=.95,us=.42):
    n=int(round((yb-ya)/bol_));L=[]
    for q in(-1,1):
        L.append(kut((.10,yb-ya,al),(q*w,(ya+yb)/2,z+al/2),'duvar',0));L.append(kut((.10,yb-ya,us),(q*w,(ya+yb)/2,z+h-us/2),'duvar',0))
        for y in np.linspace(ya,yb,n+1): L.append(kut((.12,.16,h-al-us+.02),(q*w,y,z+(al+h-us)/2),'beyaz',0))
        L.append(kut((.16,yb-ya,.05),(q*(w+.01),(ya+yb)/2,z+al),'ahs',.0));T.CM.append(kut((.02,yb-ya-.05,h-al-us),(q*w,(ya+yb)/2,z+(al+h-us)/2),'cam',0))
    for y,a in zip((ya,yb),uc):
        for q in(-1,1):
            L+=[kut((w-1.0,.10,al),(q*(w+1.0)/2,y,z+al/2),'beyaz',0),kut((w-1.0,.10,us),(q*(w+1.0)/2,y,z+h-us/2),'beyaz',0)]+[kut((.14,.12,h-al-us+.02),(q*x,y,z+(al+h-us)/2),'beyaz',0) for x in(1.07,(w+1.0)/2,w-.06)];T.CM.append(kut((w-1.05,.02,h-al-us),(q*(w+1.0)/2,y,z+(al+h-us)/2),'cam',0))
        L.append(kut((2.0,.10,h-2.12),(0,y,z+(h+2.12)/2),'beyaz',0))
    return L
D+=salon(-13.2,14.2,3.55,z1,z2-z1-.05);D+=salon(-10.2,8.6,3.55,z2,z3-z2-.05)
# kat döşemeleri: üst kat güvertesi (gemi formunu izler), tepe
def plak(ya,yb,z,w,mat,kal=.09,n=26,sekil=1.0):
    G=[]
    for y in np.linspace(ya,yb,n): b=min(w,TK.kup(y)[0]*sekil);G.append([(-b,y,z),(-b*.33,y,z+.0),(b*.33,y,z),(b,y,z)])
    return yuzey(G,mat,kal)
D.append(plak(-17.6,20.6,z2,4.6,'gvr',.09,30,1.02));D+=[boru([(q*min(4.6,TK.kup(y)[0]*1.02),y,z2-.02) for y in np.linspace(-17.6,20.6,28)],1,'beyaz',profil=[(-.05,-.14),(.05,-.14),(.05,.06),(-.05,.06)],yukari=(0,0,1)) for q in(-1,1)];D+=[kut((2*min(4.6,TK.kup(y)[0]*1.02),.10,.20),(0,y,z2-.06),'beyaz',.01) for y in(-17.6,20.6)]
D.append(plak(-13.6,14.6,z3,4.5,'yesil',.08,22));D+=[boru([(q*min(4.5,TK.kup(y)[0]),y,z3-.02) for y in np.linspace(-13.6,14.6,20)],1,'beyaz',profil=[(-.05,-.12),(.05,-.12),(.05,.07),(-.05,.07)],yukari=(0,0,1)) for q in(-1,1)];D+=[kut((2*min(4.5,TK.kup(y)[0]),.10,.19),(0,y,z3-.045),'beyaz',.01) for y in(-13.6,14.6)]
# dikmeler: yan koridorlar
for q in(-1,1):
    for y in np.arange(-16.8,20.4,2.35): D.append(sil(.055,z2-z1,(q*min(4.45,TK.kup(y)[0]*.985),y,(z1+z2)/2),'beyaz',8,kapak=False))
    for y in np.arange(-13.2,14.5,2.75): D.append(sil(.045,z3-z2,(q*min(4.40,TK.kup(y)[0]*.98),y,(z2+z3)/2),'beyaz',8,kapak=False))
# korkuluklar
P=[(q*min(4.5,TK.kup(y)[0]*1.0),y,z2+.02) for q in(1,) for y in np.linspace(-17.45,20.45,18)]
D+=korkuluk(P,1.05,'beyaz',2.3,.022,(.35,.68),5);D+=korkuluk([(-x,y,z) for x,y,z in P],1.05,'beyaz',2.3,.022,(.35,.68),5);b=min(4.5,TK.kup(-17.45)[0]);D+=korkuluk([(-b,-17.45,z2+.02),(b,-17.45,z2+.02)],1.05,'beyaz',1.7,.022,(.35,.68),5);b=min(4.5,TK.kup(20.45)[0]);D+=korkuluk([(-b,20.45,z2+.02),(b,20.45,z2+.02)],1.05,'beyaz',1.7,.022,(.35,.68),5)
D+=korkuluk([(q*2.2*0+x,y,z3+.03) for q in(1,) for x,y in((-2.4,-3.0),(-2.4,13.8),(2.4,13.8),(2.4,-3.0))],.95,'beyaz',2.4,.020,(.5,),5)
# kaptan köşkü
kz=z3+.03;kw=1.75;ya,yb_=-10.6,-7.6;D+=salon(ya,yb_,kw,kz,2.35,al=1.0,us=.30,bol_=1.0);D.append(kut((2*kw+.7,yb_-ya+.9,.10),(0,(ya+yb_)/2-.1,kz+2.38),'beyaz',.03));D.append(kut((2*kw+.5,yb_-ya+.7,.06),(0,(ya+yb_)/2-.1,kz+2.46),'yesil',.02));D.append(kut((2.0,.02,1.35),(0,ya,kz+1.35),'cam',0)) if 0 else 0
D+=[kut((2.0,.10,1.0),(0,ya,kz+.5),'beyaz',0)];T.CM.append(kut((2.0,.02,1.1),(0,ya,kz+1.55),'cam',0));D+=[kut((1.6,.45,1.0),(0,ya+.45,kz+.5),'ahs',.02),torna([(.36,-.02),(.385,0),(.36,.02),(.335,0),(.36,-.02)],'ahs',18,(0,ya+.80,kz+1.05),(90,0,0),alt=False,ust=False)]+[boru([(0,ya+.80,kz+1.05),(math.cos(a)*.48,ya+.80,kz+1.05+math.sin(a)*.48)],.016,'ahs',5) for a in np.arange(8)/8*2*PI]
for q in(-1,1): D+=[kut((1.4,1.0,.05),(q*2.6,-9.6,kz+.02),'gvr',0)]+korkuluk([(q*1.8,-10.1,kz),(q*3.3,-10.1,kz),(q*3.3,-9.1,kz),(q*1.8,-9.1,kz)],1.0,'beyaz',1.2,.02,(.5,),5);D+=[kut((.12,.40,.28),(q*3.35,-10.0,kz+.7),'stop' if q>0 else 'yesil',.02)]
# baca (eğik, sarı, siyah tepeli)
D.append(zlf([(kz-.02,-1.4,.95,1.40,2.3),(kz+.18,-1.38,.95,1.40,2.3),(12.33,-1.02,.85,1.25,2.3),(12.37,-1.0,.85,1.25,2.3),(13.0,-.92,.83,1.22,2.3)],'baca',24));D.append(zlf([(13.0,-.92,.87,1.27,2.3),(13.10,-.91,.87,1.27,2.3)],'sasi',24));D+=[sil(.16,.5,(x,-.9,13.2),'sasi',10) for x in(-.35,.35)];D.append(boru([(.0,-2.72,9.6),(0,-2.55,12.6)],.05,'alum',7));D.append(sil(.07,.22,(0,-2.62,12.5),'krom',8))
for x in(-.9,.9): D.append(boru([(x,-1.4,12.6),(x*2.8,-1.4,kz)],.012,'sasi',4)) 
# havalandırma manikaları
for q in(-1,1):
    for y in(2.2,6.5): D.append(boru([(q*1.6,y,kz),(q*1.6,y,kz+1.0),(q*1.6,y-.10,kz+1.22),(q*1.6,y-.35,kz+1.30)],[.17,.17,.21,.32],'beyaz',12));D.append(sil(.29,.02,(q*1.6,y-.345,kz+1.30),'simit',12,'y'))
# direkler
D+=[boru([(0,-12.2,kz),(0,-12.0,14.2)],[.11,.05],'baca' if 0 else 'ahs',8),boru([(-1.0,-12.05,12.6),(1.0,-12.05,12.6)],.035,'ahs',6),boru([(0,12.4,kz),(0,12.6,13.2)],[.10,.05],'ahs',8)];D+=[boru([(0,-12.0,14.1),(0,-22.8,5.2)],.012,'sasi',4),boru([(0,-12.0,14.1),(0,12.6,13.1)],.012,'sasi',4),boru([(0,12.6,13.1),(0,22.8,4.5)],.012,'sasi',4)]+[kut((.20,.16,.22),(0,-12.2,z),'fark',.03) for z in(11.4,13.2)]
# can filikaları, can salları, simitler
for q in(-1,1):
    x=q*3.55;D.append(loft([[(x+w*math.cos(a),y,kz+.95+(-h if math.sin(a)<0 else .10)*abs(math.sin(a))) for a in np.arange(14)/14*2*PI] for y,w,h in((8.0,.05,.10),(8.3,.38,.40),(9.0,.62,.56),(10.2,.68,.60),(11.4,.62,.56),(12.1,.38,.40),(12.4,.05,.10))],'bot',aci=60))
    for y in(8.7,11.7): D.append(boru([(q*2.7,y,kz),(q*2.8,y,kz+1.6),(q*3.2,y,kz+2.0),(q*3.55,y,kz+1.95)],.05,'beyaz',7));D.append(boru([(x,y,kz+1.95),(x,y,kz+1.05)],.012,'ip',4));D.append(kut((.9,.12,.35),(q*3.4,y,kz+.17),'beyaz',.01))
    for y in(3.0,4.4): D.append(sil(.34,1.1,(q*3.6,y,kz+.42),'beyaz',14,'y',pah=.06));D.append(kut((.6,.5,.12),(q*3.6,y,kz+.06),'sasi',.01))
    for y in(-15.2,-8,-.8,6.4,13.6): b=min(4.5,TK.kup(y)[0]);D.append(simit((q*(b+.06),y,z2+.58),.32))
# banklar: dış koridor, salon içi, üst açık güverteler
def bank(p,u,yon=0,cift=False):
    L=[kut((u,.05,.04),(0,-.16+i*.13,.44),'ahs',0) for i in range(3)]+[kut((u,.04,.09),(0,.20+.02*i,.60+i*.16),'ahs',0,rot=(-10,0,0)) for i in range(2)]+[kut((.05,.42,.43),(x,0,.21),'sasi',0) for x in(-u/2+.15,u/2-.15)];return koy(birles(L),p,(0,0,yon))
for y in np.arange(-12.0,13.6,2.2): D+=[bank((q*2.0,y,z1),2.2) for q in(-1,1)]
for y in np.arange(-9.2,8.0,2.2): D+=[bank((q*2.0,y,z2),2.2) for q in(-1,1)]
for y in(-16.2,-14.8,-13.2,-11.8,10.2,11.8,13.4,15.2,16.9,18.6): D+=[bank((q*1.45,y,z2),1.9,180 if y<0 else 0) for q in(-1,1)]
for q in(-1,1):
    for y in np.arange(-11.6,13.4,2.6): D.append(bank((q*3.86,y,z1),1.9,q*-90+180))
# merdivenler
for y0,s in((15.9,1),(-15.0,-1)): D+=merdiven((2.3*s,y0+1.4,z1),(2.3*s,y0-1.4,z2-.05),1.0,11,'gvr','beyaz')
D+=merdiven((-2.9,11.9,z2),(-2.9,9.4,z3),.8,11,'gvr','beyaz')
# baş/kıç: ırgat, babalar, halat rodaları, bayrak direği, usturmaça şeridi, dümen/pervane
for y0,s in((-20.0,-1),(20.4,1)):
    zz=max(z1,TK.kup(y0)[1]-.95);D+=[sil(.16,.75,(q*1.15,y0,zz+.37),'sasi',12) for q in(-1,1)]+[sil(.20,.06,(q*1.15,y0,zz+.75),'sasi',12) for q in(-1,1)]+[sil(.24,.9,(0,y0+s*.0-1.1*s,zz+.40),'sasi',12,'x'),kut((.9,.6,.3),(0,y0-1.1*s,zz+.15),'sasi',.03)];D.append(torna([(.18,0),(.42,0),(.42,.14),(.18,.14)],'ip',18,(q0:=1.6,y0-1.4*s,zz)))
D.append(boru([(0,22.7,4.3),(0,23.4,7.2)],.035,'ahs',7))
for q in(-1,1):
    for y in(-14,-7,0,7,14): b=TK.kup(y)[0];D.append(torna([(.22,-.12),(.42,-.14),(.46,0),(.42,.14),(.22,.12)],'lastik',14,(q*(b+.10),y,3.2),(0,90,0),aci=70)) if y in(-7,7) else 0
D+=[kut((.16,1.5,2.3),(0,22.0,1.25),'sasi',.05),sil(.12,3.0,(0,19.9,.95),'sasi',10,'y')]
for q in(-1,1): 
    for y in(-19.6,-18.4): D.append(sil(.17,.06,(q*(TK.gen(y,3.0)+.0),y,3.0),'krom',12,'x'))
    for y in np.arange(-15,17,2.4): D.append(sil(.20,.05,(q*(TK.gen(y,2.65)+.005),y,2.65),'krom',12,'x'));D.append(sil(.15,.056,(q*(TK.gen(y,2.65)+.005),y,2.65),'camk',12,'x'))
pr=[sil(.16,.5,(0,0,0),'krom',12,'y')]+[yuzey([[(math.cos(a)*r-math.sin(a)*w*k,.16*k,math.sin(a)*r+math.cos(a)*w*k) for k in(-1,0,1)] for r,w in((.12,.08),(.45,.26),(.75,.28),(.92,.08))],'krom',.03) for a in np.arange(4)/4*2*PI]
p=ek_pisir(T,'pervane',pr,(0,0,0),512);p.location=(0,21.0,.95)
hl=D.pop(0);T.g=hl;T.bitir(30000,grup=4,dilim=8,cam=((.12,.16,.17),.45,.05),pahr=.02,yakin=[((50,14),(0,-12,6.0),11.),((90,5),(4,2,6.5),7.),((215,22),(0,13,6.5),11.),((70,3),(3.8,-6,4.3),4.)])
