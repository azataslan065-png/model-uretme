import sys;sys.path.insert(0,'/root/fab')
from kisi import *
s=Kisi('saha_yardimci',1.78,'male',yas=42,kas=.58,kilo=.55,boy=.5,ek={'head/head-square':.35,'nose/nose-curve-concave':.3})
def ub(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.1;V=np.stack([x,z,-y],1);t,k=s.kolT(P);q=fermuar(q,x,on,z);q['h']=cizgi(q['h'],z-ETK-.045);q['h']+=(z<ETK+.045)*(np.abs(x)<.3)*np.sin(np.arctan2(y,x)*90)*.0005;L=s.kollen-.035;q['h']=cizgi(q['h'],t-L,m=k);q['h']+=((t>L)&k)*np.sin(np.arctan2(y,z-1.1)*30)*.0005
    om=yum(.012,.011,np.abs(t-.0-.0+(.0))*0+np.abs(y+.02))*(N[:,2]>.35)*k;q['c']=kar(q['c'],np.array([.34,.35,.37]),om)
    for sx in(-1,1): u=(x*sx-.115)+(z-ETK-.13)*.35;w=on*(np.abs(z-ETK-.13)<.065);q['h']=cizgi(q['h'],u,.0016,.0022,w)
    return q
def pb(P,N,q): x,y,z=P[:,0],P[:,1],P[:,2];yn=np.abs(N[:,1])<.55;w=yum(.0085,.0075,np.abs(y-.005))*yn*(np.abs(x)>.10);q['c']=kar(q['c'],np.array([.34,.35,.37]),w);q['h']=cizgi(q['h'],np.abs(np.abs(x)-s.fx),.0012,.0010,(N[:,1]<-.5)*(z<.85));return q
R=(.020,.024,.036)
M('ust','kumas',R,ip=1200,kivrim=.006,fn=ub,kir=.08,pur=.75);M('alt','kumas',R,ip=1200,kivrim=.006,fn=pb,kir=.1,pur=.75);M('yk','kumas',R,ip=1200,kir=.05,pur=.75)
M('ayk','deri',(.55,.55,.55),pur=.55,fn=s.ayk_boya('bag',g=(.05,.05,.055),tb=(.62,.62,.61),bagr=(.05,.05,.055),cizgi=(.06,.07,.10)),kir=.25);M('lastik','kaucuk',(.02,.02,.022),pur=.55);M('metal','metal',(.5,.5,.52),pur=.35);M('cam_s','ekran',(.01,.012,.016),pur=.08)
s.ayakkabi('spor','ayk',1700);s.alt('esofman','alt',paca=s.bilek+.006,bol=(.012,.030),us=.6,hedef=2600,kare=34);u=s.ust('ust_','ust',kol=s.kollen-.004,yaka=.010,etek_=.055,hedef=4000,bol=(.018,.018),katman=.004);ETK=u['etek'];s.yakacik(u,'yk',dik=.042,kat=0);s.saat()
s.bitir_kisi('skin_middleage_caucasian_male.jpg',20000,sac='culturalibre_hair_02',sacrenk=(.045,.032,.022),sachedef=2000,sakal=sakalci(s,.12,(80,72,74),0),tenhedef=7000,ekyakin=[((25,6),(0,0,1.2),.42),((35,12),(0,-.03,.10),.22)])
