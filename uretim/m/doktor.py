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
T=agac(s.hi);by=s.boyun[1];Y=[indir(T,(x,-.6,z),(0,1,0),.006) for x,z in((.080,by-.06),(.074,by-.12),(.060,by-.18),(.036,by-.235),(.012,by-.27))];U=[indir(T,(.066,.5,by+.004),(0,-1,0),.006),indir(T,(.098,.030,2.),(0,0,-1),.007,2),indir(T,(.100,-.01,2.),(0,0,-1),.007,2)];Z0=indir(T,(0,.5,by+.004),(0,-1,0),.006)
sol=egri([Z0]+U+Y,3);h=boru(sol,.0042,'hortum',6);s.par(h);s.par(ayna(h));al=egri([Y[-1],Y[-1]*[0,1,1]+[0,-.004,-.03],indir(T,(.006,-.6,by-.35),(0,1,0),.007),indir(T,(.020,-.6,by-.40),(0,1,0),.008)],4);s.par(boru(al,.0045,'hortum',6),'Spine1');p=al[-1];s.par(birles([sil(.021,.008,(p[0],p[1]-.001,p[2]-.018),'metal',14,'y',pah=.002),sil(.017,.002,(p[0],p[1]-.006,p[2]-.018),'siyahp',14,'y'),sil(.008,.014,(p[0],p[1],p[2]-.002),'metal',8)]),'Spine1')
s.bitir_kisi('skin_young_caucasian_female.jpg+skin_middleage_caucasian_female.jpg',20000,'yalikent',sac='ponytail01',sacrenk=(.070,.036,.020),sachedef=2100,kas='eyebrow001',kasrenk=(.05,.03,.02),kirp='eyelashes02',goz='green',tenhedef=5400,ekyakin=[((20,6),(0,0,1.15),.42),((150,8),(0,0,.9),.6)])
