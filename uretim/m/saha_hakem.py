import sys;sys.path.insert(0,'/root/fab')
from kisi import *
s=Kisi('saha_hakem',1.80,'male',yas=36,kas=.66,kilo=.44,boy=.55)
def forma_b(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.2;V=np.stack([x,z,-y],1);yk=s.yk(V);t,k=s.kolT(P);q['h']=cizgi(q['h'],yk-.020);q['c']=kar(q['c'],np.array([.030,.030,.034]),yum(.021,.019,yk)*(np.abs(x)<.13)*.9);q['h']=cizgi(q['h'],t-.203,m=k);q['h']=cizgi(q['h'],z-ETK-.022,m=np.abs(x)<.25)
    for sx in(-1,1): q=cep(q,x*sx-.090,z-s.omuz[1]+.140,.050,.060,on,.036,(.05,.05,.055))
    pt=on*(z>s.omuz[1]-.09);q['h']=q['h']+pt*yum(.001,-.001,np.abs(x)-.014)*.001;return dug_sira(q,x,z,[s.omuz[1]-.05,s.omuz[1]+.004],pt,(.055,.055,.06))
def sort_b(P,N,q): q['h']=cizgi(cizgi(q['h'],P[:,2]-s.diz-.095),P[:,1],m=np.abs(N[:,1])<.25);return q
def corap_b(P,N,q): z=P[:,2];a=np.arctan2(P[:,1],np.abs(P[:,0])-s.fx);q['c']=kar(q['c'],np.array([.55,.55,.55]),yum(.004,.003,np.abs(z-(s.diz-.085)))+yum(.004,.003,np.abs(z-(s.diz-.068))));q['h']=q['h']+np.sin(a*70)*.0005;return q
M('siyah','kumas',(.017,.017,.019),ip=1500,kivrim=.0045,fn=forma_b,kir=.08);M('sorty','kumas',(.015,.015,.017),ip=1600,kivrim=.005,fn=sort_b,kir=.08);M('corapm','kumas',(.017,.017,.018),ip=1700,kivrim=0,fn=corap_b,kir=.1)
M('lastik','kaucuk',(.02,.02,.022),pur=.55);M('metal','metal',(.6,.6,.62),pur=.3);M('cam_s','ekran',(.01,.012,.016),pur=.08);M('ip','kumas',(.55,.05,.04),ip=2500);M('duduk','plastik',(.03,.03,.032),pur=.3);M('seffaf','plastik',(.55,.5,.45),pur=.35)
M('krm','deri',(.022,.022,.024),pur=.33,fn=s.ayk_boya('bag',cizgi=(.35,.36,.37)),kir=.25);M('dis','plastik',(.42,.43,.44),pur=.4)
s.alt('sort','sorty');fo=s.ust('forma','siyah',kol=.225,hedef=4300);ETK=fo['etek'];s.corap('corapm',hedef=800);s.ayakkabi('krampon','krm',2000);s.disler('dis');s.saat()
GF=agac(s.hi[1]);k=bl(kulak(s,-1));by=s.boyun[1]
s.par(birles([kure(.0095,tuple(k+[.010,-.012,-.006]),'lastik',8,s=(.8,1,1.15)),kut((.006,.010,.022),tuple(k+[.004,.006,-.012]),'lastik',.0025),boru(egri([k+[.012,-.004,.016],k+[.002,.010,.018],k+[-.001,.020,.002],k+[.004,.020,-.016]],3),.0026,'lastik',5)]),'Head')
q0=k+[.004,.020,-.016];q1=np.array([-.062,.050,by+.020]);t=np.linspace(0,1,26);yol=q0*(1-t[:,None])+q1*t[:,None]+np.stack([0*t,.016*np.sin(t*PI),0*t],1);s.par(boru(yol+np.stack([.0035*np.cos(t*2*PI*6),.0035*np.sin(t*2*PI*6),0*t],1),.0014,'seffaf',4,yukari=(0,1,0)),'Neck')
# düdük ipi: yakanın dışından omuza, enseye
Y=[indir(GF,(x,-.5,z),(0,1,0),.0028) for x,z in((.078,by-.075),(.066,by-.115),(.046,by-.165),(.024,by-.225),(.004,by-.275))]
U=[indir(GF,(.062,.5,by-.02),(0,-1,0),.0028),indir(GF,(.092,.030,2.),(0,0,-1),.0028,2),indir(GF,(.092,-.005,2.),(0,0,-1),.0028,2),indir(GF,(.088,-.035,2.),(0,0,-1),.0028,2)];Z0=indir(GF,(0,.5,by-.012),(0,-1,0),.0028)
yo=egri([Z0]+U+Y,3);ip=boru(yo,.0019,'ip',5);sag=ayna(ip);s.par(ip);s.par(sag)
p=Y[-1]+[-.004,-.008,-.020];s.par(birles([sil(.0115,.018,tuple(p+[0,0,-.004]),'duduk',14,'x',pah=.002),kut((.016,.030,.0095),tuple(p+[0,-.018,.0025]),'duduk',.002),sil(.0045,.003,tuple(p+[0,0,.0105]),'metal',8,'x'),kut((.010,.006,.002),tuple(p+[0,-.012,.0078]),'cam_s',0)]),'Spine2')
s.bitir_kisi('skin_middleage_caucasian_male.jpg',25000,sac='short04',sakal=sakalci(s,.30,(62,58,62),.0),ekyakin=[((20,5),(0,0,1.33),.30),((35,12),(0,-.03,.08),.2)])
