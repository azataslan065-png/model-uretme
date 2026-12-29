import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('esnaf',1.74,'male',yas=50,kas=.46,kilo=.74,boy=.5,ek={'head/head-round':.4,'nose/nose-scale-horiz-incr':.0});temel(s)
def gb(P,N,q):
    t,k=s.kolT(P);v=np.where(k,s.kolA(P),P[:,0]);q['c']=kar(q['c'],np.array([.09,.17,.36]),yum(.0026,.0018,np.abs((v%.014)-.007))*.8);q['h']=cizgi(q['h'],s.ag('gomlek','kol',P)-.028);return dug_sira(q,P[:,0],P[:,2],np.arange(s.hip+.05,s.boyun[1]-.02,.08),N[:,1]<-.1,(.7,.7,.7),.005)
def nb_(P,N,q):
    x,z=P[:,0],P[:,2];a=s.ag_['onluk']['hep'].query(P)[0];q['h']=cizgi(q['h'],a-.011);d=kutucuk(x,z-s.hip+.095,.105,.075);on=N[:,1]<-.1;q['h']=q['h']+on*yum(.001,-.001,d)*.002-on*np.exp(-((d+.005)/.0011)**2)*.001;q['h']=cizgi(q['h'],x,m=on*(d<0));return q
Y_=onalti('1f6a3a');M('gomlekm','kumas',(.66,.67,.67),ip=1700,kivrim=.005,fn=gb,kir=.05);M('ykm','kumas',(.62,.65,.70),ip=1700,kir=.05);M('onlukm','kumas',Y_,ip=1100,kivrim=.006,fn=nb_,kir=.2);M('bagm','kumas',Y_*.9,ip=1500,kir=.1);M('pantm','kumas',(.075,.066,.052),ip=1200,kivrim=.007,fn=pantolon_boya(s,False,1.3),kir=.12)
M('ayk','deri',(.03,.02,.014),pur=.5,fn=s.ayk_boya('bag',g=(.03,.02,.014),tb=(.02,.018,.016),bagr=(.03,.02,.014),tabh=.014))
s.ayakkabi('klasik','ayk',1500,alt='shoes03');s.alt('pant','pantm',paca=s.bilek+.0,bol=(.012,.030),us=.55,hedef=2300,kare=34);u=s.ust('gomlek','gomlekm',kol=.33,yaka=.014,etek_=0,alt=.0,hedef=3100,bol=(.013,.014),katman=.002);s.yakacik(u,'ykm',dik=.018,kat=.036,ac=.008,uc=.022,on=.014,n=22);s.onluk('onluk','onlukm',en=.150,boy=.36,gogus=.092,hedef=1500,katman=.006)
T=agac(s.hi[2:]);tp=s.omuz[1]-.090;by=s.boyun[1]
Y=[indir(T,(.084,-.6,tp),(0,1,0),.004),indir(T,(.088,-.6,tp+.04),(0,1,0),.004),indir(T,(.090,-.035,2.),(0,0,-1),.005,2),indir(T,(.088,.012,2.),(0,0,-1),.005,2),indir(T,(.062,.6,by-.020),(0,-1,0),.005),indir(T,(0,.6,by-.034),(0,-1,0),.005)];T=agac(s.hi+s.lo);Q=s.disari(egri(Y,5),.005,T);nn=[]
for p in Q: nn.append(np.array(T.find_nearest(Vc(p))[1]))
b=serit(Q,np.array(nn),.022,.0025,'bagm',kapali=False);s.par(b);s.par(ayna(b))
c=(0,-s.E['Hips'][2],s.hip+.075);P,N=halka(agac(s.hi),c,(0,0,1),.004,30,ic=False,R=.6);s.par(serit(P,N,.024,.0025,'bagm'),'Hips');i=int(np.argmax(P[:,1]));p=P[i]
s.par(birles([kure(.012,tuple(p+[0,.008,0]),'bagm',8,s=(1.3,.7,1))]+[boru(egri([p+[0,.010,0],p+[sx*.045,.022,.022],p+[sx*.070,.016,-.004],p+[sx*.030,.012,-.010],p+[0,.010,0]],4),1,'bagm',profil=[(-.010,-.001),(.010,-.001),(.010,.001),(-.010,.001)],yukari=(0,1,0)) for sx in(-1,1)]+[boru(egri([p+[0,.010,0],p+[sx*.020,.014,-.07],p+[sx*.030,.010,-.16]],4),1,'bagm',profil=[(-.010,-.001),(.010,-.001),(.010,.001),(-.010,.001)],yukari=(0,1,0)) for sx in(-1,1)]),'Hips');s.saat()
s.bitir_kisi('skin_middleage_caucasian_male.jpg',20000,'yalikent',sac=None,sakal=sakalci(s,.16,(60,54,56),.15,biyik=5.5),tenhedef=6600,ekyakin=[((25,6),(0,0,1.12),.45),((165,8),(0,0,1.1),.48)])
