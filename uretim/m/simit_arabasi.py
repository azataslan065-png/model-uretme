import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
def af(P,N,q): 
    x,y,z=P.T;b=(z>.98)*(z<1.02);q['c']=np.where((b)[:,None],np.array([.75,.55,.12]),q['c']);return q
def sf(P,N,q): g=gur(P,[210,210,210],1,3);k=g>.70;q['c']=np.where(k[:,None],np.array([.78,.60,.34]),q['c']*(.8+.4*gur(P,[14,14,14],3,1))[:,None]);q['h']=q['h']+k*.0012;return q
M('kirmizi','boya',(.55,.018,.015),pur=.30,kir=.35,esk=.35,fn=af);M('altin','metal',(.80,.58,.22),pur=.25,kir=.3);M('simit','ahsap',(.44,.135,.018),pur=.55);MATS['simit']=dict(MATS['simit'],tur='plastik');MATS['simit']['fn']=sf
M('ahs','ahsap',(.36,.20,.09),pur=.55,kir=.3)
def tn(P,N,q): q['c']=np.where(((np.floor(P[:,0]/.145+20)%2)==0)[:,None],np.array([.55,.02,.018]),np.array([.78,.76,.70]));return q
M('tente','kumas',(.6,.05,.05),ip=500,fn=tn);M('kagit','kumas',(.72,.68,.58),ip=300)
T=Tasit('simit_arabasi',None);D=T.D
# gövde
D+=[kut((1.30,.70,.46),(0,0,.79),'kirmizi',.02,seg=2),kut((1.36,.76,.035),(0,0,.555),'ahs',.008),kut((1.36,.76,.035),(0,0,1.035),'ahs',.008)]
for q in(-1,1):
    D.append(boru([(q*.57,-.356,.62),(q*.57,-.356,.96),(q*.05,-.356,.96),(q*.05,-.356,.62)],.007,'altin',6,kapali=True));D+=[sil(.075,.012,(q*.31,-.354,.79),'altin',20,'y'),sil(.055,.016,(q*.31,-.355,.79),'kirmizi',18,'y')]
    D.append(boru([(q*.656,-.27,.62),(q*.656,-.27,.96),(q*.656,.27,.96),(q*.656,.27,.62)],.007,'altin',6,kapali=True))
# camekân
z0,z1=1.05,1.62
for x in(-.62,.62):
    for y in(-.32,.32): D.append(kut((.028,.028,z1-z0),(x,y,(z0+z1)/2),'altin',.004))
for y in(-.32,.32): D.append(kut((1.27,.028,.028),(0,y,z1),'altin',.004))
for x in(-.62,.62): D.append(kut((.028,.66,.028),(x,0,z1),'altin',.004));T.CM.append(kut((.006,.60,.52),(x,0,1.325),'cam',0))
T.CM.append(kut((1.21,.006,.52),(0,-.32,1.325),'cam',0));T.CM.append(kut((1.22,.62,.006),(0,0,1.622),'cam',0))
for z in(1.06,1.33): D.append(kut((1.20,.58,.014),(0,0,z),'ahs',.003))
# simitler
rg=np.random.default_rng(4);st=torna([(.050,0),(.060,.0145),(.078,.008),(.069,-.013),(.050,0)],'simit',10,alt=False,ust=False,aci=80)
for z,n in((1.09,2),(1.36,2)):
    for k in range(n):
        for i in range(6):
            for j in range(3):
                if k and (i*3+j*5)%5>0: continue
                D.append(kop(st,(-.50+i*.20+rg.normal(0,.006),-.19+j*.19+rg.normal(0,.006),z+k*.034),(rg.normal(0,5),rg.normal(0,5),rg.random()*90)))
for i in range(5): D.append(kop(st,(-.30+i*.15,.02,1.625+.10),(78,0,rg.normal(0,8))))
bpy.data.objects.remove(st);D.append(sil(.010,.9,(0,.02,1.79),'ahs',8,'x'));D+=[sil(.008,.17,(q*.44,.02,1.71),'altin',6) for q in(-1,1)]
# tente
for x in(-.60,.60): D.append(sil(.014,.75,(x,.30,1.98),'altin',8));D.append(sil(.014,.60,(x,-.30,1.91),'altin',8))
D.append(yuzey([[(x,-.56+t*1.10,2.17+.16*math.sin(min(1,t*1.15)*PI/2)+.0*x) for t in np.linspace(0,1,6)] for x in np.linspace(-.80,.80,12)],'tente',.012));D.append(yuzey([[(x,-.562,2.175),(x,-.566,2.08+.022*abs(math.sin((x+.8)/.145*PI/1)))] for x in np.linspace(-.80,.80,34)],'tente',.008))
# tekerlekler (ahşap parmaklı iki büyük + destek ayakları)
def ck(R):
    L=[torna([(R-.045,-.018),(R-.008,-.022),(R,-.018),(R,.018),(R-.008,.022),(R-.045,.018)],'ahs',22,rot=(0,90,0),alt=False,ust=False),torna([(R-.002,-.020),(R+.007,-.020),(R+.007,.020),(R-.002,.020)],'siyah',22,rot=(0,90,0),alt=False,ust=False),sil(.045,.12,(0,0,0),'altin',14,'x',pah=.006)]
    for i in range(8): a=i/8*2*PI;L.append(boru([(0,math.cos(a)*.04,math.sin(a)*.04),(0,math.cos(a)*(R-.03),math.sin(a)*(R-.03))],.011,'kirmizi',4))
    return birles(L)
for q,n in((1,'teker_sol'),(-1,'teker_sag')):
    t=ck(.30);koy(t,(q*.72,.10,.307));D.append(t)
D+=[sil(.016,1.46,(0,.10,.307),'sasi',8,'x')]+[boru([(q*.45,.10,.307),(q*.45,.02,.54)],.014,'sasi',6) for q in(-1,1)]+[kut((.05,.05,.54),(q*.52,-.28,.27),'ahs',.006) for q in(-1,1)]
# itme kolu, kâğıt torbalar, maşa, bozukluk kutusu
D+=[boru(egri([(q*.50,.36,.96),(q*.50,.52,1.0),(q*.50,.66,1.06)],4),.016,'ahs',8) for q in(-1,1)]+[sil(.018,1.08,(0,.66,1.06),'ahs',10,'x')]
D.append(kut((1.28,.24,.02),(0,.47,1.02),'ahs',.005));D+=[kut((.16,.10,.05),(-.42,.46,1.055),'kagit',.004),kut((.15,.10,.02),(-.41,.465,1.09),'kagit',.004,rot=(0,0,6)),sil(.05,.10,(.40,.46,1.08),'altin',14)]
T.bitir(8000,cam=((.10,.12,.12),.10,.03),pahr=.0025,yakin=[((25,10),(0,0,1.3),.75)])
