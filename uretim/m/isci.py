import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('isci',1.78,'male',yas=44,kas=.66,kilo=.60,boy=.5,ek={'head/head-square':.4,'nose/nose-flaring-incr':.3});temel(s)
def gb(P,N,q):
    u,v=duz2(P,N);t,k=s.kolT(P);uu=np.where(k,t,P[:,2]);vv=np.where(k,np.arctan2(P[:,1],P[:,2]-1.3)*.05,P[:,0]);a=yum(.012,.010,np.abs((uu%.060)-.030));b=yum(.012,.010,np.abs((vv%.060)-.030));c=q['c'];c=kar(c,np.array([.030,.034,.050]),a*.6);c=kar(c,np.array([.030,.034,.050]),b*.6);e=yum(.0014,.0010,np.abs((uu%.060)-.003))+yum(.0014,.0010,np.abs((vv%.060)-.003));q['c']=kar(c,np.array([.45,.42,.36]),np.clip(e,0,1)*.6);q['h']=cizgi(q['h'],s.ag('gomlek','kol',P)-.045);return q
def yb(P,N,q):
    x,z=P[:,0],P[:,2];on=N[:,1]<-.15;q=fermuar(q,x,on,z,.007,(.02,.02,.02))
    for z0 in(E2+.115,E2+.215): q['c']=kar(q['c'],onalti('d6dd1c'),yum(.0385,.0375,np.abs(z-z0)));q=reflektor(q,yum(.0235,.0225,np.abs(z-z0)));q['h']=cizgi(cizgi(q['h'],z-z0-.039),z-z0+.039)
    m=(z>E2+.25)*1.;q['c']=kar(q['c'],onalti('d6dd1c'),m*yum(.0365,.0355,np.abs(np.abs(x)-.115)));q=reflektor(q,yum(.0215,.0205,np.abs(np.abs(x)-.115))*m);w=np.maximum(np.maximum(yum(.013,.012,s.ag('yelek','yaka',P)),yum(.013,.012,s.ag('yelek','etek',P))),yum(.011,.010,s.ag('yelek','kol',P)));q['c']=kar(q['c'],np.array([.03,.03,.032]),w);return q
M('gomlekm','kumas',(.13,.045,.035),ip=1100,kivrim=.006,fn=gb,kir=.2);M('ykm','kumas',(.13,.045,.035),ip=1100,kir=.1);M('yelekm','kumas',onalti('f0560e'),ip=700,kivrim=.005,fn=yb,kir=.2,pur=.7)
def pb(P,N,q): return pantolon_boya(s,True)(P,N,kot(P,N,q))
M('pantm','kumas',(.040,.070,.135),ip=1300,kivrim=.008,fn=pb,kir=.35);M('baretm','plastik',onalti('f2c413'),pur=.28,esk=.35,kir=.3)
bot(s,renk=(.19,.095,.032),hedef=1500,tb=(.05,.045,.04));s.alt('pant','pantm',paca=s.bilek+.004,bol=(.012,.030),us=.55,hedef=2300,kare=34);u=s.ust('gomlek','gomlekm',kol=s.kollen-.03,yaka=.014,etek_=.02,hedef=2900,bol=(.014,.018),katman=.002);s.yakacik(u,'ykm',dik=.018,kat=.036,ac=.008,uc=.020,on=.014,n=22);y=s.ust('yelek','yelekm',kol=-.002,yaka=-.016,egim=.8,etek_=.045,hedef=1700,bol=(.030,.022),katman=.008);E2=y['etek'];s.saat();kask_sert(s,'baretm')
s.bitir_kisi('skin_middleage_caucasian_male.jpg',20000,'yalikent',sac=None,sakal=sakalci(s,.75,(46,40,42),.06),tenhedef=6000,tenrenk=(.90,.87,.85),ekyakin=[((25,6),(0,0,1.18),.42),((35,12),(0,-.03,.10),.22)])
