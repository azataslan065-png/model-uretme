import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('yasli_adam',1.70,'male',yas=74,kas=.36,kilo=.58,boy=.45,ek={'nose/nose-hump-incr':.5,'nose/nose-point-down':.35,'cheek/l-cheek-volume-decr':.35,'cheek/r-cheek-volume-decr':.35,'ears/l-ear-scale-incr':.5,'ears/r-ear-scale-incr':.5});temel(s)
def gb(P,N,q):
    x,z=P[:,0],P[:,2];u,v=duz2(P,N);a=yum(.0016,.0010,np.abs((u%.022)-.011))+yum(.0016,.0010,np.abs((v%.022)-.011));q['c']=kar(q['c'],np.array([.20,.26,.42]),np.clip(a,0,1)*.55);q['h']=cizgi(q['h'],s.ag('gomlek','kol',P)-.045);return dug_sira(q,x,z,np.arange(s.hip+.05,s.boyun[1]-.02,.08),N[:,1]<-.1,(.7,.7,.68),.005)
def yb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.1;a,b,k=[s.ag('yelek','%s'%j,P) for j in('yaka','etek','kol')];rb=np.maximum(np.maximum(yum(.026,.024,a),yum(.042,.040,b)),yum(.022,.020,k));u,v=duz2(P,N);ha=np.abs(np.sin(u*PI/.007))*.5+np.abs(np.sin((v+np.abs(((u/.007)%1)-.5)*.007)*PI/.006))*.5
    q['h']=q['h']+(ha*(1-rb)*.0011+np.sin(u*2*PI/.006)*rb*.0006);q['c']=q['c']*(.78+.30*ha)[:,None];q['h']=cizgi(q['h'],x,.0014,.0018,on);q['h']=q['h']+on*yum(.013,.012,np.abs(x))*.0008;return dug_sira(q,x+.0,z,np.arange(E2+.03,s.omuz[1]-.13,.075),on,(.05,.03,.018),.008)
def kb_(P,N,q): u,v=duz2(P,N);a=(np.sin((u+v)*2*PI/.010)*.5+.5)*.25+(np.sin((u-v)*2*PI/.010)*.5+.5)*.25;q['c']=q['c']*(.7+a*.8+(q['n2']-.5)*.4)[:,None];q['h']=q['h']+a*.0005;return q
M('gomlekm','kumas',(.55,.57,.60),ip=1700,kivrim=.004,fn=gb,kir=.05);M('yelekm','orgu',onalti('5b4633'),ip=900,kivrim=.004,fn=yb,kir=.08);M('pantm','kumas',(.095,.085,.072),ip=1100,kivrim=.008,fn=pantolon_boya(s,False,1.5),kir=.10);M('ykm','kumas',(.55,.57,.60),ip=1700,kir=.05);M('kasketm','kumas',onalti('5a5550'),ip=900,fn=kb_,kir=.08)
M('ayk','deri',(.045,.026,.015),pur=.45,fn=s.ayk_boya('bag',g=(.045,.026,.015),tb=(.02,.015,.012),bagr=(.03,.018,.012),tabh=.013))
s.ayakkabi('klasik','ayk',1400,alt='shoes03');s.alt('pant','pantm',paca=s.bilek-.004,bol=(.014,.034),us=.55,hedef=2100,kare=36);u=s.ust('gomlek','gomlekm',kol=s.kollen-.004,yaka=.014,etek_=0,alt=.0,hedef=2700,bol=(.012,.016),katman=.002);s.yakacik(u,'ykm',dik=.018,kat=.036,ac=.008,uc=.020,on=.010,n=22);y=s.ust('yelek','yelekm',kol=-.004,yaka=.004,etek_=.035,hedef=1800,bol=(.024,.018),vyaka=(.150,.062),katman=.004);E2=y['etek']
# kasket (sekiz köşe değil, klasik düz kasket)
b=s.bas();cy=b['cy']+.004;z0=b['kas']+.010;rx,ry=b['rx']+.009,b['ry']+.010;n=28;A=np.arange(n)/n*2*PI;H=b['tp']-z0+.014;co_=np.cos(A)
def r(k,z,on=0,f=0): return [(math.sin(a)*rx*k,cy-math.cos(a)*ry*k-on*max(0,math.cos(a))**1.5,z0+z+f*math.cos(a)) for a in A]
G=[r(1,0,0,.006),r(1.02,.012,.004,.004),r(1.13,.040,.022,-.006),r(1.12,.062,.026,-.014),r(.98,H*.80,.022,-.016),r(.72,H*.96,.012,-.012),r(.36,H+.002,.004,-.006),[(0,cy,z0+H+.004)]*n];K=[yuzey(G,'kasketm',.003,kapaliv=True,aci=70)];an=np.linspace(-1.0,1.0,11)
K.append(yuzey([[(math.sin(a)*(rx+.004+t*.006),cy-math.cos(a)*(ry+.003)-t*.050*math.cos(a)**.7,z0+.012-t*.016+.006*math.cos(a)-t*t*.006) for a in an] for t in(0,.35,.7,1)],'kasketm',.006,aci=60));K.append(sil(.007,.005,(0,cy,z0+H+.006),'kasketm',8,pah=.002));s.par(birles(K),'Head')
s.bitir_kisi('skin_old_caucasian_male.jpg+skin_old_caucasian_male.jpg+skin_middleage_caucasian_male.jpg',20000,'yalikent',sac='short04',sacrenk=(.42,.42,.42),sachedef=700,kasrenk=(.32,.32,.31),kas='eyebrow010',sakal=sakalci(s,.10,(170,168,166),.6,biyik=9.),tenhedef=6000,tenrenk=(.95,.96,.97),ekyakin=[((25,6),(0,0,1.12),.42),((160,8),(0,0,1.1),.5)])
