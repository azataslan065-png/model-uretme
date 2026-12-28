import sys;sys.path.insert(0,'/root/fab')
from kisi import *
s=Kisi('saha_kameraman',1.78,'male',yas=38,kas=.52,kilo=.62,boy=.5,ek={'head/head-round':.3})
def ub(P,N,q):
    V=np.stack([P[:,0],P[:,2],-P[:,1]],1);t,k=s.kolT(P);q['h']=cizgi(cizgi(q['h'],t-.215,m=k),s.yk(V)-.017);return q
def yb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.15;q=fermuar(q,x,on,z,.005,(.02,.02,.02))
    for sx in(-1,1): q=cep(q,x*sx-.098,z-s.omuz[1]+.155,.052,.062,on,.034);q=cep(q,x*sx-.100,z-E2-.095,.062,.070,on,.036)
    q['h']=cizgi(cizgi(q['h'],s.ag('yelek_','etek',P)-.018),s.ag('yelek_','kol',P)-.014);q['h']=cizgi(q['h'],z-s.omuz[1]+.05,m=~on);return q
def pb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];w=(N[:,0]*np.sign(x)>.5);q=cep(q,y+.01,z-(s.diz+.15),.078,.09,w,.04);q['h']=cizgi(q['h'],y,m=w);return q
M('ust','kumas',(.030,.031,.034),ip=1500,kivrim=.005,fn=ub,kir=.08);M('alt','kumas',(.035,.034,.031),ip=1000,kivrim=.007,fn=pb,kir=.12);M('yelek','kumas',(.115,.105,.080),ip=1000,kivrim=.005,fn=yb,kir=.12)
M('ayk','deri',(.05,.048,.045),pur=.55,fn=s.ayk_boya('bag',g=(.05,.048,.045),tb=(.03,.03,.03),bagr=(.12,.12,.12)));M('kulp','plastik',(.03,.03,.033),pur=.42);M('yast','deri',(.022,.022,.024),pur=.6);M('metal','metal',(.5,.5,.52),pur=.35);M('sunger','kaucuk',(.015,.015,.016));M('kem','deri',(.03,.02,.013),pur=.5)
s.ayakkabi('spor','ayk',950);s.alt('pant','alt',paca=s.bilek+.002,bol=(.012,.028),us=.55,hedef=1600,kare=34);u=s.ust('tisort','ust',kol=.24,yaka=.012,etek_=.055,hedef=1700,bol=(.016,.022),katman=.002);y=s.ust('yelek_','yelek',kol=-.004,yaka=-.012,egim=.75,etek_=.045,hedef=1500,bol=(.026,.022),katman=.006);E2=y['etek']
# mikrofonlu kulaklık
b=s.bas();k=bl(kulak(s,1));ex=abs(k[0])-.004;L=[]
for sx in(-1,1): L+=[torna([(.020,.0),(.036,.002),(.040,.010),(.039,.018),(.028,.021)],'yast',14,(sx*(ex-.006),k[1]+.0,k[2]-.004),(0,sx*90,0)),torna([(.040,.018),(.0425,.020),(.0425,.036),(.035,.044),(.0,.046)],'kulp',14,(sx*(ex-.006),k[1],k[2]-.004),(0,sx*90,0),alt=False),kut((.010,.018,.05),(sx*(ex+.020),k[1],k[2]+.055),'kulp',.003)]
A=np.linspace(-1,1,13);zt=b['tp']+.017;P=np.array([(a_*(ex+.020)*(1 if abs(a_)>.99 else 1),k[1],k[2]+.05+(zt-k[2]-.05)*math.sqrt(max(0,1-abs(a_)**2.6))) for a_ in np.sin(A*PI/2)]);Nn=np.stack([P[:,0],0*P[:,0],P[:,2]-k[2]],1);L.append(boru(P,1,'kulp',profil=[(-.011,0),(.011,0),(.011,.006),(-.011,.006)],yukari=Nn));L.append(boru(P[3:-3]-[0,0,.001],1,'yast',profil=[(-.013,-.009),(.013,-.009),(.013,0),(-.013,0)],yukari=Nn[3:-3]))
m=egri([(ex+.030,k[1]-.01,k[2]-.012),(ex+.028,k[1]-.045,k[2]-.045),(.050,s.goz()[1]-.012,s.goz()[2]-.072),(.022,s.goz()[1]-.032,s.goz()[2]-.076)],4);L.append(boru(m,.0028,'metal',5));L.append(kure(.0115,tuple(m[-1]),'sunger',9));s.par(birles(L),'Head')
s.bitir_kisi('skin_middleage_caucasian_male.jpg',15000,sac='short02',sacrenk=(.05,.035,.022),sachedef=900,sakal=sakalci(s,.55,(52,46,46),.05),tenhedef=5400,koru=.55,ekyakin=[((25,6),(0,0,1.2),.42),((70,6),(0,-.03,1.62),.2)])
