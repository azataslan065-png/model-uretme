import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
def ku(P,N,q):
    c,h=q['c'],q['h'];z=P[:,2];x,y=P[:,0],P[:,1]
    for z0 in(.035,): h=h-np.exp(-((z-z0)/.0018)**2)*.001
    return dict(c=c,h=h+(gur(P,(9,9,16),3,5)-.5)*.007)
M('kumas','kumas',onalti('b80f14'),ip=1400,fn=ku,kir=.25);M('serit','kumas',(.028,.028,.032),ip=1900);M('fermuar','metal',(.42,.42,.44),pur=.4);M('plastik','plastik',(.025,.025,.027),pur=.4);M('biye','kumas',(.045,.045,.05),ip=2200)
I=[]
def ybox(a,b,c,p,mat,r=.03,n=3,sis=.0):
    """yastıksı kutu"""
    ks=[];
    for t,k in((-1,.90),(-.90,.985),(-.45,1+sis),(0,1+sis*1.3),(.45,1+sis),(.90,.985),(1,.90)):
        L=[];rr=r
        for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
            for q in np.linspace(0,90,n): 
                w=math.radians(a0+q);L.append((p[0]+k*(sx*(a/2-rr)+rr*math.cos(w)),p[1]+k*(sy*(b/2-rr)+rr*math.sin(w)),p[2]+t*c/2))
        ks.append(L)
    return loft(ks,mat,aci=75)
I.append(ybox(.40,.262,.268,(0,0,.138),'kumas',.045,3,.02))
for s in(-1,1): I.append(ybox(.054,.19,.17,(s*.222,0,.095),'kumas',.022,2,.03));I.append(boru([(s*.2505,-.070,.150),(s*.2515,0,.152),(s*.2505,.070,.150)],.0035,'biye',4))
I.append(ybox(.27,.044,.15,(0,-.148,.095),'kumas',.018,2,.03))
# fermuarlar: üst çevresi ve ön cep
def halka(a,b,r,z,n=4): 
    L=[]
    for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for q in np.linspace(0,90,n): w=math.radians(a0+q);L.append((sx*(a/2-r)+r*math.cos(w),sy*(b/2-r)+r*math.sin(w),z))
    return L
I.append(boru(halka(.411,.271,.047,.222),1,'biye',kapali=True,profil=[(-.0085,-.002),(.0085,-.002),(.0085,.003),(-.0085,.003)],yukari=None,aci=60));I.append(boru(halka(.4155,.2755,.049,.222),.0022,'fermuar',4,kapali=True))
I.append(kut((.010,.006,.026),(.07,-.1425,.210),'fermuar',.001));I.append(boru([(-.115,-.169,.157),(0,-.172,.158),(.115,-.169,.157)],.003,'fermuar',4));I.append(kut((.008,.005,.022),(.10,-.174,.147),'fermuar',0))
# tutma ve omuz askısı
I.append(boru(egri([(-.085,0,.268),(-.080,0,.292),(-.045,0,.309),(.045,0,.309),(.080,0,.292),(.085,0,.268)],2),1,'serit',profil=[(-.015,-.003),(.015,-.003),(.015,.003),(-.015,.003)],yukari=(0,1,0) if 0 else None))
for s in(-1,1): I.append(boru(egri([(s*.236,-.016,.186),(s*.248,-.016,.200),(s*.248,.016,.200),(s*.236,.016,.186)],1),.003,'fermuar',4));I.append(kut((.012,.040,.045),(s*.214,0,.196),'serit',.002))
A=egri([(-.246,0,.200),(-.248,.040,.245),(-.205,.128,.262),(-.13,.142,.205),(-.04,.146,.120),(.03,.146,.112),(.12,.142,.165),(.205,.128,.258),(.248,.040,.245),(.246,0,.200)],3)
Yn=np.stack([A[:,0]*.9*(np.abs(A[:,0])>.17),np.where(np.abs(A[:,0])<.24,.25,.05),np.where(np.abs(A[:,0])>.19,.12,0)],1)
I.append(boru(A,1,'serit',profil=[(-.017,-.002),(.017,-.002),(.017,.002),(-.017,.002)],yukari=Yn,aci=70));I.append(kut((.075,.012,.045),(0,.150,.112),'plastik',.004,rot=(0,0,0)))
g=birles(I,'canta');pisir('saha_saglik_canta','canta',[g],1024,.003);bitir('saha_saglik_canta','saha',1500,gor=((30,14),(210,22)),yakin=[((25,12),(.05,-.1,.18),.12)])
