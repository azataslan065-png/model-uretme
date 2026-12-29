import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('doktor',1.70,'female',yas=39,kas=.5,kilo=.47,boy=.5,ek={'cheek/l-cheek-bones-incr':.3,'cheek/r-cheek-bones-incr':.3});temel(s)
def ob(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.05;q['h']=cizgi(cizgi(q['h'],s.ag('onluk','kol',P)-.03),s.ag('onluk','etek',P)-.022);dn=s.ag('onluk','etek',P);t,k=s.kolT(P)
    q=cep(q,x-.115,z-s.omuz[1]+.155,.046,.056,on*~k);
    for sx in(-1,1): q=cep(q,x*sx-.140,z-s.hip+.045,.066,.080,on*~k)
    return q
def ib(P,N,q): q['h']=cizgi(q['h'],s.ag('bluz','yaka',P)-.016);return q
M('beyaz','kumas',(.74,.75,.75),ip=1300,kivrim=.005,fn=ob,kir=.05);M('bluzm','kumas',(.13,.30,.36),ip=1800,kivrim=.004,fn=ib,kir=.04);M('pantm','kumas',(.030,.034,.046),ip=1300,kivrim=.005,fn=pantolon_boya(s,False),kir=.08);M('ykm','kumas',(.74,.75,.75),ip=1300,kir=.05)
M('ayk','deri',(.55,.54,.52),pur=.45,fn=s.ayk_boya('duz',g=(.5,.5,.5),tb=(.6,.6,.6),tabh=.014));M('hortum','plastik',(.03,.05,.10),pur=.3)
s.ayakkabi('duz','ayk',1300,alt='shoes03');s.alt('pant','pantm',paca=s.bilek+.004,bol=(.008,.024),us=.55,hedef=1700,kare=34);s.ust('bluz','bluzm',kol=.05,yaka=.000,etek_=.045,hedef=1500,bol=(.007,.010),vyaka=(.085,.055))
u=s.ust('onluk','beyaz',kol=s.kollen-.010,yaka=.010,etek_=.36,hedef=3500,bol=(.016,.020),on=.030,acil=.05,katman=.006,kare=44);s.yakacik(u,'ykm',dik=.016,kat=.050,ac=.010,uc=.045,on=.040,n=24)
# stetoskop
T=agac(s.hi+s.lo);by=s.boyun[1];f=lambda x,z:indir(T,(x,-.6,z),(0,1,0),.007);u_=lambda x,y:indir(T,(x,y,2.),(0,0,-1),.008,2)
yol=[f(.100,by-.30),f(.104,by-.24),f(.100,by-.17),f(.094,by-.10),u_(.096,-.012),u_(.090,.030),indir(T,(.056,.5,by+.006),(0,-1,0),.008),indir(T,(0,.5,by+.008),(0,-1,0),.008),indir(T,(-.056,.5,by+.006),(0,-1,0),.008),u_(-.090,.030),u_(-.096,-.012),f(-.094,by-.10),f(-.098,by-.16)]
Q=s.disari(egri(yol,4),.006,T);s.par(boru(Q,.0044,'hortum',7));p=Q[0];s.par(birles([sil(.0225,.009,(p[0],p[1]-.002,p[2]-.022),'metal',16,'y',pah=.002),sil(.0185,.002,(p[0],p[1]-.0075,p[2]-.022),'siyahp',16,'y'),sil(.0065,.014,(p[0],p[1]-.001,p[2]-.002),'metal',8)]),'Spine2')
e=Q[-1];L=[birles([kure(.0085,tuple(e+[0,0,-.004]),'hortum',8)])]
for sx in(-1,1):
    c_=[e+[0,0,-.004],e+[sx*.012,-.001,-.026],f(e[0]+sx*.026,e[2]-.070),f(e[0]+sx*.026,e[2]-.110),f(e[0]+sx*.012,e[2]-.140)];c_=s.disari(egri(c_,3),.006,T);L.append(boru(c_,.0024,'metal',6));L.append(kure(.0068,tuple(c_[-1]),'siyahp',8))
s.par(birles(L),'Spine2')
s.bitir_kisi('skin_young_caucasian_female.jpg+skin_middleage_caucasian_female.jpg',20000,'yalikent',sac='ponytail01',sacrenk=(.070,.036,.020),sachedef=1900,kas='eyebrow001',kasrenk=(.05,.03,.02),kirp='eyelashes02',goz='green',tenhedef=5100,ekyakin=[((20,6),(0,0,1.15),.42),((150,8),(0,0,.9),.6)])
