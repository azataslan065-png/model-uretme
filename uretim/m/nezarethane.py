import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
def dv(P,N,q):
    x,y,z=P.T;b=(z>.05)*(z<1.25)*(np.abs(N[:,2])<.5);q['c']=np.where((b)[:,None]>0,np.array([.20,.29,.26]),np.array([.58,.57,.51]))*(1+(q['n1']-.5)*.3+(q['n2']-.5)*.12)[:,None];s=yum(.68,.76,gur(P,[4,4,4],5,9));q['c']=kar(q['c'],np.array([.42,.40,.36]),s*.8);q['h']=q['h']-s*.0015;q['r']=.6+.2*(z>1.25)+s*.2;pa=yum(.5,.85,gur(P,[3,3,.6],4,2))*yum(2.4,.3,z);q['c']=kar(q['c'],np.array([.10,.085,.06]),pa*.35);return q
M('duvar','beton',(.6,.6,.55),kir=.5,fn=dv);M('zem','beton',(.24,.235,.22),kir=.5);M('demir','boya',(.11,.13,.14),pur=.45,kir=.4,esk=.5);M('ahs','ahsap',(.28,.17,.09),pur=.6,kir=.5,eks='x');M('celik','metal',(.55,.56,.56),pur=.35,kir=.4);M('led','isik',(.85,.85,.75),isik=(.8,.8,.65));M('yat','kumas',(.16,.19,.24),ip=400)
T=Tasit('nezarethane',None);D=T.D;W,L,H=1.5,1.6,2.7
D+=[kut((2*W+.3,2*L+.3,.10),(0,0,.05),'zem',.008),kut((2*W+.3,.15,H),(0,L+.075,H/2+.10),'duvar',.01),kut((2*W+.3,2*L+.3,.12),(0,0,H+.16),'duvar',.01)]
D.append(kut((.15,2*L,H),(-W-.075,0,H/2+.10),'duvar',.01));sd=kut((.15,2*L,H),(W+.075,0,H/2+.10),'duvar',.01);bol(sd,kut((.4,.8,.45),(W+.075,.6,2.25),'duvar',0));D.append(sd);D+=[sil(.013,.45,(W+.075,.6+k*.13,2.25),'demir',7) for k in(-2,-1,0,1,2)]
# ön parmaklık + kapı (ayrı parça, sürgülü değil menteşeli)
y=-L+.0;D+=[kut((2*W,.05,.07),(0,y,z),'demir',.006) for z in(.135,1.35,H+.06)]
for x in np.arange(-W+.06,W,.115):
    if not(.30<x<1.22): D.append(sil(.0125,H-.05,(x,y,H/2+.10),'demir',7,kapak=False))
D+=[kut((.06,.06,H),(x,y,H/2+.10),'demir',.005) for x in(.27,1.25)]+[kut((.98,.06,.06),(.76,y,2.20),'demir',.005)]+[sil(.0125,H-2.2,(x,y,(H+2.32)/2),'demir',7,kapak=False) for x in np.arange(.36,1.2,.115)]
K=[kut((.045,.04,2.02),(x,y-.045,1.16),'demir',.005) for x in(.325,1.195)]+[kut((.90,.04,.05),(.76,y-.045,z),'demir',.005) for z in(.17,1.20,2.15)]+[sil(.0115,1.95,(x,y-.045,1.16),'demir',7,kapak=False) for x in np.arange(.43,1.15,.11)]+[kut((.16,.07,.24),(1.13,y-.05,1.15),'celik',.01),sil(.012,.03,(1.13,y-.095,1.12),'siyah',8,'y'),boru([(1.04,y-.10,1.02),(1.04,y-.13,1.04),(1.04,y-.13,1.26),(1.04,y-.10,1.28)],.010,'celik',6),kut((.30,.09,.025),(.76,y-.06,1.02),'demir',.004)]+[sil(.018,.10,(.30,y-.045,z),'celik',8) for z in(.4,1.9)]
kp=ek_pisir(T,'kapi',K,(.30,y-.045,0),1024);kp.rotation_euler=(0,0,math.radians(-42))
# ranza bankı, yatak, lavabo-klozet, havalandırma, lamba
D+=[kut((.62,2.7,.05),(-W+.32,.15,.52),'ahs',.008)]+[kut((.05,.5,.05),(-W+.28,q,.47),'demir',0) for q in()]+[boru([(-W+.02,q,.28),(-W+.55,q,.49)],.014,'demir',5) for q in(-1.0,.2,1.3)]+[kut((.56,1.8,.07),(-W+.32,.5,.58),'yat',.03,seg=2),kut((.42,.30,.08),(-W+.32,1.22,.65),'yat',.035,seg=2)]
D+=[torna([(.12,0),(.13,.05),(.16,.30),(.19,.40),(.19,.42),(.14,.42),(.09,.32),(0,.28)],'celik',18,(W-.35,L-.30,.10),ust=False),kut((.40,.24,.9),(W-.35,L-.12,.55),'celik',.02),torna([(.14,1.02),(.13,1.03),(.10,.95),(0,.93)],'celik',14,(W-.35,L-.14,0),alt=False,ust=False),boru([(W-.35,L-.04,1.0),(W-.35,L-.05,1.14),(W-.35,L-.13,1.13)],.010,'krom',6)]
D+=[kut((.30,.02,.20),(-.4,L-.005,2.45),'celik',.004)]+[kut((.26,.026,.012),(-.4,L-.008,2.38+i*.03),'siyah',0) for i in range(5)]+[kut((.5,.18,.06),(0,.2,H+.07),'celik',.01),kut((.44,.13,.02),(0,.2,H+.035),'led',0)]
T.bitir(8000,dilim=1.8,pahr=.004,yakin=[((28,14),(0,-1.,1.4),2.1),((-25,10),(0,0,1.),1.5)])
