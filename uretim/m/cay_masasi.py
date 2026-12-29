import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
def mrf(P,N,q): return q
M('mermer','mermer',(.70,.69,.66),pur=.25);M('dokum','metal',(.030,.032,.034),pur=.55,kir=.4,esk=.2);M('hasir','orgu',(.45,.30,.15),kir=.3);M('ahs','ahsap',(.30,.16,.07),pur=.5,kir=.3);M('tabak','plastik',(.80,.79,.76),pur=.15,fn=lambda P,N,q:(q.__setitem__('c',np.where(((np.hypot(P[:,0]-np.where(P[:,0]>0,.15,-.15),P[:,1]-np.where(P[:,0]>0,.05,-.06))>.041)&(np.hypot(P[:,0]-np.where(P[:,0]>0,.15,-.15),P[:,1]-np.where(P[:,0]>0,.05,-.06))<.046))[:,None],np.array([.55,.02,.02]),q['c'])),q)[1])
M('seker','boya',(.85,.85,.83),pur=.6)
T=Tasit('cay_masasi',None);D=T.D
D+=[torna([(0,.725),(.29,.725),(.298,.733),(.298,.747),(.29,.755),(0,.755)],'mermer',40),torna([(.302,.720),(.306,.722),(.306,.752),(.302,.754),(.298,.752),(.298,.722)],'krom',40,alt=False,ust=False),torna([(.10,.725),(.09,.712),(.035,.70),(.026,.66),(.032,.60),(.024,.55),(.024,.30),(.034,.25),(.028,.20),(.045,.14),(.05,.10)],'dokum',18,aci=60)]
for i in range(3): a=i*2*PI/3+.5;c,s=math.cos(a),math.sin(a);D.append(boru(egri([(c*.03,s*.03,.16),(c*.10,s*.10,.14),(c*.18,s*.18,.06),(c*.25,s*.25,.018)],4),[.022]*4+[.018]*4+[.016]*4+[.014],'dokum',8));D.append(sil(.026,.018,(c*.25,s*.25,.009),'dokum',12,pah=.004))
# tabureler (hasır oturaklı kürsü)
def tabure(p,yon):
    L=[];h=.42;w=.155
    for a in(-1,1):
        for b in(-1,1): L.append(boru([(a*(w+.02),b*(w+.02),0),(a*w,b*w,h+.01)],[.016,.018],'ahs',8))
    for z,o in((.15,0),(.24,1)):
        for q in(-1,1): L.append(sil(.010,2*w,(0,q*(w+.008),z) if o else (q*(w+.008),0,z),'ahs',7,'x' if o else 'y'))
    for q in(-1,1): L+=[sil(.015,2*w,(0,q*w,h-.015),'ahs',8,'x'),sil(.015,2*w,(q*w,0,h-.015),'ahs',8,'y')]
    L.append(yuzey([[(x,y,h+.006-.014*(1-(x/w)**2)*(1-(y/w)**2)) for y in np.linspace(-w,w,7)] for x in np.linspace(-w,w,7)],'hasir',.022,aci=80));return koy(birles(L),p,(0,0,yon))
D+=[tabure((-.50,.0,0),8),tabure((.50,.02,0),-14)]
# ince belli bardaklar + tabak + kaşık + şeker
pr=[(.0,.0),(.0185,.001),(.0215,.006),(.0225,.016),(.0195,.030),(.0165,.043),(.0175,.056),(.0225,.072),(.0245,.082)];ic=[(.0,.007),(.016,.008),(.019,.016),(.0170,.030),(.0142,.043),(.0152,.056),(.0195,.070)]
cay=[]
for x,y,yn in((-.15,-.06,20),(.15,.05,200)):
    D.append(torna([(0,.757),(.022,.757),(.026,.762),(.050,.768),(.056,.774),(.054,.775),(.028,.766),(.024,.7635),(0,.7635)],'tabak',28,(x,y,0),aci=70));b=(x,y,.764)
    g=torna(pr+[(.0236,.0822),(.0214,.072)]+[(r,z) for r,z in ic[::-1][1:]],'cam',24,b,aci=80);T.CM.append(g);cay.append(torna(ic+[(0,.070)],'cay',20,b,aci=60))
    a=math.radians(yn);D.append(boru([(x+math.cos(a)*.036,y+math.sin(a)*.036-.0,.7735),(x+math.cos(a)*.036+math.sin(a)*.05,y+math.sin(a)*.036-math.cos(a)*.05,.7785)],.0016,'krom',5));D.append(kure(.007,(x+math.cos(a)*.036,y+math.sin(a)*.036,.7735),'krom',8,(1,1.4,.35)))
    for k in(0,1): D.append(kut((.016,.011,.010),(x-math.cos(a)*.036+k*.004,y-math.sin(a)*.036+k*.013,.774),'seker',.001,rot=(0,0,yn+k*20)))
D+=[torna([(0,.756),(.030,.756),(.042,.785),(.044,.80),(.041,.80),(.036,.782),(0,.770)],'krom',20,(.02,.16,0),aci=60)]+[kut((.016,.016,.012),(.02+dx,.16+dy,.782+dz),'seker',.0015,rot=(10*dx*100,0,40*dy*100)) for dx,dy,dz in((-.012,0,0),(.012,.008,0),(0,-.014,.002),(.004,.006,.012))]
c=birles(cay,'cay');mt=cammat('cay',(.165,.0095,.0012),.985,.03);boya_(c,'cam');c.data.materials[0]=mt;c.name='cay'
T.bitir(8000,cam=((.35,.37,.37),.05,.02),pahr=.0015,yakin=[((20,28),(0,0,.78),.30),((60,14),(-.3,0,.35),.5)])
