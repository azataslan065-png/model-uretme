import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
def ust(P,N,q):
    x,y=P[:,0],P[:,1];d=np.minimum(np.abs((x+4)%1.6-0),np.abs((x+4)%1.6-1.6));d=np.minimum(d,np.abs(y-.35));ek=np.exp(-(d/.003)**2)*(N[:,2]>.5);return dict(c=q['c']*(1-.6*ek)[:,None]*(.8+q['n2']*.4)[:,None],h=q['h']-ek*.002)
M('sahne','boya',(.022,.023,.027),pur=.42,fn=ust,esk=.25);M('yan','boya',(.032,.034,.040),pur=.5);M('metal','metal',(.55,.56,.58),pur=.33);M('serit','isik',(1,.78,.42),isik=(1.,.66,.28));M('pano','boya',(.040,.055,.12),pur=.4,esk=.05);M('koyu','plastik',(.02,.02,.022),pur=.5);M('makine','boya',(.05,.05,.055),pur=.4);M('sari','boya',(.7,.45,.03),pur=.4)
I=[]
I.append(kut((8,2.36,.60),(0,.32,.30),'yan',.012));I.append(kut((7.98,2.36,.03),(0,.32,.600-.0+.0),'sahne',.006)) if 0 else None
def blok(w,y0,y1,z0,z1):
    L=[kut((w,y1-y0,z1-z0-.03),(0,(y0+y1)/2,(z0+z1-.03)/2),'yan',.008),kut((w+.03,y1-y0+.015,.03),(0,(y0+y1)/2-.0075,z1-.015),'sahne',.006)];return L
for o in I: bpy.data.objects.remove(o)
I=[]
I+=blok(7.97,-.86,1.50,0,.60)+blok(4.6,-1.18,-.861,0,.40)+blok(4.6,-1.485,-1.181,0,.20)
I.append(kut((7.6,.014,.045),(0,-.868,.50),'serit',0))
for s in(-1,1): I.append(kut((1.55,.014,.03),(s*3.1,-.868,.10),'serit',0))
for y,z in((-1.188,.305),(-1.492,.105)): I.append(kut((4.3,.012,.022),(0,y,z),'serit',0))
for x in(-3.0,-2.35,2.35,3.0,-3.65,3.65): I.append(kut((.03,.010,.34),(x,-.864,.29),'metal',0))
# arkada kavisli boş pano + kasnak + dikmeler
R=9.;an=np.linspace(-.40,.40,22);f=lambda a,r,z:(r*math.sin(a),1.36-R+0+r*math.cos(a)*1,z)
yk=lambda a,r,z:(r*math.sin(a),1.28+ (R-r)*-1*0+(1-math.cos(a))*-R*.55+(r-R),z)
I.append(yuzey([[yk(a,R,z) for z in(.68,1.4,2.2,3.05)] for a in an],'pano',.03,aci=60))
for z in(.66,3.07): I.append(boru([yk(a,R+.0,z) for a in an],1,'metal',profil=[(-.035,-.03),(.035,-.03),(.035,.03),(-.035,.03)],yukari=(0,0,1)))
for a in(an[0],an[-1]): I.append(boru([yk(a,R,.6),yk(a,R,3.10)],1,'metal',profil=[(-.03,-.035),(.03,-.035),(.03,.035),(-.03,.035)],yukari=(0,1,0)))
for a in(-.30,-.1,.1,.30):
    x,y,_=yk(a,R+.07,0);I.append(boru([(x,y,.6),(x,y,2.9)],.028,'metal',8));yy=min(y+.30,1.44);I.append(boru([(x,yy,.6),(x,y,1.9)],.02,'metal',6))
# konfeti makineleri: sahnede ön iki köşe
for s in(-1,1):
    x=s*3.55;y=-.45;I+=[kut((.36,.30,.24),(x,y,.735),'makine',.012,seg=2),kut((.40,.34,.03),(x,y,.616),'koyu',.006)]
    for k in(-1,1): I.append(torna([(.052,0),(.052,.34),(.060,.345),(.060,.375),(.046,.375),(.046,.10),(0,.10)],'koyu',14,(x+k*.085,y-.01,.82),(28,s*-14,0)))
    for k in(-1,1): I.append(boru([(x+k*.19,y,.76),(x+k*.21,y,.80),(x+k*.21,y,.88)],.010,'metal',6))
    I.append(sil(.022,.012,(x-.08,y-.155,.77),'sari',10,'y'));I.append(kut((.09,.008,.05),(x+.07,y-.153,.75),'metal',0))
    I.append(boru(egri([(x,y+.15,.70),(x+s*.02,y+.35,.61),(x-s*.10,y+.8,.61),(x-s*.2,1.2,.61)],4),.010,'koyu',6))
g=birles(I,'podyum');pisir('saha_podyum','podyum',[g],2048,.005,isikguc=5);bitir('saha_podyum','saha',4000,gor=((25,12),(205,16)),yakin=[((15,8),(3.0,-.6,.7),1.0)])
