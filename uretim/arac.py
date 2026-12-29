# Taşıt takımı: kesitlerden sarılan içi boş gövde, kesilmiş kapı/cam, teker, iç mekân. Ön −Y (GLB +Z)
from ur import *
from ur import _ob,_mat
import ur
def yv(poly,r=.05,n=3):
    """çokgen köşelerini yuvarla; r sayı ya da köşe başına liste"""
    P=[np.array(p[:2],float) for p in poly];N=len(P);R=r if hasattr(r,'__len__') else [r]*N;O=[]
    for i in range(N):
        a,b,c=P[i-1],P[i],P[(i+1)%N];u=(a-b)/np.linalg.norm(a-b);v=(c-b)/np.linalg.norm(c-b);an=math.acos(np.clip(u@v,-1,1));k=min(R[i]/math.tan(an/2),np.linalg.norm(a-b)*.48,np.linalg.norm(c-b)*.48) if R[i]>0 else 0
        if k<1e-4: O.append(tuple(b));continue
        for t in np.linspace(0,1,n+1): O.append(tuple((1-t)**2*(b+u*k)+2*t*(1-t)*b+t*t*(b+v*k)))
    return O
def yan(poly,x0,x1,mat='x',**k): return cek(poly,abs(x1-x0),mat,((x0+x1)/2,0,0),(90,0,90),**k)      # (y,z) çokgeni x boyunca
def onp(poly,y0,y1,mat='x',**k): return cek(poly,abs(y1-y0),mat,(0,(y0+y1)/2,0),(90,0,0),**k)        # (x,z) çokgeni y boyunca
class Govde:
    """yan profil: ust(y), alt(y), gen(y) yarı genişlik; bel: daralma başlangıcı; tum: tavanda daralma"""
    def __init__(s,ys,ust,alt,gen,bel=1.0,tum=.06,rt=.10,rb=.05,ro=.08,ra=.05,bomb=.015,karin=0.,nc=4,kal=.035,capn=3,uscurve=None):
        s.a=dict(ys=ys,ust=ust,alt=alt,gen=gen,bel=bel,tum=tum,rt=rt,rb=rb,ro=ro,ra=ra,bomb=bomb,karin=karin,nc=nc,capn=capn);s.kal=kal
        o=s._ag(0);s.me=o.data;s.me.use_fake_user=True;bpy.data.objects.remove(o)
    def halka(s,y,c):
        a=s.a;f=lambda v:float(np.interp(y,*v)) if isinstance(v,tuple) else v
        zu,za,w=f(a['ust'])-c,f(a['alt'])+c,f(a['gen'])-c;bl=f(a['bel']);tm=f(a['tum']);H=zu-za;rt=min(f(a['rt']),H*.45);rb=min(f(a['rb']),H*.3);n=a['nc'];wt=w-tm*np.clip((zu-bl)/max(.2,f((np.array([-9,9]),np.array([0.,0.])) if 0 else 1)*1.0),0,1.6) if zu>bl else w;wt=max(wt,rt+.05);L=[(0,za)]
        for t in np.linspace(0,1,n+1): q=(1-t)*PI/2;L.append((w-rb+rb*math.cos(q),za+rb-rb*math.sin(q)))
        zm=min(max(bl,za+rb+.02),zu-rt-.01)
        L.append((w+a['karin']*.6,za+rb+(zm-za-rb)*.33));L.append((w+a['karin'],za+rb+(zm-za-rb)*.68))
        if zm<zu-rt-.02: L.append((w,zm));L.append(((w+wt)/2,(zm+zu-rt)/2))
        else: L.append((w,zm-.005));L.append(((w+wt)/2,zm))
        for t in np.linspace(0,1,n+1): q=t*PI/2;L.append((wt-rt+rt*math.cos(q),zu-rt+rt*math.sin(q)))
        L.append((wt*.45,zu+a['bomb']*.8));L.append((0,zu+a['bomb']));L=np.array(L);return np.concatenate([L,(L[1:-1]*[-1,1])[::-1]])
    def _ag(s,c):
        a=s.a;ys=np.array(a['ys'],float);K=[];y0,y1=ys[0],ys[-1];n=a['capn']
        def kap(y,r,sg):
            o=[]
            for t in np.linspace(0,1,n+1)[:-1] if sg<0 else np.linspace(1,0,n+1)[1:]:
                q=t*PI/2 if sg<0 else t*PI/2;ins=r*(1-math.sin(q)) if sg<0 else r*(1-math.sin(q));d=r*(1-math.cos(q));yy=y+sg*0+(r-r*math.sin(q)*1 if 0 else 0)
                o.append((y+(r*(1-math.cos(q))*0+ (r*(1-math.sin(PI/2-q))) )*(-sg),c+r*(1-math.cos(PI/2-q))))
            return o
        ro,ra=a['ro'],a['ra'];P=[(y0+ro*(1-math.cos(t)),ro*(1-math.sin(t))) for t in np.linspace(0,PI/2,n+1)[:-1]]
        for y,ins in P: K.append([(x,y,z) for x,z in s.halka(y,c+ins)])
        for y in ys:
            if y0+ro-1e-6<=y<=y1-ra+1e-6:K.append([(x,y,z) for x,z in s.halka(y,c)])
        for t in np.linspace(PI/2,0,n+1)[1:]: K.append([(x,y1-ra*(1-math.cos(t)),z) for x,z in s.halka(y1-ra*(1-math.cos(t)),c+ra*(1-math.sin(t)))])
        o=loft(K,'x',aci=40);return o
    def kabuk(s,mat,kal=None,ic=0.):
        """içi boş gövde"""
        o=bpy.data.objects.new('g',s.me.copy());bpy.context.collection.objects.link(o);o.data.materials.clear();o.data.materials.append(_mat(mat))
        if ic: m=o.modifiers.new('d','DISPLACE');m.strength=-ic;m.mid_level=0;uygula(o)
        m=o.modifiers.new('s','SOLIDIFY');m.thickness=kal or s.kal;m.offset=-1;m.use_even_offset=False;uygula(o);return o
def cikar(o,L,sil_=True):
    """kesicileri birleştirip çıkar"""
    for c in (L if isinstance(L,(list,tuple)) else [L]): bol(o,c if sil_ else kop(c))
    return o
def al(o,c,mat=None,sil_=False):
    """o ile c kesişimi (o'nun kopyası)"""
    n=kop(o);bol(n,kop(c),'INTERSECT')
    if mat: _bom(n,mat)
    if sil_: bpy.data.objects.remove(c)
    return n
def _bom(o,mat): 
    o.data.materials.clear();o.data.materials.append(_mat(mat));o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons));return o
boya_=_bom
def buyut(poly,d):
    """çokgeni dışa d kadar aç (yaklaşık)"""
    P=np.array([p[:2] for p in poly],float);c=P.mean(0);A=np.roll(P,1,0);B=np.roll(P,-1,0);e1=P-A;e2=B-P;n1=np.stack([e1[:,1],-e1[:,0]],1);n2=np.stack([e2[:,1],-e2[:,0]],1);n1/=np.linalg.norm(n1,axis=1,keepdims=True)+1e-9;n2/=np.linalg.norm(n2,axis=1,keepdims=True)+1e-9;n=n1+n2;n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;s=np.sign(((P-c)*n).sum(1).sum());return [tuple(q) for q in P+n*s*d]
def mal(boya=(.7,.7,.7),kir=.35,**k):
    M('govde_b','boya',boya,pur=.26,esk=.10,kir=kir,**k);M('siyah','plastik',(.018,.018,.02),pur=.55,kir=.4,alt=.6);M('sasi','boya',(.022,.022,.024),pur=.6,kir=.7);M('krom','metal',(.75,.76,.77),pur=.14,kir=.2);M('alum','metal',(.62,.63,.64),pur=.36,kir=.3);M('lastik','kaucuk',(.022,.022,.023),kir=.6,fn=lastik_fn);M('jant','metal',(.60,.61,.62),pur=.30,kir=.45)
    M('x','plastik',(.02,.02,.022),pur=.6,kir=.3)
    M('far','ekran',(.70,.74,.76),pur=.08);M('fark','isik',(.9,.93,.95),isik=(.55,.57,.6));M('stop','ekran',(.42,.012,.010),pur=.12);M('sinyal','ekran',(.75,.26,.02),pur=.12);M('ic','plastik',(.060,.062,.066),pur=.75,kir=.1);M('ic2','plastik',(.16,.16,.165),pur=.8,kir=.1);M('koltuk','kumas',(.045,.050,.062),ip=900,kir=.1);M('zemin','kaucuk',(.05,.05,.052),kir=.4);M('camk','ekran',(.012,.013,.015),pur=.07);M('ayna','metal',(.85,.87,.88),pur=.05,kir=.0);M('plaka','boya',(.78,.78,.76),pur=.4)
def lastik_fn(P,N,q):
    L=getattr(ur,'_LR',None)
    if L is None: return q
    r=np.hypot(P[:,1],P[:,2]);a=np.arctan2(P[:,2],P[:,1]);x=P[:,0];tr=yum(L*.965,L*.975,r);b=np.abs(((a*40/(2*PI)+np.abs(x)*9)%1)-.5)<.36;yk=np.minimum(np.abs(x-0),np.abs(np.abs(x)-.052))>.006;q['h']=q['h']+tr*(b&yk)*.006;q['c']=q['c']*(1+tr*(b&yk)*.35)[:,None];hl=np.exp(-((r-L*.80)/.003)**2)*.0012;q['h']=q['h']+hl;return q
def teker(R_,g,jr,tip='oto',ad='teker',kol=5,n=28,bij=True):
    """merkezde, ekseni x; dış yüz +x"""
    ur._LR=R_;h=g/2;L=[torna([(jr,-h*.86),(jr*1.04,-h*.93),(R_*.86,-h*1.0),(R_*.955,-h*.90),(R_,-h*.66),(R_,h*.66),(R_*.955,h*.90),(R_*.86,h*1.0),(jr*1.04,h*.93),(jr,h*.86)],'lastik',n,rot=(0,90,0),alt=False,ust=False,aci=50)]
    L.append(torna([(jr*.98,-h*.8),(jr*.93,-h*.4),(jr*.93,h*.55),(jr*1.0,h*.80),(jr*1.045,h*.90),(jr*1.0,h*.94),(jr*.95,h*.80)][::-1],'jant',24,rot=(0,90,0),alt=False,ust=False))
    if tip=='oto':
        L.append(torna([(jr*.93,h*.05),(jr*.30,h*.10),(0,h*.10)],'siyah',20,rot=(0,90,0),alt=False,ust=False));L.append(torna([(jr*.27,h*.55),(jr*.25,h*.78),(jr*.12,h*.84),(0,h*.85)],'jant',14,rot=(0,90,0),alt=False,ust=False))
        for i in range(kol):
            a=i/kol*2*PI;d=np.array([0,math.cos(a),math.sin(a)]);t=np.array([0,-d[2],d[1]]);x=np.array([1.,0,0]);A=lambda r,w,xx:[d*r+t*w+x*xx,d*r-t*w+x*xx];s0=A(jr*.20,jr*.15,h*.76);s1=A(jr*.62,jr*.11,h*.70);s2=A(jr*.97,jr*.17,h*.72);b=[p-x*h*.32 for p in s0+s1+s2]
            V=s0+s1+s2+b;F=[(0,1,3,2),(2,3,5,4),(6,8,9,7),(8,10,11,9),(0,2,8,6),(2,4,10,8),(1,7,9,3),(3,9,11,5)];bm=bmesh.new();v=[bm.verts.new(tuple(p)) for p in V]
            for f in F: bm.faces.new([v[j] for j in f])
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces);L.append(_ob(bm,'jant'))
    elif tip=='kamyon':   # çukur sac jant, bijonlar
        L.append(torna([(jr*.94,h*.30),(jr*.84,h*.12),(jr*.66,h*.04),(jr*.56,h*.22),(jr*.36,h*.26),(jr*.30,h*.62),(jr*.24,h*.80),(0,h*.82)],'jant',20,rot=(0,90,0),alt=False,ust=False))
        for i in range(10): a=i/10*2*PI;L.append(sil(jr*.045,h*.12,(h*.30,math.cos(a)*jr*.46,math.sin(a)*jr*.46),'krom',6,'x'))
        for i in range(8 if bij else 0): a=(i+.5)/8*2*PI;L.append(sil(jr*.075,.004,(h*.086,math.cos(a)*jr*.755,math.sin(a)*jr*.755),'siyah',8,'x'))
    elif tip=='moto':   # ince jant, fren diski
        for q in(-1,1): L.append(torna([(jr*.62,q*h*.62),(jr*.62,q*h*.70),(jr*.36,q*h*.70),(jr*.36,q*h*.62)],'krom',22,rot=(0,90,0),alt=False,ust=False))
        L.append(sil(jr*.17,h*1.5,(0,0,0),'jant',12,'x'))
        for i in range(kol):
            a=i/kol*2*PI
            for da in(-.17,.17): L.append(boru([(0,math.cos(a+da*.4)*jr*.13,math.sin(a+da*.4)*jr*.13),(0,math.cos(a+da)*jr*.95,math.sin(a+da)*jr*.95)],1,'jant',profil=[(-h*.16,-jr*.035),(h*.16,-jr*.035),(h*.16,jr*.035),(-h*.16,jr*.035)],yukari=(1,0,0)))
    elif tip=='kamyon_arka':  # ikiz teker: dışa çıkık
        L.append(torna([(jr*.94,-h*.2),(jr*.80,-h*.45),(jr*.58,-h*.5),(jr*.52,-h*.30),(jr*.36,-h*.26),(jr*.34,h*.30),(jr*.27,h*.50),(0,h*.52)],'jant',20,rot=(0,90,0),alt=False,ust=False))
        for i in range(10): a=i/10*2*PI;L.append(sil(jr*.045,h*.12,(-h*.24,math.cos(a)*jr*.45,math.sin(a)*jr*.45),'krom',6,'x'))
    return birles(L,ad)
def tekerler(ad,yerler,R_,g,jr,tip='oto',atlas=1024,kol=5,n=28,bij=True):
    """yerler: {isim:(x,y,ikiz?)} ; tek pişer, kopyalanır. pivot tekerde"""
    t=teker(R_,g,jr,tip,'t1',kol,n,bij);pisir(ad,'teker',[t],atlas,.003,cift=True);O=[]
    for n,(x,y,*ik) in yerler.items():
        s=1 if x>0 else -1;q=kop(t,(0,0,0),(0,0,0 if s>0 else 180))
        if ik and ik[0]: q2=kop(t,(-s*(g*1.12),0,0),(0,0,0 if s<0 else 180));q=birles([q,q2])
        q.name=q.data.name=n;q.location=(x,y,R_);O.append(q)
    bpy.data.objects.remove(t);return O
def koltuk(p,mat='koltuk',g=.48,yon=0,bas=True,ic='ic',h=.44,tek=True):
    """basit binek koltuğu; p oturma ön-orta zemin"""
    def kes(y,z,w,on,ar,eg=0): 
        P=[(-w,-on*.6),(-w*.72,-on),(w*.72,-on),(w,-on*.6),(w,ar*.7),(w*.8,ar),(-w*.8,ar),(-w,ar*.7)];return P
    w=g/2;sirt=loft([[(x,.02+.16*t+v*(1),h+.05+.60*t+v*-.2) for x,v in kes(0,0,w*k,.05,.05)] for t,k in((0,.92),(.25,1),(.7,.96),(1,.72))],mat,aci=70);ot=loft([[(x,y,h-v) for x,v in kes(0,0,w*k,.05,.07)] for y,k in((-.44,.9),(-.40,1),(-.05,1),(.03,.94))],mat,aci=70);L=[sirt,ot,kut((g*.7,.34,h-.10),(0,-.20,(h-.10)/2),ic,0)]
    if bas: L.append(loft([[(x,.215+v,h+.72+t*.16+0) for x,v in kes(0,0,w*k,.04,.04)] for t,k in((0,.42),(.4,.5),(1,.40))],mat,aci=70))
    o=birles(L);return koy(o,p,(0,0,yon))
def direksiyon(p,eg=28,r=.19,mat='ic'):
    P=[(math.cos(a)*r,math.sin(a)*r,0) for a in np.arange(20)/20*2*PI];o=birles([boru(P,.014,mat,6,kapali=True,yukari=(0,0,1)),kut((r*1.86,.045,.016),(0,0,-.012),mat,.004),kut((.045,r*.95,.016),(0,-r*.45,-.012),mat,.004),kut((.11,.10,.035),(0,0,-.008),mat,.010),boru([(0,0,-.02),(0,0,-.32)],.028,mat,6)]);return koy(o,p,(90-eg-0 if 0 else -(90-eg)*-1+0,0,0))
def plaka(y,z,on=True,x=0): return kut((.50,.012,.11),(x,y,z),'plaka',.003)
def yazbitir(ad,sinir,klasor='yalikent',**k): return bitir(ad,klasor,sinir,**k)
def cz(h,x,m=1.,g=.004,d=.003): return h-np.exp(-(x/g)**2)*d*m
def _sil(*o):
    for x in o: bpy.data.objects.remove(x)
from ur import _d
def alan(o): 
    a=np.zeros(len(o.data.polygons));o.data.polygons.foreach_get('area',a);return a.sum()
def dil(o,L):
    """uzun düz parçaları L metrede bir kesip UV adalarını ayır (doku çözünürlüğü için)"""
    n=len(o.data.vertices);c=np.zeros(n*3);o.data.vertices.foreach_get('co',c);c=c.reshape(-1,3);lo,hi=c.min(0),c.max(0)
    for k in range(3):
        m=int((hi[k]-lo[k])/L)
        if m<1: continue
        bm=bmesh.new();bm.from_mesh(o.data);nr=[0,0,0];nr[k]=1
        for i in range(1,m+1):
            p=[0,0,0];p[k]=lo[k]+(hi[k]-lo[k])*i/(m+1);r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=p,plane_no=nr,dist=1e-5);e=[x for x in r['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]
            if e: bmesh.ops.split_edges(bm,edges=e)
        bm.to_mesh(o.data);bm.free()
from ur import ayir
class Tasit:
    """gövde + ayrı kapı/cam/teker düzeneği"""
    def __init__(s,ad,G,mat='govde_b',cam_in=.010):
        s.ad=ad;s.G=G;s.g=G.kabuk(mat) if G else None;s.cam=G.kabuk('cam',.006,cam_in) if G else None;s.D=[];s.KP=[];s.CM=[];s.TK=[];s.mat=mat;s.EK=[]
    def cam_yan(s,p,sag=True,sol=True,x=(.55,1.6)):
        for q in ([1] if sol else [])+([-1] if sag else []): w=yan(p,q*x[0],q*x[1]);s.CM.append(al(s.cam,w));bol(s.g,w)
    def cam_y(s,p,y0,y1): w=onp(p,y0,y1);s.CM.append(al(s.cam,w));bol(s.g,w)
    def oy(s,c): bol(s.g,c)
    def kapi(s,ad,p,q,pivot,win=(),y=None,x=(.55,1.6),ara=.007):
        """p: çokgen; y verilirse (x,z) düzleminde ön/arka kapı"""
        f=(lambda P:onp(P,*y)) if y else (lambda P:yan(P,q*x[0],q*x[1]));c=f(p);k=al(s.g,c,None);bol(s.g,f(buyut(p,ara)));_sil(c);W=[]
        for w in win: c=f(w);W.append(al(s.cam,c));bol(k,c)
        w=birles(W,ad+'_cam') if W else None;k.name=k.data.name=ad;s.KP.append((k,w,pivot));return k
    def teker_bosluk(s,ys,r,z,xi=.55,xd=1.6,cam=.06,kal=1.0,cit=True,W=1.0):
        for y in ys:
            for q in(-1,1):
                bol(s.g,sil(r,xd-xi,(q*(xi+xd)/2,y,z),'sasi',26,'x'));s.D.append(yuzey([[(x,y+math.cos(a)*(r+.004),z+math.sin(a)*(r+.004)) for a in np.linspace(-.12,PI+.12,14)] for x in(q*xi,q*(W-.03))],'sasi',.006))
                if cit: s.D.append(boru([(q*W,y+math.cos(a)*(r+.008),z+math.sin(a)*(r+.008)) for a in np.linspace(-.12,PI+.12,16)],1,'siyah',profil=[(-.022,-.02),(.022,-.02),(.022,.014),(-.022,.014)],yukari=(q,0,0)))
    def far(s,p,y0,y1,kase=(),der=.12,ic='siyah',drl=None):
        """p: +x taraf (x,z) çokgeni; kase: [(x,y,z,r)] yansıtıcılar"""
        for q in(1,-1):
            P=[(q*a,b) for a,b in p];c=onp(P,y0,y1);s.CM.append(al(s.cam,c));k=al(s.g,c,ic);k.data.transform(Mt.Translation((0,der*.55,0)));s.D.append(k);bol(s.g,c)
            for x,y,z,r in kase:
                s.D.append(torna([(r*.22,r*.75),(r*.55,r*.55),(r*.88,r*.18),(r,0),(r*1.08,-.004),(r*1.1,.02)],'krom',14,(q*x,y,z),(-90,0,0),alt=False,ust=False));s.D.append(kure(r*.42,(q*x,y+r*.45,z),'fark',10))
            if drl: s.D.append(boru([(q*a,b,c_) for a,b,c_ in drl],.011,'fark',6))
    def bitir(s,sinir,grup=1,dilim=0,atlas=2048,cam=((.10,.12,.12),.42,.04),pahr=.006,klasor='yalikent',**k):
        if s.cam: _sil(s.cam)
        ayir(s.D)
        if dilim: [dil(o,dilim) for o in _d(s.D)]
        if grup>1:
            L=sorted(_d(s.D),key=lambda o:-alan(o));Z=[[] for _ in range(grup)];t=[0.]*grup
            top=sum(alan(o) for o in L)/grup;kk=0
            for o in L:
                Z[kk].append(o);t[kk]+=alan(o)
                if t[kk]>=top and kk<grup-1:kk+=1
            P=[]
            for i,z in enumerate(Z):
                if not z: continue
                b=birles(z,f'parca{i}');pisir(s.ad,f'parca{i}',[b],atlas,pahr,isikguc=1.15,pay=.0015,cift=True);P.append(b)
            for e in s.EK: pisir(s.ad,'ek_'+e.name,[e],1024,pahr)
            det=birles(P,'parca')
        else: det=birles(s.D,'parca')
        dis=([s.g] if s.g else [])+[a for a,_,_ in s.KP]
        if dis: s.g.name='govde';pisir(s.ad,'govde',dis,atlas,pahr,isikguc=1.15,cift=s.G is None)
        if grup<2: pisir(s.ad,'parca',[det]+s.EK,atlas,pahr,isikguc=1.15,cift=True)
        if s.g: gv=birles([s.g,det],'govde')
        else: det.name='govde'
        cm=birles(s.CM,'cam') if s.CM else None;mt=cammat('cam',*cam)
        for o in([cm] if cm else [])+[w for _,w,_ in s.KP if w]: boya_(o,'cam');o.data.materials[0]=mt
        for a,w,p in s.KP:
            tut(a,p)
            if w: w.data.transform(Mt.Translation(-Vc(p)));w.parent=a
        return bitir(s.ad,klasor,sinir,**k)
def seritkir(P,N,q,z0,z1,A,B,adim=.40,sat=2,m=1.):
    """damalı şerit"""
    z=P[:,2];b=(np.abs(N[:,0])>.5)*(z>z0)*(z<z1)*m;k=(np.floor((P[:,1]+20)/adim)+np.floor((z-z0)/((z1-z0)/sat)))%2==0;q['c']=np.where((b*k)[:,None]>0,A,np.where((b*~k)[:,None]>0,B,q['c']));return q
def lamba_kutu(p,w,h,yon=1,ic=2,mat='sasi',r=None):
    """ön lamba ünitesi: yuva+yansıtıcılar+parlak cam"""
    L=[kut((w,.10,h),p,mat,.012)];r=r or min(h*.40,w/ic*.42)
    for i in range(ic): x=p[0]+(i-(ic-1)/2)*w/ic;L+=[torna([(0,r*.55),(r*.6,r*.42),(r,0),(r*1.08,-.006),(r*1.1,.01)],'krom',14,(x,p[1]-.052*yon,p[2]),(-90*yon,0,0),alt=False,ust=False),kure(r*.42,(x,p[1]-.045*yon,p[2]),'fark',10)]
    return L
def stop_kutu(p,w,h,dik=True): 
    L=[kut((w,.05,h),p,'siyah',.008)];n=[('stop',.46),('sinyal',.24),('far',.20)];t=0;s=(h if dik else w)
    for m,f in n: c=s/2-(t+f/2+.05)*s;L.append(kut((w*.86,.02,f*s*.94) if dik else (f*s*.94,.02,h*.8),(p[0]+(0 if dik else (c if p[0]>0 else -c)),p[1]+.026,p[2]+(c if dik else 0)),m,.006));t+=f
    return L
def ayna_dis(p,q,w=.20,h=.36,kol=.16,dik=True):
    x,y,z=p;return [boru([(x,y,z-h*.35),(x+q*kol*.6,y-.03,z-h*.38),(x+q*kol,y-.02,z-h*.2)],.016,'siyah',6),kut((w,.11,h),(x+q*(kol+w*.35),y,z),'siyah',.035,seg=2),kut((w*.8,.006,h*.84),(x+q*(kol+w*.35),y+.057,z),'ayna',.004)]
def kabin(T_,y0,b=1.95,W=1.24,z0=.50,zt=2.86,zc=1.62,R=.50,ay=None,crew=False,zemin=1.10,izgara=True,cam_ust=None,kar=0.,tip=0):
    """kamyon kabini: kapılar, cam, ızgara, lamba, ayna, basamak, koltuk"""
    D=T_.D;ay=ay or y0+1.32;zu=cam_ust or zt-.28;r=R+.09
    T_.teker_bosluk([ay],r,R,.62,1.6,W=W)
    # ön cam: ön eğim yüzeyi
    T_.cam_y(yv([(-W+.17,zc+.05),(-W+.23,zu),(W-.23,zu),(W-.17,zc+.05)],[.08,.12,.12,.08]),y0-.1,y0+.62)
    def kp(n,ya,yb,ab):
        for q,nm in((1,'sol'),(-1,'sag')):
            zk=max(R+r+.02,zemin-.02);p=[(ya+(.05 if ab else 0),zk),(ya,zc-.05)]+([(ya+.16,zu+.02)] if ab else [(ya,zu+.04)])+[(yb,zu+.04),(yb,zk)];w=[(ya+(.09 if ab else .07),zc+.03),(ya+(.21 if ab else .07),zu-.05),(yb-.07,zu-.05),(yb-.07,zc+.03)]
            T_.kapi(n+'_'+nm,yv(p,.05),q,(q*(W-.02),ya+.02,1.6),[yv(w,.05)],x=(.75,1.6));T_.D.append(kut((.03,.17,.035),(q*(W+.012),yb-.14,zc-.10),'siyah',.01))
    kp('kapi_on' if crew else 'kapi',y0+.36,y0+1.38,True)
    if crew: kp('kapi_arka',y0+1.44,y0+2.36,False)
    # torpido, direksiyon, koltuk
    D.append(kut((2*W-.12,b-.12,.05),(0,y0+b/2+.03,zemin-.04),'zemin',0));D.append(kut((2*W-.16,.40,.42),(0,y0+.40,zc-.18),'ic',.06,seg=2));D.append(kut((.62,.12,.20),(.55,y0+.56,zc+.0),'ic',.03));D.append(kut((.34,.03,.18),(.02,y0+.61,zc-.06),'camk',.008));D.append(direksiyon((.55,y0+.80,zc-.02),52,.225))
    for x in(.55,-.55): D.append(koltuk((x,y0+1.42,zemin-.02),g=.52,h=.42))
    if crew:
        for x in(.8,.27,-.27,-.8): D.append(koltuk((x,y0+2.42,zemin-.02),g=.48,h=.42))
    if izgara:
        if tip==1:   # geniş yatay petekli, krom çerçeveli
            D.append(kut((1.72,.05,.40),(0,y0+.0,zc-.44),'siyah',.05,seg=2));D.append(boru([(q*.88,y0-.028,zc-.44+w*.20) for q,w in((-1,-1),(1,-1),(1,1),(-1,1))],.016,'krom',6,kapali=True));D+=[kut((1.66,.02,.022),(0,y0-.022,zc-.58+i*.07),'sasi',.004) for i in range(5)]+[kut((.018,.02,.36),(-.72+i*.16,y0-.022,zc-.44),'sasi',0) for i in range(10)]+[kut((1.2,.03,.05),(0,y0-.012,zc-.14),'siyah',.012)]
        elif tip==2:  # iki kademeli, orta gövde renkli bar
            D+=[kut((1.56,.05,.24),(0,y0+.0,zc-.23),'siyah',.04,seg=2),kut((1.70,.05,.24),(0,y0-.0,zc-.53),'siyah',.04,seg=2)]+[kut((1.46,.03,.028),(0,y0-.028,zc-.30+i*.07),'alum',.008) for i in range(3)]+[kut((1.60,.03,.028),(0,y0-.028,zc-.60+i*.07),'alum',.008) for i in range(3)]
        else: D.append(kut((1.50,.05,.56),(0,y0+.0,zc-.36),'siyah',.03,seg=2))
        for i in range(0 if tip else 5): D.append(kut((1.42,.03,.035),(0,y0-.030,zc-.58+i*.11),'krom' if i==4 else 'sasi',.01))
    D.append(kut((2*W-.02,.26,.42),(0,y0+.03,z0+.07),'siyah',.07,seg=2));D.append(kut((.9,.03,.13),(0,y0-.105,z0-.02),'sasi',.02))
    for q in(-1,1):
        D+=lamba_kutu((q*(W-.33),y0-.07,z0+.13),.46,.21,1,2) if tip==0 else lamba_kutu((q*(W-.27),y0-.05,z0+.22),.34,.34,1,2,r=.075)+[kut((.30,.02,.03),(q*(W-.27),y0-.105,z0+.35),'fark',.006)] if tip==1 else lamba_kutu((q*(W-.36),y0-.07,z0+.16),.58,.17,1,3);D.append(kut((.10,.03,.10),(q*(W-.05),y0-.02,z0+.32),'sinyal',.015));D+=ayna_dis((q*W,y0+.30,zc+.42),q,.20,.44,.14);D.append(kut((.07,.05,.09),(q*(W+.005),y0+.62,zc-.42),'sinyal',.012))
        for z in(z0+.02,z0+.32): D.append(kut((.20,.40,.05),(q*(W-.10),y0+.50,z),'alum',.01))
    for x in(-.45,.35): D.append(boru([(x,y0-.02,zc+.07),(x+.35,y0+.02,zc+.18),(x+.62,y0+.06,zc+.34)],.010,'siyah',5))
    D.append(plaka(y0-.125,z0+.0));D.append(boru([(-W+.2,y0+.16,zu+.16),(W-.2,y0+.16,zu+.16)],.012,'siyah',5) if 0 else kut((2*W-.34,.18,.05),(0,y0+.17,zu+.10),'camk',.02));D+=[kut((.05,.30,.035),(q*(W-.24),y0+.30,zu+.095),'siyah',.008) for q in(-1,1)]
def kabin_govde(y0,b,W,zt,zc=1.62,z0=.50,egim=.30,bomb=.04):
    Y=[y0,y0+.06,y0+.12,y0+.18,y0+.24,y0+.32,y0+.42,y0+.55,y0+.8,y0+1.2,y0+b*.8,y0+b];return Govde(Y,(np.array([y0,y0+.04,y0+egim,y0+egim+.16,y0+egim+.5,y0+b]),np.array([zc+.02,zc+.10,zt-.24,zt-.07,zt,zt])),z0,(np.array([y0,y0+.15,y0+.4,y0+b]),np.array([W-.10,W-.03,W,W])),bel=zc,tum=.07,rt=.10,rb=.06,ro=.09,ra=.06,bomb=bomb,karin=.008,kal=.04)
def sasi_kamyon(y0,y1,R,arka,z=None,W=1.2):
    z=z or R+.28;L=[kut((.09,y1-y0,.24),(q*.42,(y0+y1)/2,z-.05),'sasi',.01) for q in(-1,1)]
    for y in np.arange(y0+.5,y1,1.1): L.append(kut((.80,.08,.16),(0,y,z-.05),'sasi',.01))
    for y in arka: L+=[sil(.075,2*W-.5,(0,y,R),'sasi',10,'x'),kure(.19,(0,y,R),'sasi',12),boru([(0,y0+.6,z-.12),(0,y-.1,R+.02)],.05,'sasi',8)]+[kut((.08,1.1,.07),(q*.5,y,R+.12),'sasi',.01) for q in(-1,1)]
    return L
def camurluk(y,R,q,W,g=.34,mat='siyah',aci0=.15): return yuzey([[(x,y+math.cos(a)*(R+.09),R+math.sin(a)*(R+.09)) for a in np.linspace(aci0,PI-aci0,12)] for x in(q*(W-g),q*W)],mat,.012)
def yandemir(y0,y1,W,z=.62): return [kut((.03,y1-y0,.10),(q*(W-.03),(y0+y1)/2,zz),'alum',.008) for q in(-1,1) for zz in(z,z+.26)]+[kut((.05,.05,.50),(q*(W-.07),y,z+.2),'sasi',.0) for q in(-1,1) for y in np.arange(y0+.2,y1,1.2)]

def ylf(S,mat,n=16,aci=60,x=0.,**k):
    """y boyunca süper elips kesitler: (y,z,yarı gen,yarı yük,üs)"""
    K=[]
    for y,z,w,h,e in S:
        a=np.arange(n)/n*2*PI+PI/n;c,s=np.cos(a),np.sin(a);K.append([(x+w*np.sign(u)*abs(u)**(2/e),y,z+h*np.sign(v)*abs(v)**(2/e)) for u,v in zip(c,s)])
    return loft(K,mat,aci=aci,**k)
def zlf(S,mat,n=16,aci=60,x=0.,**k):
    """z boyunca kesitler: (z,y,yarı gen x,yarı derinlik y,üs)"""
    K=[]
    for z,y,w,h,e in S:
        a=np.arange(n)/n*2*PI+PI/n;c,s=np.cos(a),np.sin(a);K.append([(x+w*np.sign(u)*abs(u)**(2/e),y+h*np.sign(v)*abs(v)**(2/e),z) for u,v in zip(c,s)])
    return loft(K,mat,aci=aci,**k)
def ek_pisir(T,ad,L,pivot,atlas=1024):
    """ayrı hareketli parça: kendi dokusu ve dönme noktası"""
    ayir(L);o=birles(L,ad);pisir(T.ad,ad,[o],atlas,.003,cift=True);tut(o,pivot);return o
