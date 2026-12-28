import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
M('beyaz','boya',(.76,.78,.78),pur=.28,kir=.12);M('ahs','ahsap',(.46,.31,.18),pur=.4,kir=.1);M('turkuaz','boya',(.03,.33,.36),pur=.35);M('tas','mermer',(.72,.72,.70),pur=.2);M('led','isik',(.7,.85,.9),isik=(.45,.65,.7));M('kagit','boya',(.80,.80,.78),pur=.8)
def ek(P,N,q): z=P[:,2];x=P[:,0];b=((z*40)%1<.35)*((np.sin(np.floor(z*40)*7.1+x*0)*.1+.12)>np.abs((x%.5)-.25));q['c']=np.where(b[:,None],np.array([.45,.6,.65]),np.array([.02,.12,.18]));return q
M('ekr','ekran',(.02,.1,.2),pur=.12,fn=ek)
T=Tasit('hastane_bankosu',None);D=T.D
def yay(r0,r1,z0,z1,a0,a1,mat,n=22): # kavisli banko: merkez (0,2.4)
    G=[]
    for a in np.linspace(a0,a1,n): c,s=math.sin(a),-math.cos(a);G.append([(c*r,2.4+s*r,z) for r,z in((r1,z0),(r1,z1),(r0,z1),(r0,z0))])
    return yuzey(G,mat,0,kapaliv=True,aci=30)
def kap(o):
    bm=bmesh.new();bm.from_mesh(o.data);e=[x for x in bm.edges if len(x.link_faces)==1];bmesh.ops.holes_fill(bm,edges=e,sides=0);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();o.data.set_sharp_from_angle(angle=math.radians(30));return o
A=.62
D+=[kap(yay(2.62,2.70,.10,1.08,-A,A,'beyaz')),kap(yay(2.60,2.66,.0,.10,-A,A,'sasi')),kap(yay(2.46,2.80,1.08,1.12,-A-.01,A+.01,'tas')),kap(yay(1.98,2.62,.72,.755,-A,A,'ahs')),kap(yay(2.698,2.708,1.035,1.055,-A,A,'led'))]
# ahşap çıta kaplama orta bölüm, turkuaz şerit
for a in np.linspace(-.30,.30,25): c,s=math.sin(a),-math.cos(a);D.append(kut((.035,.02,.80),(c*2.708,2.4+s*2.708,.57),'ahs',.003,rot=(0,0,math.degrees(a))))
D+=[kap(yay(2.699,2.706,.42,.50,-A,-.335,'turkuaz',8)),kap(yay(2.699,2.706,.42,.50,.335,A,'turkuaz',8))]
# engelli bölümü (alçak) sağda, yan kapak panoları
for q in(-1,1): a=q*A;c,s=math.sin(a),-math.cos(a);D.append(kut((.05,.74,1.08) if q<0 else (.05,.74,.74),(c*2.33,2.4+s*2.33,.54 if q<0 else .37),'beyaz',.008,rot=(0,0,math.degrees(a))))
D+=[kap(yay(2.0,2.74,.72,.76,A+.02,A+.36,'tas',9)),kap(yay(2.60,2.68,.10,.72,A+.02,A+.34,'beyaz',9))];a=A+.34;c,s=math.sin(a),-math.cos(a);D.append(kut((.05,.62,.72),(c*2.35,2.4+s*2.35,.36),'beyaz',.008,rot=(0,0,math.degrees(a))))
# içerisi: çekmece, monitörler, klavye, telefon, dosya
def yer(a,r): return math.sin(a)*r,2.4-math.cos(a)*r,math.degrees(a)
for a in(-.36,.30):
    x,y,g=yer(a,2.42);o=[kut((.54,.03,.32),(0,0,1.02),'siyah',.008),kut((.51,.004,.29),(0,.017,1.02),'ekr',0),kut((.05,.03,.12),(0,-.03,.84),'siyah',.005),kut((.22,.16,.012),(0,.0,.762),'siyah',.004),kut((.42,.14,.018),(0,.22,.765),'siyah',.005),kut((.40,.12,.006),(0,.22,.776),'ic2',.001),kut((.06,.10,.028),(.28,.22,.77),'siyah',.012)];D.append(koy(birles(o),(x,y,0),(0,0,g)))
    x,y,g=yer(a+.17,2.3);o=[kut((.42,.5,.60),(0,0,.36),'beyaz',.008)]+[kut((.38,.02,.17),(0,.255,.17+i*.19),'beyaz',.005) for i in range(3)]+[kut((.12,.015,.012),(0,.272,.22+i*.19),'krom',.003) for i in range(3)];D.append(koy(birles(o),(x,y,0),(0,0,g)))
x,y,g=yer(-.05,2.40);D.append(koy(birles([kut((.17,.21,.045),(0,0,.778),'siyah',.012),kut((.05,.20,.04),(-.055,0,.81),'siyah',.015),kut((.07,.05,.01),(.035,-.06,.803),'camk',.002)]),(x,y,0),(0,0,g)))
for i,(a,r) in enumerate(((-.17,2.32),(.12,2.35))): x,y,g=yer(a,r);D+=[kut((.21,.297,.012+.01*k),(x+.01*k,y,.763+.014*k),['kagit','turkuaz','kagit'][k],.001,rot=(0,0,g+k*7)) for k in range(3)]
x,y,g=yer(.44,2.62);D+=[torna([(.035,0),(.038,.01),(.034,.13),(.012,.15),(.012,.175),(0,.175)],'far' if 0 else 'beyaz',14,(x,y,1.12)),boru([(x,y,1.30),(x,y,1.325),(x+.02,y-.035,1.32)],.005,'siyah',6)]
x,y,g=yer(-.48,2.62);D+=[kut((.24,.10,.16),(x,y,1.20),'beyaz',.004,rot=(-12,0,g)),kut((.10,.004,.14),(x-.055,y-.055,1.215),'turkuaz',0,rot=(-12,0,g)),kut((.10,.004,.14),(x+.055,y-.05,1.215),'kagit',0,rot=(-12,0,g))]
for i in range(4): D.append(kut((.05,.004,.05) if 0 else (.16-.0*i,.05,.16) if i<2 else (.05,.05,.16),(0,-.308,.63),'turkuaz',.004)) if i==0 else 0
D.append(kut((.05,.03,.17),(0,-.336,.62),'beyaz',.003));D.append(kut((.17,.03,.05),(0,-.336,.62),'beyaz',.003))
T.bitir(8000,pahr=.004,yakin=[((25,12),(0,0,.8),1.1),((205,28),(0,.2,.8),1.1)])
