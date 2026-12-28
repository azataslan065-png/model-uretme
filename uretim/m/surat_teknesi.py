import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from tekne import *
yeni();TK=Tekne([(-3.15,.95,.01,1.06,.02,1.16),(-3.0,.62,.06,.98,.16,1.155),(-2.6,.30,.30,.80,.50,1.14),(-2.0,.12,.60,.62,.82,1.10),(-1.2,.03,.84,.47,1.04,1.05),(0,.0,.96,.40,1.13,1.0),(1.4,.0,.98,.38,1.13,.97),(2.8,.0,.96,.38,1.08,.96)],nu=40,bomb=.03,kemer=.05)
def bf(P,N,q):
    x,y,z=P.T;F=TK.fl(y);zs=F[:,4];zc=F[:,2];d=zs-z;yn=(np.abs(N[:,2])<.8)*1.;K=np.array([.50,.02,.02]);q['c']=np.where((yn*(d>.12)*(d<.24+.05*np.clip(y+1,0,3)))[:,None]>0,K,q['c']);q['c']=np.where((yn*(d>.27+.05*np.clip(y+1,0,3))*(d<.29+.05*np.clip(y+1,0,3)))[:,None]>0,K,q['c']);q['c']=np.where((z<zc-.04)[:,None]*(N[:,2]<0)[:,None],np.array([.03,.05,.12]),q['c'])
    for t in(.35,.65): q['h']=q['h']+np.exp(-((np.abs(x)-.95*t)/.02)**2)*.01*(N[:,2]<-.5)
    return q
def tk(P,N,q): x=P[:,0];q['h']=cz(q['h'],(x/.06)%1*.06-.03,N[:,2]>.6,.003,.002);q['c']=q['c']*(1-.55*np.exp(-(((x/.06)%1*.06-.03)/.004)**2))[:,None];return q
mal((.80,.80,.79),kir=.12,fn=bf);M('beyaz','boya',(.80,.80,.79),pur=.28,kir=.12);M('tik','ahsap',(.36,.21,.11),pur=.6,fn=tk);M('dos','deri',(.74,.72,.68),pur=.5,kir=.1);M('dos2','deri',(.42,.03,.03),pur=.5)
T=Tasit('surat_teknesi',None);D=T.D;h=TK.govde('govde_b',.045);D.append(h);D+=TK.kupeste(-3.14,2.79,'siyah',.05,.055,.0,-.01,30)
zu=lambda y:TK.kup(y)[1]
# ön güverte + oturma havuzu
D.append(TK.guverte(-3.13,-1.02,lambda y:zu(y)-.01,'beyaz',.02,14,.06,8));D.append(TK.guverte(-1.4,2.76,.42,'tik',.03,12,0,2))
for q in(-1,1): # yan güverte pervazı ve iç yan
    G=[];
    for y in np.linspace(-1.05,2.76,14): b,z=TK.kup(y);G.append([(q*(b-.01),y,z-.005),(q*(b-.20),y,z+.012),(q*(b-.215),y,z-.03),(q*(b-.22),y,.42)])
    D.append(yuzey(G,'beyaz',.0 or .008))
D.append(TK.guverte(2.35,2.78,lambda y:zu(y),'beyaz',.02,3,.01,4));D.append(kut((1.75,.03,.55),(0,2.36,.69),'beyaz',.01))
D.append(yuzey([[(x,-1.03+.05*x*x,.42),(x,-1.03+.05*x*x,zu(-1.03)+.055*(1-x*x)-.0)] for x in np.linspace(-.88,.88,7)],'beyaz',.02))
# konsollar, direksiyon, cam
for q in(-1,1): D.append(yan(yv([(-1.04,.42),(-1.04,1.10),(-.86,1.14),(-.66,.98),(-.62,.42)],.05),q*.28,q*.86,'beyaz',pah=.01))
D.append(kut((.44,.03,.16),(.57,-.775,1.06),'camk',.01,rot=(-50,0,0)));D+=[sil(.045,.02,(.57+k*.12,-.755,1.072),'krom',14,'y',rot=(-50,0,0)) for k in(-1,0,1)];D.append(direksiyon((.57,-.60,.96),35,.16,'siyah'));D+=[boru([(.80,-.70,1.02),(.80,-.62,1.14)],.012,'krom',6),kure(.022,(.80,-.62,1.15),'siyah',8)]
def cp(u,v): return (u*(.90-.05*v),-1.06+.50*u**4+.10*u*u+v*.30,1.10-.03*u*u+.02+v*.32)
T.CM.append(yuzey([[cp(u,v) for v in np.linspace(0,1,4)] for u in np.linspace(-1,1,17)],'cam',.006));D.append(boru([cp(u,1) for u in np.linspace(-1,1,17)],.013,'krom',6));D.append(boru([cp(u,0) for u in np.linspace(-1,1,17)],.014,'krom',6));D+=[boru([cp(u,v) for v in(0,.5,1)],.010,'krom',6) for u in(-1,-.36,.36,1)]
# koltuklar: iki kova, arka kanepe, ön minderler
for x in(.57,-.57):
    s=koltuk((0,0,0),'dos',g=.50,h=.40,ic='beyaz');koy(s,(x,.22,.43));D.append(s)
D.append(kut((1.66,.52,.12),(0,2.04,.80),'dos',.05,seg=3));D.append(kut((1.66,.14,.38),(0,2.30,.98),'dos',.05,seg=3));D.append(kut((1.60,.46,.32),(0,2.05,.58),'beyaz',.02))
for x in(-.55,0,.55): D.append(kut((.03,.50,.128),(x,2.04,.80),'dos2',.012))
for q in(-1,1):
    D.append(kut((.62,1.1,.05),(q*.34,-1.72,zu(-1.7)+.055),'dos',.022,seg=2,rot=(1,q*5,0)));D+=korkuluk([(q*max(.05,TK.kup(y)[0]-.07),y,TK.kup(y)[1]) for y in np.linspace(-3.0,-1.3,10)],.17,'krom',.55,.011,())
    for y in(-2.75,-.6,2.55): b,z=TK.kup(y);D+=[sil(.012,.05,(q*(b-.09),y+k,z+.03),'krom',6) for k in(-.04,.04)]+[sil(.011,.17,(q*(b-.09),y,z+.055),'krom',6,'y')]
    D.append(kut((.05,.07,.045),(q*.13,-2.93,1.20),'stop' if q>0 else 'far',.012))
# bas çıpa makarası, arka platform, merdiven, motor
D.append(sil(.03,.08,(0,-3.10,1.18),'krom',10,'x'))
for q in(-1,1): D.append(kut((.62,.42,.05),(q*.70,2.98,.44),'tik',.012));D.append(kut((.03,.36,.09),(q*.70,2.95,.38),'beyaz',0))
D+=[boru([(x,3.16,.46),(x,3.20,.10)],.012,'krom',6) for x in(-.84,-.56)]+[sil(.012,.28,(-.70,3.17+k*.012,.36-k*.12),'krom',6,'x') for k in(0,1,2)]
D.append(zlf([(.84,3.02,.10,.16,3),(.90,3.05,.19,.27,3),(1.10,3.06,.20,.30,3),(1.28,3.05,.185,.28,2.8),(1.40,3.02,.13,.20,2.6),(1.43,3.0,.06,.10,2.4)],'siyah',18));D.append(kut((.30,.62,.03),(0,3.06,1.02),'krom',.004)) if 0 else 0
D.append(zlf([(.84,3.06,.075,.17,3),(.55,3.08,.06,.14,2.6),(.30,3.09,.05,.13,2.4),(.12,3.10,.045,.12,2.4)],'siyah',14));D.append(kut((.24,.40,.018),(0,3.14,.16),'siyah',.006));D.append(ylf([(2.86,.08,.01,.01,2),(2.95,.08,.055,.055,2),(3.15,.08,.06,.06,2),(3.27,.08,.045,.045,2)],'siyah',14));D.append(kut((.016,.20,.16),(0,3.08,-.04),'siyah',.005));D.append(kut((.24,.16,.30),(0,2.85,.86),'siyah',.02))
D.append(kut((.10,.30,.07),(0,2.62,1.03),'siyah',.02)) if 0 else 0
pr=[sil(.035,.10,(0,0,0),'alum',10,'y')]
for i in range(3):
    a=i*2*PI/3;pr.append(yuzey([[(math.cos(a+t+.28*r/.16*k)*r,.03*k*2-.0,math.sin(a+t+.28*r/.16*k)*r) for k in(-.8,.8)] for r,t in((.03,0),(.09,.10),(.14,.24),(.165,.40))],'alum',.006))
prv=ek_pisir(T,'pervane',pr,(0,0,0),512);prv.location=(0,3.33,.08)
T.bitir(30000,cam=((.35,.42,.42),.22,.03),yakin=[((40,20),(0,-1.4,.8),1.7),((205,25),(0,1.4,.8),1.8)])
