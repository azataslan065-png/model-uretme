import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('saglikci',1.79,'male',yas=31,kas=.6,kilo=.5,boy=.55,ek={'nose/nose-curve-convex':.25});temel(s);KR=onalti('b3141a');BY=np.array([.72,.72,.70])
def ub(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.1;t,k=s.kolT(P);g=~k;ust_=np.clip(yum(s.omuz[1]-.112,s.omuz[1]-.110,z)*g+k*yum(.075,.073,t),0,1);q['c']=kar(q['c'],BY*(.92+q['n1'][:,None]*.12),ust_)
    q=reflektor(q,g*yum(.0255,.0245,np.abs(z-(s.omuz[1]-.215))));q=reflektor(q,g*yum(.0255,.0245,np.abs(z-(ETK+.075))));q=reflektor(q,k*yum(.0255,.0245,np.abs(t-.36)))
    for z0 in(s.omuz[1]-.215,ETK+.075): kn_=g*(yum(.031,.030,np.abs(z-z0))-yum(.0255,.0245,np.abs(z-z0)));q['c']=kar(q['c'],BY,np.clip(kn_,0,1))
    q=fermuar(q,x,on,z,.006,(.04,.04,.04));q['h']=cizgi(cizgi(cizgi(q['h'],z-s.omuz[1]+.111,m=g),s.ag('ceket','kol',P)-.04),s.ag('ceket','etek',P)-.022)
    for sx in(-1,1): q=cep(q,x*sx-.098,z-s.omuz[1]+.150,.048,.030,on*g,.022);w=on*(np.abs(z-ETK-.14)<.06);q['h']=cizgi(q['h'],x*sx-.12+(z-ETK-.14)*.3,.0016,.0022,w)
    return q
def pb(P,N,q): q=pantolon_boya(s)(P,N,q);z=P[:,2];return reflektor(q,yum(.0235,.0225,np.abs(z-s.diz+.17)))
M('ceketm','kumas',KR,ip=1000,kivrim=.006,fn=ub,kir=.08,pur=.7);M('pantm','kumas',(.018,.022,.036),ip=1000,kivrim=.006,fn=pb,kir=.1);M('ykm','kumas',KR,ip=1000)
bot(s,renk=(.018,.018,.019),hedef=1600);s.alt('pant','pantm',paca=s.bilek+.004,bol=(.012,.030),us=.55,hedef=2300,kare=34);u=s.ust('ceket','ceketm',kol=s.kollen-.004,yaka=.012,etek_=.055,hedef=4000,bol=(.018,.020),katman=.004);ETK=u['etek'];s.yakacik(u,'ykm',dik=.034,kat=.032,ac=.008,uc=.008);s.saat()
s.bitir_kisi('skin_young_caucasian_male2.jpg',20000,'yalikent',sac='short02',sacrenk=(.05,.034,.022),sachedef=2000,sakal=sakalci(s,.22,(62,54,56),0),tenhedef=6600,ekyakin=[((25,6),(0,0,1.2),.42),((160,8),(0,0,1.1),.5)])
