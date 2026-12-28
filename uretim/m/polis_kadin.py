import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
K=sys.argv[0].endswith('kadin.py')
s=Kisi('polis_kadin' if K else 'polis_erkek',1.70 if K else 1.81,'female' if K else 'male',yas=30 if K else 34,kas=.58 if K else .68,kilo=.45 if K else .52,boy=.55,ek={} if K else {'chin/chin-width-incr':.4,'head/head-square':.25});temel(s)
L=(.012,.018,.045)
def ub(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.12;t,k=s.kolT(P);d=np.abs(x)-.016;q['h']=q['h']+on*yum(.001,-.001,d)*.0012;q=dug_sira(q,x,z,np.arange(ETK+.06,s.boyun[1]-.02,.085),on,(.05,.055,.07));q['h']=cizgi(cizgi(q['h'],s.ag('gomlek','kol',P)-.030),s.ag('gomlek','etek',P)-.02)
    for sx in(-1,1): q=cep(q,x*sx-.092,z-s.omuz[1]+.150,.052,.062,on,.036,(.35,.35,.36))
    a=(k&(np.abs(t-.115)<.034)&(np.abs(y-.0)<.032));return q
def pb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];w=(N[:,0]*np.sign(x)>.5);q['h']=cizgi(q['h'],y-.005,m=w);q=cep(q,y+.0,z-(s.diz+.15),.075,.09,w,.04);q['h']=cizgi(q['h'],np.abs(np.abs(x)-s.fx),.0012,.0010,(N[:,1]<-.5)*(z<.85));return q
M('gomlekm','kumas',L,ip=1500,kivrim=.005,fn=ub,kir=.06);M('pantm','kumas',(.010,.014,.032),ip=1200,kivrim=.006,fn=pb,kir=.1);M('ykm','kumas',L,ip=1500,kir=.04);M('kepm','kumas',(.010,.015,.040),ip=1300,kir=.04);M('siper','deri',(.010,.010,.011),pur=.16,kir=.05)
M('ayk','deri',(.014,.013,.013),pur=.28,fn=s.ayk_boya('bag',g=(.014,.013,.013),tb=(.02,.02,.02),bagr=(.02,.02,.02),tabh=.015),kir=.15)
s.ayakkabi('bot','ayk',1500,alt='shoes03');s.alt('pant','pantm',paca=s.bilek+.002,bol=(.010,.026),us=.55,hedef=2200,kare=34)
u=s.ust('gomlek','gomlekm',kol=.245,yaka=.014,etek_=0,alt=.012,hedef=3400,bol=(.012,.012),katman=.002);ETK=u['etek'];s.yakacik(u,'ykm',dik=.020,kat=.036,ac=.008,uc=.022,on=.012,n=26);apolet(s,'ykm',T=agac(s.hi[2]))
s.kemer('deri_k','metal',z=.052,gen=.044,pay=.005,obj=s.hi[1:3]);P,N=s.kemP;c=s.hip+.052
def tak(aci,o,dz=0):
    a=math.radians(aci);i=int(np.argmin(np.abs(((np.arctan2(P[:,0],-P[:,1]+s.E['Hips'][2]*-1)-a+PI)%(2*PI))-PI)));n=N[i];koy(o,tuple(P[i]+n*.004+[0,0,dz]),(0,0,math.degrees(math.atan2(n[0],-n[1]))));s.par(o,'Hips')
tak(-78,birles([kut((.052,.036,.150),(0,-.020,-.060),'deri_k',.010,seg=2),kut((.030,.030,.060),(0,-.020,.040),'siyahp',.006)]),-.0);tak(72,birles([kut((.058,.026,.092),(0,-.015,-.022),'deri_k',.007),kut((.060,.028,.030),(0,-.015,.020),'deri_k',.006)]));tak(105,birles([sil(.016,.15,(0,-.018,-.045),'siyahp',10,pah=.003)]));tak(-120,kut((.080,.026,.070),(0,-.015,-.010),'deri_k',.008))
tak(-40,birles([kut((.050,.030,.095),(0,-.017,.0),'siyahp',.006),sil(.005,.07,(.016,-.017,.08),'siyahp',6)]))
T=agac(s.hi[2]);rozet(s,.092,s.omuz[1]-.075,T=T);o=s.par(birles([kut((.060,.003,.016),(0,0,0),'metal',.001)]),None) if 0 else None
p=indir(T,(-.092,-.6,s.omuz[1]-.076),(0,1,0),.002);h=T.ray_cast(Vc((-.092,-.6,s.omuz[1]-.076)),Vc((0,1,0)),1.)[1];o=kut((.058,.003,.015),(0,0,0),'metal',.001);o.data.transform((-h).to_track_quat('Y','Z').to_matrix().to_4x4());koy(o,tuple(p));s.par(o,None)
s.saat();kep(s,'kepm','siyahp','siper')
if K: s.bitir_kisi('skin_young_caucasian_female2.jpg',20000,'yalikent',sac='rehmanpolanski_hair_bun_brown',sacrenk=(.040,.024,.015),kas='eyebrow001',kasrenk=(.035,.022,.015),kirp='eyelashes02',tenhedef=5400,sachedef=1900,ekyakin=[((25,6),(0,0,1.15),.42),((160,8),(0,0,1.15),.45)])
else: s.bitir_kisi('skin_young_caucasian_male.jpg',20000,'yalikent',sac=None,tenhedef=6600,sakal=sakalci(s,.10,(80,72,74),0),ekyakin=[((25,6),(0,0,1.2),.42),((160,8),(0,0,1.2),.45)])
