import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
M('ahs','ahsap',(.40,.26,.14),pur=.7,kir=.5);M('yesil','boya',(.02,.15,.07),pur=.5,kir=.5,esk=.4);M('cim','kumas',(.05,.22,.05),ip=120)
def tn(P,N,q): q['c']=np.where(((np.floor(P[:,0]/.24+20)%2)==0)[:,None],np.array([.03,.22,.09]),np.array([.78,.77,.72]));return q
M('tente','kumas',(.1,.4,.2),ip=500,fn=tn)
def mv(a,b,f=7,s=.0): 
    def fn(P,N,q): g=gur(P,[f,f,f],3,3);q['c']=kar(np.array(a),np.array(b),yum(.3,.75,g));q['h']=q['h']+gur(P,[220,220,220],1,1)*s;return q
    return fn
M('elma','plastik',(.5,.02,.02),pur=.28,fn=mv([.50,.012,.012],[.62,.22,.04]));M('portakal','plastik',(.8,.3,.02),pur=.45,fn=mv([.80,.27,.01],[.75,.35,.02],7,.0010));M('limon','plastik',(.8,.65,.05),pur=.4,fn=mv([.80,.62,.04],[.70,.62,.08],7,.0008));M('yelma','plastik',(.3,.5,.05),pur=.3,fn=mv([.26,.45,.03],[.48,.55,.08]));M('domates','plastik',(.6,.04,.02),pur=.22,fn=mv([.62,.03,.012],[.66,.10,.02]));M('karpuz','plastik',(.05,.2,.04),pur=.35,fn=lambda P,N,q:(q.__setitem__('c',np.where((np.sin(np.arctan2(N[:,1],N[:,0])*9+gur(P,[25,25,25],2,1)*6)>.2)[:,None],np.array([.015,.09,.02]),np.array([.16,.34,.06]))),q)[1]);M('muz','plastik',(.8,.6,.05),pur=.45,fn=mv([.80,.58,.04],[.55,.45,.05]));M('patl','plastik',(.03,.008,.035),pur=.2);M('kagit','kumas',(.75,.73,.66),ip=300);M('tarti','boya',(.55,.56,.57),pur=.4)
T=Tasit('meyve_tezgahi',None);D=T.D;rg=np.random.default_rng(3)
def z(y): return .78+(y+.55)*.36
# iskelet
for x in(-1.15,1.15): D+=[kut((.06,.06,2.12),(x,.52,1.06),'yesil',.006),kut((.06,.06,.74),(x,-.52,.37),'yesil',.006),kut((.05,1.04,.05),(x,0,.30),'yesil',.006),boru([(x,-.55,.74),(x,.55,1.13)],1,'yesil',profil=[(-.025,-.03),(.025,-.03),(.025,.03),(-.025,.03)],yukari=(0,0,1)),boru([(x,.52,2.06),(x,-.78,1.86)],1,'yesil',profil=[(-.02,-.025),(.02,-.025),(.02,.025),(-.02,.025)],yukari=(0,0,1)),boru([(x,.52,1.45),(x,-.05,1.97)],.014,'yesil',5)]
D+=[kut((2.36,.05,.10),(0,-.55,.74),'yesil',.006),kut((2.36,.05,.07),(0,.52,2.06),'yesil',.006),kut((2.36,.05,.06),(0,.52,.30),'yesil',.004)]
for i in range(6): D.append(kut((2.30,.13,.02),(0,-.44+i*.175,.315),'ahs',0))
eg=math.degrees(math.atan(.36));D.append(kut((2.36,1.16,.02),(0,0,z(0)-.02),'ahs',.0,rot=(eg,0,0)))
# kasalar 2 sıra x 4 + ürün
def urun(m,r,n1,n2,cx,cy,s=(1,1,1),kt=2,nn=8):
    pr=kure(r,(0,0,0),m,nn,s);L=[];bm=bmesh.new();bm.from_mesh(pr.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z<-r*.6],context='FACES');bm.to_mesh(pr.data);bm.free()
    for k in range(kt):
        for i in range(n1-k):
            for j in range(n2-k):
                x=cx+(i-(n1-1-k)/2)*r*2.0*s[0]+rg.normal(0,r*.08);y=cy+(j-(n2-1-k)/2)*r*1.95*s[1]+rg.normal(0,r*.08);L.append(kop(pr,(x,y,z(y)+.035+r*s[2]*.9+k*r*1.45*s[2]),(rg.normal(0,8),rg.normal(0,8),rg.random()*60 if s==(1,1,1) else rg.normal(0,8))))
    bpy.data.objects.remove(pr);return L
W=.555
for r,cy in((0,-.28),(1,.27)):
    for c in range(4):
        cx=(c-1.5)*.57;o=[kut((W,.012,.11),(0,q*.255,.055),'ahs',0) for q in(-1,1)]+[kut((.012,.51,.11),(q*W/2,0,.055),'ahs',0) for q in(-1,1)];k=birles(o);koy(k,(0,0,0),(eg,0,0));koy(k,(cx,cy,z(cy)-.005));D.append(k);D.append(kut((W-.02,.50,.012),(cx,cy,z(cy)+.03),'cim',0,rot=(eg,0,0)))
        m,rr,a,b,s,kt=[('domates',.044,5,5,(1,1,.88),1),('portakal',.048,5,5,(1,1,1),1),('elma',.047,5,5,(1,1,.92),1),('yelma',.047,5,5,(1,1,.92),1),('limon',.036,5,6,(1.35,1,1),1),('patl',.034,3,7,(2.6,1,1),1),('muz',0,0,0,0,0),('karpuz',.12,2,2,(1.05,.95,.95),1)][r*4+c]
        if m!='muz': D+=urun(m,rr,a,b,cx,cy,s,kt,12 if m=='karpuz' else 6)
        else:
            for i in range(3):
                for j in range(5): x=cx-.16+i*.155;y=cy+.12;a0=(j-2)*.10;D.append(boru([(x+math.sin(a0)*.21*t+(j-2)*.006,y-.20*t+(0),z(y-.2*t)+.05+.055*math.sin(t*PI)+.012*j%.03) for t in np.linspace(0,1,4)],[.007,.018,.018,.007],'muz',5))
        # etiket (yazısız)
        D.append(kut((.10,.003,.07),(cx,cy+.22,z(cy+.22)+.19),'kagit',0,rot=(-10,0,0)));D.append(sil(.003,.12,(cx,cy+.222,z(cy+.22)+.10),'ahs',4))
# alt raf: boş kasalar, çuval; terazi; poşet askısı
for x in(-.8,-.15): D+=[kut((.5,.36,.012),(x,0,.34),'ahs',0)]+[kut((.5,.012,.06),(x,q*.18,zz),'ahs',0) for q in(-1,1) for zz in(.40,.49)]+[kut((.012,.36,.06),(x+q*.25,0,zz),'ahs',0) for q in(-1,1) for zz in(.40,.49)]
D.append(torna([(.14,0),(.19,.06),(.20,.20),(.16,.33),(.10,.38),(.12,.42)],'kagit',12,(.62,0,.325),aci=80))
D.append(boru([(.95,-.30,1.90),(.95,-.30,1.72)],.006,'krom',5));D+=[sil(.085,.05,(.95,-.30,1.64),'tarti',18,'y',pah=.006),sil(.074,.052,(.95,-.30,1.64),'kagit',18,'y'),kut((.004,.054,.055),(.95,-.302,1.66),'stop',0,rot=(0,25,0))]+[boru([(.95+math.cos(a)*.01,-.30,1.57),(.95+math.cos(a)*.13,-.30+math.sin(a)*.13,1.36)],.003,'krom',4) for a in(.5,2.6,4.7)]+[torna([(0,1.33),(.08,1.335),(.135,1.365)],'krom',16,(.95,-.30,0),alt=False,ust=False)]
D.append(kut((.24,.03,.34),(-1.0,-.60,1.62) if 0 else (-.95,-.42,1.72),'kagit',.01))
# tente
D.append(yuzey([[(x,.60-1.50*t,2.13-.24*t-.04*math.sin(t*PI)*abs(math.sin((x+1.3)*2.4))) for t in np.linspace(0,1,5)] for x in np.linspace(-1.32,1.32,12)],'tente',.012));D.append(yuzey([[(x,-.905,1.89),(x,-.91,1.745+.03*abs(math.sin((x+1.32)/.24*PI)))] for x in np.linspace(-1.32,1.32,34)],'tente',.008))
T.bitir(8000,pahr=.002,yakin=[((20,25),(0,-.1,1.0),1.0)])
