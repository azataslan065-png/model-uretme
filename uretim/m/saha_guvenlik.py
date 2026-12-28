import sys;sys.path.insert(0,'/root/fab')
from kisi import *
s=Kisi('saha_guvenlik',1.80,'male',yas=33,kas=.72,kilo=.58,boy=.55,ek={'head/head-square':.4,'chin/chin-width-incr':.3})
def ub(P,N,q):
    t,k=s.kolT(P);q['h']=cizgi(q['h'],t-s.kollen+.05,m=k);q['h']=cizgi(q['h'],P[:,2]-E1-.05);return q
def yb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.15;q=fermuar(q,x,on,z,.007,(.02,.02,.02))
    for z0 in(E2+.115,E2+.215): q=reflektor(q,yum(.0255,.0245,np.abs(z-z0)));q['h']=cizgi(cizgi(q['h'],z-z0-.027),z-z0+.027)
    q=reflektor(q,yum(.0235,.0225,np.abs(np.abs(x)-.115))*(z>E2+.24));w=np.maximum(np.maximum(yum(.013,.012,s.ag('yelek_','yaka',P)),yum(.013,.012,s.ag('yelek_','etek',P))),yum(.011,.010,s.ag('yelek_','kol',P)));q['c']=kar(q['c'],np.array([.03,.03,.032]),w);return q
def pb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];w=(N[:,0]*np.sign(x)>.5);q=cep(q,y+.01,z-(s.diz+.15),.078,.09,w,.04);q['h']=cizgi(q['h'],y,m=w);return q
K=(.020,.021,.025)
M('ust','kumas',K,ip=1000,kivrim=.006,fn=ub,kir=.08,pur=.7);M('alt','kumas',K,ip=1000,kivrim=.006,fn=pb,kir=.12);M('yk','kumas',K,ip=1000);M('yelek','kumas',onalti('dfe81a'),ip=700,kivrim=.005,fn=yb,kir=.10,pur=.7);M('bot','deri',(.016,.015,.015),pur=.42,fn=s.ayk_boya('bag',g=(.016,.015,.015),tb=(.02,.02,.02),bagr=(.03,.03,.03),tabh=.022))
s.ayakkabi('bot','bot',1000);s.alt('pant','alt',paca=s.bilek+.004,bol=(.012,.028),us=.55,hedef=1200,kare=34);u=s.ust('ceket','ust',kol=s.kollen-.004,yaka=.012,etek_=.055,hedef=1700,bol=(.020,.020),katman=.004);E1=u['etek'];s.yakacik(u,'yk',dik=.036,kat=0,n=16);y=s.ust('yelek_','yelek',kol=-.002,yaka=-.016,egim=.8,etek_=.030,hedef=1200,bol=(.034,.026),katman=.008);E2=y['etek']
s.bitir_kisi('skin_young_caucasian_male.jpg',12000,sac='short04',sacrenk=(.030,.024,.02),sachedef=800,sakal=sakalci(s,.35,(56,50,52),0),tenhedef=4000,koru=.5,ekyakin=[((25,6),(0,0,1.2),.42),((35,12),(0,-.03,.10),.22)])
