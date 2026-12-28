import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
def gf(P,N,q):
    x,y,z=P.T;v=np.where(np.abs(N[:,0])>.5,y,x);q['h']=cz(q['h'],((v+9)/.5%1-.5)*.5,(np.abs(N[:,2])<.5)*(z<.95),.004,.004);return q
M('yesil','boya',(.025,.16,.11),pur=.35,kir=.4,esk=.15,fn=gf);M('krem','boya',(.72,.68,.58),pur=.4,kir=.35)
def tn(P,N,q): q['c']=np.where(((np.floor(P[:,0]/.22+20)%2)==0)[:,None],np.array([.03,.22,.14]),np.array([.78,.76,.70]));return q
M('tente','kumas',(.1,.4,.2),ip=500,fn=tn);M('ahs','ahsap',(.36,.22,.11),pur=.5)
def ren(P,N,q):  # raflardaki ürün kutuları: konuma göre renk
    x,y,z=P.T;i=np.floor(x/.075+100);j=np.floor(z/.02*0+z/.33+50);h=np.modf(np.sin(i*12.9898+j*78.233)*43758.5453)[0];h=np.abs(h);C=np.array([[.55,.03,.03],[.70,.45,.03],[.03,.16,.42],[.05,.30,.10],[.72,.70,.66],[.45,.10,.30],[.75,.28,.03]]);q['c']=C[(h*7).astype(int)%7]*(1-.25*(np.abs((x/.075)%1-.5)>.46))[:,None];b=(np.abs((z%.33)-.17)<.02);q['c']=np.where(b[:,None],q['c']*.4+.4,q['c']);return q
M('urun','plastik',(.5,.5,.5),pur=.45,fn=ren);M('dergi','kumas',(.6,.6,.6),ip=900,fn=lambda P,N,q:(q.__setitem__('c',np.array([[.55,.05,.05],[.05,.2,.45],[.7,.6,.1],[.65,.65,.62],[.1,.35,.2],[.5,.2,.45]])[(np.abs(np.modf(np.sin(np.floor(P[:,0]/.24+50)*12.98+np.floor(P[:,2]/.31+50)*78.2)*43758.5)[0])*6).astype(int)%6]*(.75+.5*gur(P,[14,14,14],3,2))[:,None]),q)[1])
M('icl','isik',(.8,.75,.6),isik=(.65,.55,.38))
T=Tasit('bufe',None);D=T.D;W,L=1.5,1.05   # yarı genişlik, yarı derinlik
D+=[kut((2*W+.10,2*L+.10,.12),(0,0,.06),'sasi',.01),kut((2*W,.06,.86),(0,-L,.55),'yesil',.01),kut((2*W,.06,2.35),(0,L,1.28),'yesil',.01)]
for q in(-1,1): D+=[kut((.06,2*L,.86),(q*W,0,.55),'yesil',.01),kut((.06,2*L,.40),(q*W,0,2.27),'yesil',.01),kut((.09,.09,2.36),(q*W,-L,1.30),'yesil',.01),kut((.09,.09,2.36),(q*W,L,1.30),'yesil',.01)]
D+=[kut((2*W,.06,.40),(0,-L,2.27),'yesil',.01),kut((2*W+.36,2*L+.36,.10),(0,0,2.52),'krem',.03,seg=2),kut((2*W+.10,2*L+.10,.16),(0,0,2.62),'yesil',.04,seg=2)]
# tezgâh, pencere kayıtları, camlar
D+=[kut((2*W+.12,.46,.05),(0,-L-.10,1.0),'ahs',.012),kut((2*W-.1,.40,.04),(0,-L+.26,1.0),'ahs',.008)]
for q in(-1,1): D+=[kut((.05,.05,1.10),(q*.55,-L,1.53),'krem',.006)];T.CM+=[kut((.86,.012,1.06),(q*1.0,-L,1.53),'cam',0),kut((.012,1.96,1.06),(q*W,0,1.53),'cam',0)];D+=[kut((.05,.05,1.1),(q*W,.0,1.53),'krem',.006)]
D+=[kut((2*W,.05,.05),(0,-L,2.05),'krem',.006)]
# iç raflar + ürünler
for z in(.62,.95,1.28,1.61,1.94):
    D.append(kut((2*W-.10,.30,.02),(0,L-.19,z),'krem',.002))
    for a,b in((-1.42,-.52),(-.46,.44),(.50,1.42)): h=.20+.05*((z*10+a*7)%1);D.append(kut((b-a,.20,h),((a+b)/2,L-.20,z+.01+h/2),'urun',.004))
D+=[kut((2*W-.1,2*L-.1,.02),(0,0,.13),'zemin',0),kut((1.1,.10,.03),(0,0,2.45),'icl',.005),kut((.30,.26,.16),(.25,-L+.26,1.10),'ic2',.02),kut((.24,.02,.14),(.25,-L+.37,1.24),'camk',.01,rot=(20,0,0))]
# tezgâh üstü: sakız kutuları; ön dergi askıları; yan
for i in range(6): x=-1.35+i*.13;D.append(kut((.11,.20,.09),(x,-L+.24,1.065),'urun',.004))
for i in range(4): D.append(torna([(.07,0),(.075,.02),(.075,.17),(.05,.20),(.05,.22),(0,.22)],'far' if 0 else 'krom',14,(.85+i*.17,-L+.25,1.02)))
for r,z in enumerate((.72,.41)): D.append(kut((2.4,.05,.27),(0,-L-.07,z),'dergi',.0,rot=(-10,0,0)));D.append(sil(.008,2.5,(0,-L-.13,z-.06),'krom',6,'x'))
# tente
D.append(yuzey([[(x,-L-.02-t*1.05,2.36-.42*t-.05*math.sin(t*PI)) for t in np.linspace(0,1,5)] for x in np.linspace(-1.62,1.62,12)],'tente',.012));D.append(yuzey([[(x,-L-1.07,1.945),(x,-L-1.075,1.80+.03*abs(math.sin((x+1.62)/.22*PI)))] for x in np.linspace(-1.62,1.62,60)],'tente',.008))
D+=[boru([(q*1.50,-L-.02,1.78),(q*1.50,-L-1.0,1.95)],.012,'krom',6) for q in(-1,1)]+[sil(.016,3.2,(0,-L-1.05,1.945),'krom',8,'x')]
# arka kapı, menfez, klima
D+=[kut((.80,.03,1.95),(.75,L+.035,1.12),'yesil',.012),kut((.03,.04,.14),(.44,L+.06,1.15),'krom',.006),kut((.80,.28,.55),(-.75,L+.18,1.75),'krem',.03,seg=2),torna([(.03,.0),(.22,.0),(.22,.02),(.20,.02)],'siyah',20,(-.88,L+.325,1.75),(-90,0,0)),kut((.6,.05,.03),(-.75,L+.15,1.46),'sasi',.0)]
T.bitir(8000,cam=((.55,.62,.62),.18,.04),pahr=.004,yakin=[((20,5),(0,-1,1.4),1.5)])
