import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
def gf(P,N,q):
    x,y,z=P.T;pa=yum(.50,.85,gur(P,[3,3,.8],5,4))*yum(1.2,.2,z);q['c']=kar(q['c'],np.array([.05,.045,.03]),pa*.6);s=yum(.70,.76,gur(P,[9,9,9],5,9))*yum(.05,.35,q['kn']+.8*yum(.35,.22,z)+.25*gur(P,[2,2,2],3,1));q['c']=kar(q['c'],np.array([.16,.062,.022])*(.7+.8*gur(P,[60,60,60],3,2))[:,None],s*.85);q['r']=np.clip(q['r']+s*.3+pa*.2,0,1);return q
M('yesil','boya',(.018,.16,.06),pur=.45,kir=.7,esk=.45,fn=gf);M('galv','metal',(.42,.43,.43),pur=.5,kir=.8,esk=.4)
T=Tasit('cop_konteyneri',None);D=T.D
def hal(w,d,z,r=.06): return [(x,y,z) for x,y in yv([(-w,-d),(w,-d),(w,d),(-w,d)],r,2)]
D.append(loft([hal(.56,.40,.22),hal(.565,.405,.26),hal(.66,.50,1.10),hal(.69,.53,1.105),hal(.69,.53,1.16),hal(.645,.485,1.16),hal(.55,.39,.30)],'yesil',kapak=True,aci=35))
for q in(-1,1):
    for x in(-.42,-.14,.14,.42): D.append(boru([(x*.88,q*.408,.30),(x,q*.497,1.08)],1,'yesil',profil=[(-.022,-.012),(.022,-.012),(.016,.014),(-.016,.014)],yukari=(0,q,0)))
    for y in(-.2,.2): D.append(boru([(q*.572,y*.85,.30),(q*.655,y,1.08)],1,'yesil',profil=[(-.022,-.012),(.022,-.012),(.016,.014),(-.016,.014)],yukari=(q,0,0)))
    D+=[sil(.022,.12,(q*.76,0,1.06),'galv',12,'x'),sil(.032,.014,(q*.82,0,1.06),'galv',12,'x'),kut((.03,.16,.13),(q*.69,0,1.05),'yesil',.006)]
    D.append(boru([(q*.70,-.30,.86),(q*.755,-.28,.88),(q*.755,.28,.88),(q*.70,.30,.86)],.013,'galv',8))
# kapak: bombeli, hafif aralık
kp=yuzey([[(x,.55*math.cos(a)-.0,1.17+.20*math.sin(a)) for a in np.linspace(0,PI,10)] for x in(-.70,-.69,-.35,0,.35,.69,.70)],'yesil',.012);D.append(kp)
for q in(-1,1): D.append(yan([(.55*math.cos(a),1.17+.20*math.sin(a)) for a in np.linspace(0,PI,12)],q*.685,q*.70,'yesil'))
for x in(-.35,0,.35): D.append(boru([(x,.555*math.cos(a),1.175+.205*math.sin(a)) for a in np.linspace(.1,PI-.1,9)],1,'yesil',profil=[(-.02,-.004),(.02,-.004),(.014,.014),(-.014,.014)],yukari=(0,0,1)))
D+=[sil(.013,1.30,(0,-.585,1.16),'galv',8,'x')]+[kut((.03,.05,.03),(x,-.565,1.16),'galv',.004) for x in(-.6,0,.6)]+[sil(.018,1.30,(0,.555,1.175),'galv',8,'x')]
def tk_(p,f):
    x,y=p;L=[kut((.10,.12,.012),(x,y,.215),'galv',.003),torna([(.03,-.022),(.085,-.024),(.10,-.016),(.10,.016),(.085,.024),(.03,.022)],'lastik',20,(x,y+.02,.10),(0,90,0)),sil(.035,.056,(x,y+.02,.10),'galv',12,'x'),sil(.010,.075,(x,y+.02,.10),'galv',8,'x')]+[yan([(y-.05,.21),(y+.05,.21),(y+.045,.08),(y-.005,.08)],x+k*.034,x+k*.040,'galv') for k in(-1,1)]
    if f: L.append(kut((.07,.07,.012),(x,y-.10,.13),'stop',.004,rot=(20,0,0)))
    return L
for a in(-1,1):
    for b in(-1,1): D+=tk_((a*.44,b*.30),b<0)
D+=[sil(.03,.02,(.45,-.44,.45),'siyah',12,'y'),kut((.30,.004,.10),(0,-.462,.78),'yans' if 'yans' in MATS else 'stop',.0,rot=(-6,0,0))]
T.bitir(8000,pahr=.003,yakin=[((40,15),(0,0,.7),.85)])
