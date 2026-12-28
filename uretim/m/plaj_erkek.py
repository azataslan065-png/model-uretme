import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('plaj_erkek',1.82,'male',yas=28,kas=.70,kilo=.44,boy=.6,ek={'torso/torso-vshape-incr':.4});temel(s)
def sb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.1;w=np.sin(z*2*PI/.085+np.sin(np.arctan2(y,x)*3)*.6);q['c']=kar(q['c'],np.array([.62,.66,.64]),yum(.62,.70,w));q['c']=kar(q['c'],np.array([.75,.20,.08]),yum(.93,.96,w));q['h']=cizgi(cizgi(q['h'],s.ag_['sort']['hep'].query(P)[0]-.022),y,m=np.abs(N[:,1])<.3);bl_=yum(s.hip+.047,s.hip+.049,z);q['h']=q['h']+bl_*np.sin(np.arctan2(y,x)*85)*.0012;return q
M('sortm','kumas',onalti('0f5a7a'),ip=1300,kivrim=.007,fn=sb,kir=.05,pur=.65);M('ip','kumas',(.72,.72,.70),ip=2500)
s.alt('sort','sortm',paca=s.diz+.055,bel=.085,bol=(.007,.038),us=.8,hedef=3200)
T=agac(s.hi);p=indir(T,(0,-.6,s.hip+.060),(0,1,0),.003)
s.par(birles([boru(egri([p,p+[sx*.022,-.006,.010],p+[sx*.036,-.004,-.004],p+[sx*.014,-.004,-.006],p],4),.0024,'ip',5) for sx in(-1,1)]+[boru(egri([p,indir(T,(sx*.012,-.6,s.hip+.02),(0,1,0),.004),indir(T,(sx*.020,-.6,s.hip-.02),(0,1,0),.004)],3),.0024,'ip',5) for sx in(-1,1)]),'Hips')
def ek(a,P,k): return a
s.bitir_kisi('skin_young_caucasian_male2.jpg+skin_young_caucasian_male.jpg',20000,'yalikent',sac='culturalibre_hair_02',sacrenk=(.060,.034,.018),sachedef=2200,sakal=sakalci(s,.20,(62,54,58),0),tn=.38,tenhedef=12600,koru=.4,tenrenk=(.88,.82,.78),gor=((25,4),(205,6)),pur=.42,ekyakin=[((25,6),(0,0,1.15),.42),((35,12),(0,-.03,.10),.22)])
