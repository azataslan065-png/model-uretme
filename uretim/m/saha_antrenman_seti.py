import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
M('turuncu','plastik',onalti('ef5a0c'),pur=.45,esk=.3,kir=.5);M('sari','plastik',onalti('f2cf12'),pur=.42,esk=.3,kir=.45);M('siyah','kaucuk',(.025,.025,.027));M('gri','plastik',(.35,.36,.37),pur=.4);M('serit','kumas',(.04,.04,.045),ip=1500);M('beyaz','plastik',(.7,.7,.69),pur=.4)
L=[]
# huni
def tab(a,h,r=.03): return cek([(sx*(a-r)+r*math.cos(t)*1,sy*(a-r)+r*math.sin(t)) for sx,sy,q in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for t in np.radians([q,q+45,q+90])],h,'turuncu',(0,0,h/2),pah=.004)
hu=birles([tab(.105,.014),torna([(.080,.013),(.074,.022),(.030,.270),(.027,.294),(.022,.300),(.016,.300),(.016,.292),(.020,.27)],'turuncu',24,alt=False,ust=False),torna([(.0612,.092),(.0632,.093),(.0520,.160),(.0500,.159)],'beyaz',24,alt=False,ust=False)],'huni')
hu.location=(-.75,0,0)
di=torna([(.098,.001),(.100,.004),(.096,.010),(.060,.046),(.034,.0535),(.029,.0525),(.029,.049),(.033,.0495),(.058,.041),(.092,.006),(.093,.001)],'sari',28,ad='disk',alt=False,ust=False)
bm=bmesh.new();bm.from_mesh(di.data);bm.free();di.name='disk';di.location=(-.45,-.0,0)
sl=birles([torna([(.13,0),(.135,.006),(.132,.020),(.10,.040),(.045,.058),(.030,.075),(.024,.095)],'siyah',22),sil(.0125,1.51,(0,0,.845),'turuncu',10,kapak=False),kure(.0135,(0,0,1.592),'siyah',8,s=(1,1,.62))]+[sil(.0129,.12,(0,0,z),'beyaz',10,kapak=False) for z in(.55,1.05,1.45)],'slalom_diregi');sl.location=(-.10,0,0)
P=egri([(-.25,0,.008),(-.25,0,.13),(-.243,0,.205),(-.215,0,.232),(-.14,0,.236),(.14,0,.236),(.215,0,.232),(.243,0,.205),(.25,0,.13),(.25,0,.008)],2)
en=birles([boru(P,.0115,'sari',8)]+[boru([(s*.25,-.12,.0115),(s*.25,.12,.0115)],.0115,'sari',8) for s in(-1,1)]+[boru([(s*.25,t*.122,.0118),(s*.25,t*.085,.0118)][::t],.0118*1.15,'siyah',8) for s in(-1,1) for t in(-1,1)],'engel');en.location=(.50,0,0)
for o in(en,):pass
B=[]
for s in(-1,1): B.append(kut((.032,2.0,.003),(s*.20,0,.0015),'serit',0))
for i in range(5): B.append(kut((.47,.038,.006),(0,-.88+i*.44,.006),'sari',.0015))
me=birles(B,'merdiven');me.location=(1.15,0,0)
A=[hu,di,sl,en,me];bpy.context.view_layer.update()
for o in A: a,b=kutu([o]);o.location.z-=a[2]
bpy.context.view_layer.update()
pisir('saha_antrenman_seti','set',A,2048,.002);bitir('saha_antrenman_seti','saha',3000,gor=((25,22),(160,18)),yakin=[((15,20),(-.55,0,.12),.35)])
