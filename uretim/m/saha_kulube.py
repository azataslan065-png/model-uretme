import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
M('iskelet','boya',onalti('2f3338'),pur=.42,esk=.35);M('civata','metal',(.55,.55,.56),pur=.35);M('zemin','kaucuk',(.028,.029,.031));M('basamak','metal',(.42,.43,.45),pur=.45,firca='x');M('koltuk_k','deri',onalti('123a8c'),pur=.45);M('koltuk_y','deri',(.03,.031,.035),pur=.5);M('plastik','plastik',(.03,.03,.033),pur=.5);M('fitil','kaucuk',(.02,.02,.02))
W,D,H=8.,2.,2.3;I=[]
# yan kesit: arkada dik, yukarıda kıvrılıp öne uzanan kaburga (y: ön -1, arka +1)
kes=egri([(.90,.12),(.93,.9),(.90,1.55),(.70,2.02),(.28,2.22),(-.35,2.235),(-.93,2.12)],5)
pr=[(-.03,-.022),(.03,-.022),(.03,.022),(-.03,.022)]
X=np.linspace(-W/2+.04,W/2-.04,6)
for x in X: I.append(boru([(x,y,z) for y,z in kes],1.,'iskelet',profil=pr,yukari=(1,0,0) if 0 else None,aci=60))
for x in(X[0],X[-1]):
    I.append(boru([(x,-.93,.12),(x,-.93,2.12)],1,'iskelet',profil=pr));I.append(boru([(x,.90,1.05),(x,-.93,1.05)],1,'iskelet',profil=[(-.02,-.02),(.02,-.02),(.02,.02),(-.02,.02)]))
for i in(3,8,13,20,25,30): y,z=kes[i];I.append(boru([(-W/2+.04,y,z),(W/2-.04,y,z)],1,'iskelet',profil=[(-.018,-.02),(.018,-.02),(.018,.02),(-.018,.02)]))
# taban
I+=[kut((W,1.86,.10),(0,.07,.05),'iskelet',.008),kut((W-.1,1.78,.022),(0,.07,.111),'zemin',.004)]
I+=[kut((W-.2,.14,.06),(0,-.93,.03),'basamak',.006)]
# koltuk: kapalı kesitli minder gövdesi, tek koltuk pişer, 9 kopya aynı dokuyu paylaşır
def dikis(P,N,q):
    c,h,r=q['c'],q['h'],q['r'];x=np.abs(P[:,0]);z=P[:,2];s=z>.60;g=np.where(s,np.interp(z,[.6,.75,1.0,1.15],[.115,.135,.13,.10]),.125);on=(N[:,1]<-.25)*s+(N[:,2]>.35)*(~s)
    ic=on*yum(.004,-.004,x-g)*np.where(s,yum(1.17,1.155,z)*yum(.63,.645,z),yum(-.355,-.34,P[:,1]));u=np.where(s,z,P[:,1]);dl=(np.sin(P[:,0]*PI/.008)*np.sin(u*PI/.008))**8
    c=kar(c,np.array([.035,.036,.042]),ic);h=h-dl*ic*.0008-np.exp(-((x-g)/.0028)**2)*on*.0022*(ic*0+1)*np.where(s,z<1.17,1)
    for z0 in(.78,.93,1.08): h-=np.exp(-((z-z0)/.004)**2)*ic*.003
    for y0 in(-.12,-.24): h-=np.exp(-((P[:,1]-y0)/.004)**2)*ic*(~s)*.003
    dk=on*np.exp(-((x-g-.007)/.0011)**2)*(np.sin(u*2*PI/.007)>-.2);c=kar(c,np.array([.7,.7,.72]),dk*.8);h+=dk*.0004
    ck=np.exp(-((N[:,1]-.0)/.12)**2)*s*0;r=r+ic*.2;return dict(c=c,h=h,r=r)
MATS['koltuk_k'].update(fn=dikis,kir=.2)
def kesit(y,z,g,on,ar,yk,eg):
    """y,z merkez; g yarı gen, on ön kalınlık, ar arka kalınlık, yk yanak, eg eğim"""
    P=[]
    for x in(-.62,-.3,0,.3,.62): P.append((x*g,-on))
    P+=[(.80*g,-on-yk),(.95*g,-on-yk*.95),(1.0*g,-on*.2-yk*.35),(.93*g,ar*.8),(.5*g,ar),(-.5*g,ar),(-.93*g,ar*.8),(-1.0*g,-on*.2-yk*.35),(-.95*g,-on-yk*.95),(-.80*g,-on-yk)]
    c,s=math.cos(eg),math.sin(eg);return [(x,y+v*c,z+v*s) for x,v in P]
SI=[(.045,.56,.20,.030,.03,.012,.15),(.055,.62,.225,.035,.035,.040,.15),(.10,.82,.24,.035,.035,.052,.18),(.145,1.02,.238,.035,.035,.045,.2),(.18,1.15,.205,.033,.033,.020,.2),(.20,1.22,.165,.036,.033,.006,.2),(.225,1.33,.155,.042,.035,.006,.2),(.24,1.40,.135,.036,.03,.004,.2),(.246,1.425,.10,.012,.012,0,.2)]
sirt=loft([kesit(*q) for q in SI],'koltuk_k',aci=80)
OT=[(-.425,.480,.17,.004,.02,.0,0),(-.41,.500,.205,.030,.035,.008,0),(-.33,.500,.23,.040,.045,.035,0),(-.12,.492,.24,.036,.045,.045,0),(.05,.488,.225,.034,.045,.035,0),(.085,.49,.19,.02,.03,.01,0)]
def yat(y,z,g,on,ar,yk,eg): return [(p[0],y,z-(p[1]-0)) for p in kesit(0,0,g,on,ar,yk,0)]
ot=loft([yat(*q) for q in OT],'koltuk_k',aci=80);koltuk=birles([sirt,ot],'koltuk')
L=[kut((.30,.30,.03),(0,-.15,.435),'plastik',0)]+[kut((.04,.32,.30),(s*.12,-.14,.275),'iskelet',0) for s in(-1,1)]+[kut((.05,.03,.26),(s*.13,.075,.545),'plastik',0,rot=(-10,0,0)) for s in(-1,1)]+[kut((.34,.40,.012),(0,-.13,.128),'iskelet',0)]
met=birles(L);SX=np.linspace(-3.52,3.52,9);ky=.44
pisir('saha_kulube','koltuk',[koltuk],1024,.004)
KL=[kop(koltuk,(x,ky,0)) for x in SX];I+=[kop(met,(x,ky,0)) for x in SX];bpy.data.objects.remove(koltuk);bpy.data.objects.remove(met);koltuk=birles(KL,'koltuk')
# cam: kaburgaların arasında, yan duvarlar
cam=[]
ko=kes[1:-1]
for a,b in zip(X,X[1:]): cam.append(yuzey([[(x,y,z) for y,z in ko[::2]] for x in(a+.03,b-.03)],'cam',.008,aci=60,orta=True))
yp=[(y-.02 if y>0 else y+.02,z-.03 if z>2 else z) for y,z in kes[1:-1:3]]
for x in(X[0],X[-1]): cam.append(cek([(-.90,.13)]+[(y,z) for y,z in yp]+[(-.90,2.07)],.008,'cam',(x,0,0),(90,0,90)))
MATS['cam']=dict(tur='x')
cam=birles(cam,'cam')
for x in(X[0],X[-1]):
    for z in(.4,.75,1.35,1.8): I.append(sil(.012,.010,(x+(.026 if x>0 else -.026),-.93,z),'civata',6,'x'))
gv=birles(I,'govde')
pisir('saha_kulube','govde',[gv],2048,.004)
cam.data.materials.clear();cam.data.materials.append(cammat('cam',(.42,.50,.52),.32,.08))
for p in cam.data.polygons:p.material_index=0
bitir('saha_kulube','saha',8000,yakin=[((25,8),(1.2,.2,.9),.75)])
