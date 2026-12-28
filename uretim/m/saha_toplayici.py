import sys;sys.path.insert(0,'/root/fab')
from kisi import *
s=Kisi('saha_toplayici',1.65,'male',yas=16,kas=.42,kilo=.42,boy=.5)
def ub(P,N,q):
    t,k=s.kolT(P);q['h']=cizgi(q['h'],t-s.kollen+.045,m=k);q['h']+=((t>s.kollen-.045)&k)*np.sin(np.arctan2(P[:,1],P[:,2]-1.)*30)*.0005;q['h']=cizgi(q['h'],P[:,2]-E1-.04);return q
def yb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];a,b,k=[s.ag('yelek_',j,P) for j in('yaka','etek','kol')];q['h']=cizgi(cizgi(cizgi(q['h'],a-.017),b-.019),k-.015);w=np.maximum(yum(.013,.012,a),yum(.011,.010,k));q['c']=kar(q['c'],np.array([.03,.03,.034]),w);return q
def pb(P,N,q): x,y,z=P[:,0],P[:,1],P[:,2];q['h']=cizgi(q['h'],y-.005,m=(np.abs(N[:,1])<.5)*(np.abs(x)>.1));q['h']=cizgi(q['h'],z-s.bilek-.035);return q
M('ust','kumas',(.045,.05,.065),ip=1200,kivrim=.007,fn=ub,kir=.08,pur=.8);M('alt','kumas',(.020,.022,.030),ip=1200,kivrim=.007,fn=pb,kir=.1,pur=.8);M('yelek','kumas',onalti('d7e021'),ip=700,kivrim=.006,fn=yb,kir=.08,pur=.8)
M('ayk','deri',(.55,.55,.55),pur=.55,fn=s.ayk_boya('bag',g=(.55,.55,.55),tb=(.6,.6,.6),bagr=(.5,.5,.5),cizgi=(.05,.09,.22)))
s.ayakkabi('spor','ayk',900);s.alt('esofman','alt',paca=s.bilek+.004,bol=(.014,.034),us=.55,hedef=1200,kare=34);u=s.ust('ust_','ust',kol=s.kollen-.002,yaka=.012,etek_=.055,hedef=1800,bol=(.018,.020),katman=.003);E1=u['etek'];y=s.ust('yelek_','yelek',kol=-.002,yaka=-.004,egim=.62,etek_=.035,hedef=1000,bol=(.030,.028),katman=.006);E2=y['etek']
s.bitir_kisi('skin_young_caucasian_male.jpg',12000,sac='short02',sacrenk=(.060,.040,.024),sachedef=900,tenhedef=4200,koru=.5,ekyakin=[((25,6),(0,0,1.1),.42),((160,6),(0,0,.9),.6)])
