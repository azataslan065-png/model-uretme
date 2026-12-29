import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('is_kadini',1.71,'female',yas=35,kas=.5,kilo=.45,boy=.55,ek={'cheek/l-cheek-bones-incr':.3,'cheek/r-cheek-bones-incr':.3,'head/head-oval':.4});temel(s);BE=np.array([.46,.35,.235])
o=s.giy('outfit_toigo_female_double-breasted_suit','takim') if 0 else None
def ob(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.05;a=s.ag('ceket','hep',P) if 0 else s.ag_['ceket']['hep'].query(P)[0];t,k=s.kolT(P);q['h']=cizgi(cizgi(q['h'],a-.009),s.ag('ceket','kol',P)-.075,m=k*(y>.0));q['h']=cizgi(q['h'],np.abs(x)-.098-(z-s.omuz[1]+.15)*.12,.0012,.0009,(z<s.omuz[1]-.12)*~k)
    for sx in(-1,1): d=np.maximum(np.abs(x*sx-.118)-.062,np.abs(z-s.hip-.035-(x*sx-.118)*.12)-.019);q['h']=q['h']+on*~k*(yum(.001,-.001,d)*.002)
    q['h']=cizgi(q['h'],x+.022,.0016,.0024,on*(z<s.boyun[1]-.288));q=dug_sira(q,x+.004,z,[s.hip+.115,s.hip+.040],on*(np.abs(x)<.06),(.10,.06,.03),.010);return dug_sira(q,(y-s.E['LeftHand'][2]*-1)*0+t-s.kollen+.035,z*0+np.abs(y),[],k,(.1,.06,.03))
M('ceketm','kumas',BE,ip=1500,kivrim=.004,fn=ob,kir=.03,pur=.8);M('ykm','kumas',BE*.97,ip=1500,kir=.03,pur=.8);M('bluzm','kumas',(.72,.71,.68),ip=2200,kivrim=.005,kir=.02,pur=.45);M('pantm','kumas',(.022,.023,.028),ip=1500,kivrim=.004,fn=pantolon_boya(s,False,1.6),kir=.06)
M('ayk','deri',(.018,.016,.016),pur=.25,fn=s.ayk_boya('duz',g=(.018,.016,.016),tb=(.015,.015,.015),tabh=.010));M('altin','metal',(.85,.62,.28),pur=.2)
s.ayakkabi('duz','ayk',1300,alt='shoes03');s.alt('pant','pantm',paca=s.bilek-.006,bol=(.007,.024),us=.55,hedef=1800,kare=34);s.ust('bluz','bluzm',kol=.05,yaka=-.004,etek_=0,alt=.02,hedef=1500,bol=(.006,.006),vyaka=(.075,.045))
u=s.ust('ceket','ceketm',kol=s.kollen-.008,yaka=.008,etek_=.052,hedef=4200,bol=(.013,.011),vyaka=(.300,.092),acil=.0,katman=.005,sert=16,bukul=.3)
# şal yaka: V açıklığı boyunca katlanan devrik
o=s.alt_[-1];T=agac(o);by=s.boyun[1];P=[];NN=[]
for x,z in((.004,by-.288),(.020,by-.235),(.041,by-.170),(.060,by-.110),(.074,by-.060)): P.append(indir(T,(x+.006,-.6,z),(0,1,0),.003));NN.append((0,-1,.1))
P+=[indir(T,(.082,-.018,2.),(0,0,-1),.004,2),indir(T,(.066,.046,2.),(0,0,-1),.010,2),indir(T,(.0,.6,by+.020),(0,-1,0),.004)];NN+=[(.1,-.2,1),(.3,.3,1),(0,1,.3)]
Q=egri(P,5);Nn=np.stack([np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(NN)),np.array(NN,float)[:,i]) for i in range(3)],1);Nn/=np.linalg.norm(Nn,axis=1,keepdims=True);t=np.linspace(0,1,len(Q));gen=np.interp(t,[0,.12,.42,.52,.58,.75,1],[.004,.030,.062,.066,.048,.042,.040]);Tn=np.gradient(Q,axis=0);Tn/=np.linalg.norm(Tn,axis=1,keepdims=True);yn=np.cross(Tn,Nn);yn*=np.sign(yn[:,:1]+1e-6) if 0 else 1
G=[];
for j,w in enumerate((0,.33,.7,1.)):
    L=[]
    for i in range(len(Q)):
        rd=np.array([Q[i][0],Q[i][1]-.0,0]);rd=rd/(np.linalg.norm(rd)+1e-6);d=yn[i]*(1 if yn[i][0]>0 else -1);u_=np.clip((t[i]-.50)/.12,0,1);d=d*(1-u_)+(rd*.75+np.array([0,0,-.75]))*u_;d/=np.linalg.norm(d);p=Q[i]+d*gen[i]*w;h=T.find_nearest(Vc(p));p=np.array(h[0]+h[1]*(.003+.008*math.sin(PI*min(1,w*1.05))+(.004 if w>0 else .002)));L.append(p)
    G.append(L)
l=yuzey(np.array(G),'ykm',.0025,orta=True);s.par(l);s.par(ayna(l))
# ince kolye
Y=[indir(agac(s.hi+[s.carp]),(x,-.6,z),(0,1,0),.002) for x,z in((.052,by-.018),(.040,by-.045),(.022,by-.068),(.0,by-.080))];k=boru(egri(Y,3),.0011,'altin',4);s.par(k,None);s.par(ayna(k),None);s.par(kure(.0045,tuple(Y[-1]+[0,-.001,-.005]),'altin',8),None)
s.bitir_kisi('skin_young_caucasian_female.jpg',20000,'yalikent',sac='toigo_inverted_bob',sacrenk=(.060,.030,.016),sachedef=1900,kas='eyebrow001',kasrenk=(.045,.028,.018),kirp='eyelashes02',goz='brownlight',tenhedef=5400,ekyakin=[((20,6),(0,0,1.18),.40),((160,8),(0,0,1.1),.5)])
