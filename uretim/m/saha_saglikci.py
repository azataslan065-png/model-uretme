import sys;sys.path.insert(0,'/root/fab')
from kisi import *
s=Kisi('saha_saglikci',1.72,'female',yas=31,kas=.52,kilo=.46,boy=.55,ek={})
def ub(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.1;t,k=s.kolT(P);q=fermuar(q,x,on,z,.005,(.05,.05,.05));g=~k;b=(np.abs(x)<.33)*g
    q=reflektor(q,b*yum(.0235,.0225,np.abs(z-(s.omuz[1]-.27))));q=reflektor(q,k*yum(.0235,.0225,np.abs(t-.30)))
    q['h']=cizgi(q['h'],z-ETK-.030);om=yum(s.omuz[1]-.085,s.omuz[1]-.083,z)*g+k*yum(.055,.053,t);q['c']=kar(q['c'],np.array([.030,.034,.045]),np.clip(om,0,1));q['h']=cizgi(cizgi(q['h'],z-s.omuz[1]+.084,m=g),t-s.kollen+.045,m=k)
    for sx in(-1,1): q=cep(q,x*sx-.105,z-s.omuz[1]+.165,.052,.052,on*g,.030);w=on*(np.abs(z-ETK-.11)<.060);q['h']=cizgi(q['h'],x*sx-.115+(z-ETK-.11)*.3,.0016,.0022,w)
    return q
def pb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];sd=np.abs(x)
    q['h']=cizgi(q['h'],y-.0,m=(np.abs(N[:,1])<.5)*(sd>.1));w=(N[:,0]*np.sign(x)>.5);q=cep(q,y+.015,z-(s.diz+.17),.075,.085,w,.038);q=reflektor(q,yum(.0155,.0145,np.abs(z-s.diz+.17)));return q
M('ust','kumas',onalti('e8501a'),ip=1000,kivrim=.007,fn=ub,kir=.08,pur=.6);M('alt','kumas',(.022,.026,.038),ip=1100,kivrim=.006,fn=pb,kir=.1);M('yk','kumas',(.030,.034,.045),ip=1100);M('ayk','deri',(.03,.03,.032),pur=.45,fn=s.ayk_boya('bag',g=(.03,.03,.032),tb=(.03,.03,.03),bagr=(.03,.03,.03)))
M('canta','kumas',(.035,.036,.04),ip=1500,kir=.1);M('kayis','kumas',(.02,.02,.022),ip=2200);M('ferm','metal',(.45,.45,.46),pur=.35);M('toka','plastik',(.02,.02,.021),pur=.4)
s.ayakkabi('spor','ayk',1700);s.alt('pant','alt',paca=s.bilek+.004,bol=(.010,.030),us=.6,hedef=2300,kare=34);u=s.ust('ceket','ust',kol=s.kollen-.004,yaka=.012,etek_=.045,hedef=4200,bol=(.018,.022),katman=.004);ETK=u['etek'];s.yakacik(u,'yk',dik=.034,kat=.030,ac=.007,uc=.008)
s.kemer('kayis','toka',z=.085,gen=.036,pay=.004);P,N=s.kemP
i=int(np.argmin(np.hypot(P[:,0]+.135,P[:,1]-P[:,1].min()-.05)));n=N[i];a=math.degrees(math.atan2(n[0],-n[1]));c=P[i]+n*.040
b=birles([kut((.190,.062,.125),(0,0,-.010),'canta',.016,seg=2),kut((.150,.022,.080),(0,-.040,-.022),'canta',.009),boru([(-.088,-.0,.0535),(-.05,-.022,.0545),(.05,-.022,.0545),(.088,0,.0535)],.003,'ferm',4),boru([(-.062,-.0505,.012),(.062,-.0505,.012)],.0025,'ferm',4),kut((.008,.004,.020),(.052,-.052,.004),'ferm',0)]);koy(b,tuple(c),(0,0,a));s.par(b,'Hips')
s.bitir_kisi('skin_young_caucasian_female.jpg',20000,sac='rehmanpolanski_hair_bun_brown',sacrenk=(.075,.040,.022),kas='eyebrow001',kasrenk=(.05,.03,.02),kirp='eyelashes02',tenhedef=6000,sachedef=2400,ekyakin=[((25,6),(0,0,1.12),.42),((20,30),(.12,0,1.42),.2)])
