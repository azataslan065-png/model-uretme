import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('kurye',1.77,'male',yas=27,kas=.55,kilo=.48,boy=.5);temel(s)
def ub(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.1;t,k=s.kolT(P);q=fermuar(q,x,on,z,.006,(.28,.28,.29));q['h']=cizgi(cizgi(q['h'],s.ag('mont','kol',P)-.035),s.ag('mont','etek',P)-.035);dr=k*yum(.052,.050,np.abs(t-.34+.02))*(N[:,1]>-.6);q['h']=q['h']+k*(yum(.055,.054,np.abs(t-.325))*.0018);q['c']=kar(q['c'],np.array([.045,.046,.050]),k*yum(.055,.054,np.abs(t-.325)))
    q=reflektor(q,yum(.0055,.0047,np.abs(z-s.omuz[1]+.125))*(~k)+yum(.0055,.0047,np.abs(t-.12))*k);q['c']=kar(q['c'],np.array([.055,.056,.060]),yum(s.omuz[1]-.118,s.omuz[1]-.120,-z*-1)*0)
    for sx in(-1,1): w=on*(np.abs(z-ETK-.12)<.062);q=fermuar(q,x*sx-.112+(z-ETK-.12)*.35,w,z,.0035,(.28,.28,.29))
    return q
def pb(P,N,q): q=pantolon_boya(s,False,.5)(P,N,q);z=P[:,2];d=np.maximum(np.abs(np.abs(P[:,0])-s.fx)-.062,np.abs(z-s.diz-.01)-.10);w=N[:,1]<-.1;q['h']=q['h']+w*yum(.001,-.001,d)*.0022+w*(d<0)*np.sin(z*2*PI/.022)*.0006;return q
M('montm','kumas',(.016,.017,.019),ip=900,kivrim=.007,fn=ub,kir=.08,pur=.55);M('ykm','kumas',(.018,.019,.021),ip=900,pur=.6);M('pantm','kumas',(.022,.024,.030),ip=1100,kivrim=.007,fn=pb,kir=.15);M('kaskm','boya',(.030,.031,.034),pur=.18,esk=.15,kir=.1,altrenk=(.1,.1,.1));M('kasks','boya',onalti('d8501a'),pur=.2,esk=.2,kir=.1,altrenk=(.1,.05,.03));M('vizor','ekran',(.012,.014,.018),pur=.04);M('ic','kumas',(.03,.03,.032),ip=900)
bot(s,renk=(.02,.02,.021),hedef=1600);s.alt('pant','pantm',paca=s.bilek+.004,bol=(.012,.026),us=.55,hedef=2300,kare=34);u=s.ust('mont','montm',kol=s.kollen-.006,yaka=.014,etek_=.040,hedef=3900,bol=(.022,.020),katman=.004,bukul=.2);ETK=u['etek'];s.yakacik(u,'ykm',dik=.052,kat=0)
M('eldm','deri',(.018,.018,.019),pur=.6,kir=.1);s.siki('eldiven','eldm',lambda V:np.max([np.where(s.kw[y],s.kt(V,y)-(s.kollen-.045),-9.) for y in('Left','Right')],0),.0022,1500,1)
# tam yüz kask
b=s.bas();g=s.goz();c=np.array([0,b['cy']+.002,g[2]+.008]);R=np.array([b['rx']+.040,b['ry']+.036,b['tp']-c[2]+.034]);n=30;EL=np.array([-1.02,-.86,-.66,-.44,-.22,0,.22,.44,.66,.88,1.1,1.32,1.57])
def yz(a,e,k=1.): 
    ce=math.cos(e) if e>0 else math.cos(e*.80);zz=math.sin(e)*R[2] if e>0 else math.sin(e)*R[2]*1.02;ce_=ce*(1+.10*max(0,math.cos(a))**3*(e<-.3));return np.array([math.sin(a)*R[0]*ce_*k,-math.cos(a)*R[1]*ce_*k*(1+.06*max(0,math.cos(a))**6*(e<0)),zz*(k if e>0 else 1)])+c
A=np.arange(n)/n*2*PI-PI;G=[[yz(a,e) for a in A] for e in EL];k=yuzey(G,'kaskm',kapaliv=True,aci=60);bm=bmesh.new();bm.from_mesh(k.data)
def gozacik(p): d=(np.array(p)-c)/R;a=math.atan2(d[0],-d[1]);return abs(a)<1.18 and -.40<d[2]<.46
bmesh.ops.delete(bm,geom=[f for f in bm.faces if gozacik(f.calc_center_median())],context='FACES');bm.to_mesh(k.data);bm.free();m=k.modifiers.new('s','SOLIDIFY');m.thickness=.022;m.offset=-1;uygula(k);k.data.set_sharp_from_angle(angle=math.radians(50));L=[k]
an=np.linspace(-1.30,1.30,17);L.append(yuzey([[yz(a,e,1.018) for a in an] for e in np.linspace(-.42,.52,7)],'vizor',.003,aci=70))
for sx in(-1,1): L.append(sil(.024,.012,tuple(yz(sx*1.42,.06,1.03)),'kasks',14,'x',pah=.004))
L.append(yuzey([[yz(PI+w*(.10+.05*j)*(1-.5*abs(j/6-.5)),e,1.006) for w in(-1,1)] for j,e in enumerate(np.linspace(.05,1.35,7))],'kasks',.003));L.append(yuzey([[yz(w*.10,e,1.007) for w in(-1,0,1)] for e in np.linspace(.62,1.4,6)],'kasks',.003))
for sx in(-1,1): L.append(kut((.030,.006,.014),tuple(yz(sx*.42,-.62,1.012)),'vizor',.002,rot=(0,0,sx*24)))
s.par(birles(L),'Head')
s.bitir_kisi('skin_young_caucasian_male.jpg',20000,'yalikent',sac=None,sakal=sakalci(s,.22,(60,52,54),0),tenhedef=5400,ekyakin=[((25,6),(0,0,1.18),.42),((150,8),(0,0,1.62),.24)])
