# İnsan üretimi: MakeHuman gövdesi + kıyafet + aksesuar, Mixamo iskeleti, A duruşu, atlas pişirme
from ur import *
import ur,mh
from ur import _mat,_ob,_yay
T=mh.K+'textures/'
def bl(V): V=np.asarray(V,float);return np.stack([V[...,0],-V[...,2],V[...,1]],-1)
class Insan:
    def __init__(s,ad,uzun,cins='male',**k):
        """boy: metre (saçsız tepe). Bacaklar dikleştirilir, kollar A duruşunda"""
        s.ad=ad;s.cins=cins;s.uzun=uzun;P=mh.sekil(cins,**k);s.P0=P;E,U=mh.eklemler(P);s.W=mh.agirlik();g=P[:13380];s.olc=uzun/(g[:,1].max()-g[:,1].min());s.tab=g[:,1].min()
        # bacakları içeri al (LBS): kalça z ekseninde, ayak ters
        n=len(mh.SIRA);G={a:np.eye(4) for a in mh.SIRA}
        def don(p,ax,d):
            c,q=math.cos(d),math.sin(d);x,y,z=ax;R=np.array([[c+x*x*(1-c),x*y*(1-c)-z*q,x*z*(1-c)+y*q],[y*x*(1-c)+z*q,c+y*y*(1-c),y*z*(1-c)-x*q],[z*x*(1-c)-y*q,z*y*(1-c)+x*q,c+z*z*(1-c)]]);M=np.eye(4);M[:3,:3]=R;M[:3,3]=p-R@p;return M
        for t,S in((1,'Left'),(-1,'Right')):
            a,b,c=E[S+'UpLeg'],E[S+'Leg'],E[S+'Foot'];hed=k.get('durus',.0);ac=math.atan2((c-a)[0]*t,-(c-a)[1])-math.radians(2.2);R=don(a,(0,0,1),-t*ac);G[S+'UpLeg']=G[S+'Leg']=R;f=(R@np.r_[c,1])[:3];F=don(f,(0,0,1),t*ac*.9)@R
            G[S+'Foot']=G[S+'ToeBase']=F
        s.M=np.stack([G[a] for a in mh.SIRA]);s.E={a:(G[a]@np.r_[E[a],1])[:3] for a in mh.SIRA};s.U={a:(G[a]@np.r_[v,1])[:3] for a,v in U.items()}
        s.P=s.poz(P,s.W);s.tab=s.P[:13380,1].min()
        s.E={a:s.m(v) for a,v in s.E.items()};s.U={a:s.m(v) for a,v in s.U.items()}
        s.parca=[];s.sil=np.zeros(len(P),bool)
    def m(s,v): v=np.asarray(v,float);return (v-np.array([0,s.tab,0]))*s.olc
    def poz(s,V,W): return np.einsum('ni,ijk,nk->nj',W,s.M,np.c_[V,np.ones(len(V))])[:,:3]
    def nes(s,ad,V,F,uv,fuv,W,mat):
        """V metre (y yukarı)"""
        o=ag(ad,V,F,uv,fuv,_mat(mat));W=np.asarray(W)
        if uv is not None: o.data.uv_layers.new(name='eski')
        for j,a in enumerate(mh.SIRA):
            i=np.nonzero(W[:,j]>.004)[0]
            if len(i):
                g=o.vertex_groups.new(name=a)
                for v in i: g.add([int(v)],float(W[v,j]),'REPLACE')
        s.parca.append(o);return o
    def giy(s,ad,mat,sil_=True):
        """mhclo parçası"""
        m,A,V=mh.giydir(s.P0,ad);r=A['refs'].reshape(-1,3);w=np.clip(A['weights'].reshape(-1,3),0,None);w/=np.maximum(w.sum(1,keepdims=True),1e-9);W=(s.W[r]*w[...,None]).sum(1);W/=W.sum(1,keepdims=True);V=s.m(s.poz(V,W));k=np.cumsum(A['faceSizes'])[:-1]
        if sil_ and 'deleteVerts' in A: s.sil[A['deleteVerts']]=1
        o=s.nes(ad,V,np.split(A['faceVerts'],k),A['uvs'].reshape(-1,2),np.split(A['faceUVs'],k),W,mat);return o
    def ten(s,mat='ten',ek=None):
        F,FU,UV=mh.govde();t=(F.max(1)<13380)&~s.sil[F].all(1)
        if ek is not None: t&=ek(s.V())[F].any(1)
        F2=F[t];k,i=np.unique(F2,return_inverse=True);o=s.nes('ten',s.V()[k],i.reshape(-1,4),UV,FU[t],s.W[k],mat);return o
    def V(s): return s.m(s.P)
    def wen(s,Q,k=4,yal=None):
        """noktalara en yakın gövde ağırlığı"""
        from scipy.spatial import cKDTree
        if not hasattr(s,'kd'): s.kd=cKDTree(s.V()[:13380])
        d,i=s.kd.query(np.asarray(Q),k=k);w=1/np.maximum(d,1e-4)**2;w/=w.sum(1,keepdims=True);W=(s.W[i]*w[...,None]).sum(1)
        if yal: 
            j=[mh.SIRA.index(a) for a in yal];M=np.zeros_like(W);M[:,j]=W[:,j];M[M.sum(1)<1e-6,j[0]]=1;W=M
        return W/W.sum(1,keepdims=True)
    def ekle(s,o,kemik=None):
        """ur takımıyla yapılmış aksesuar (blender ekseni, metre); kemik verilirse tamamen ona bağlı"""
        n=len(o.data.vertices);co=np.empty(n*3);o.data.vertices.foreach_get('co',co);co=co.reshape(-1,3);V=np.stack([co[:,0],co[:,2],-co[:,1]],1)
        if kemik: g=o.vertex_groups.new(name=kemik);g.add(list(range(n)),1.,'REPLACE')
        else:
            W=s.wen(V)
            for j,a in enumerate(mh.SIRA):
                i=np.nonzero(W[:,j]>.01)[0]
                if len(i):
                    g=o.vertex_groups.new(name=a)
                    for v in i:g.add([int(v)],float(W[v,j]),'REPLACE')
        s.parca.append(o);return o
    def iskelet(s):
        a=bpy.data.armatures.new(s.ad+'_iskelet');o=bpy.data.objects.new(s.ad+'_iskelet',a);bpy.context.collection.objects.link(o);sec(o);bpy.ops.object.mode_set(mode='EDIT');B={}
        coc={}
        for n in mh.SIRA: coc.setdefault(mh.UST[n],[]).append(n)
        for n in mh.SIRA:
            b=a.edit_bones.new(n);b.head=bl(s.E[n]);u=s.U.get(n)
            if u is None: c=[x for x in coc.get(n,[])];c=next((x for x in c if x in('Spine','Spine1','Spine2','Neck','Head') or 'Middle' in x or x[-3:] in('Arm','Leg','oot','ase') or x[-1].isdigit()),c[0] if c else None);u=s.E[c] if c else np.array(s.E[n])+[0,.05,0]
            b.tail=bl(u)
            if (b.tail-b.head).length<.004: b.tail=b.head+Vc((0,0,.03))
            if mh.UST[n]: b.parent=B[mh.UST[n]]
            B[n]=b
        bpy.ops.object.mode_set(mode='OBJECT');s.arm=o;return o
def azalt(o,hedef,koru=None):
    """üçgen sayısını indir; vertex grup koru (0..1) yüz/el için"""
    n=ucgen([o])
    if n<=hedef: return o
    d=o.modifiers.new('d','DECIMATE');d.ratio=hedef/n;d.use_collapse_triangulate=True
    if koru is not None: 
        g=o.vertex_groups.new(name='_k')
        for i,v in enumerate(koru):
            if v>0: g.add([i],float(v),'REPLACE')
        d.vertex_group='_k';d.invert_vertex_group=True;d.vertex_group_factor=1.
    uygula(o)
    if koru is not None and o.vertex_groups.get('_k'): o.vertex_groups.remove(o.vertex_groups['_k'])
    return o
def png(p): return cv2.imread(T+p,cv2.IMREAD_UNCHANGED)
# ---------- kumaş
def _komsu(F,n):
    from scipy.sparse import coo_matrix,diags
    a=F.ravel();b=np.roll(F,-1,1).ravel();A=coo_matrix((np.ones(len(a)*2),(np.r_[a,b],np.r_[b,a])),shape=(n,n)).tocsr();A.data[:]=1;return diags(1/np.maximum(A.sum(1).A1 if hasattr(A.sum(1),'A1') else np.asarray(A.sum(1)).ravel(),1))@A
def _nor(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]);N=np.zeros_like(V)
    for j in range(4): np.add.at(N,F[:,j],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
KOL=['Arm','ForeArm','Hand'];BAC=['UpLeg','Leg','Foot','ToeBase']
def _ag(s,ek,yan=None):
    i=[j for j,a in enumerate(mh.SIRA) if any(a==y+e or (e=='Hand' and a.startswith(y+'Hand')) for y in(('Left','Right') if yan is None else (yan,)) for e in ek)];return s.W[:,i].sum(1)
def kolt(s,yan):
    """her tepe için omuzdan ele doğru uzaklık (m) ve kol ağırlığı"""
    V=s.V();a,b,c=s.E[yan+'Arm'],s.E[yan+'ForeArm'],s.E[yan+'Hand'];d1=(b-a)/np.linalg.norm(b-a);d2=(c-b)/np.linalg.norm(c-b);L=np.linalg.norm(b-a);t1=(V-a)@d1;t2=L+(V-b)@d2;return np.where(t1<L*.93,t1,np.maximum(t1,t2) if 0 else t2),_ag(s,KOL,yan)
def kabuk(s,ad,mat,alan,pay,duz=6,uv=None):
    """alan(V)->işaretli uzaklık listesi (>0 içeride). pay(V)->dışa açıklık (m). Gövdeden giysi kabuğu"""
    V=s.V()[:13380].copy();F=mh.govde()[0];f=alan(V);kp=f[F].mean(1)>0
    # yalnız en büyük bağlı parça(lar) değil, hepsi
    F2=F[kp];k,i=np.unique(F2,return_inverse=True);F2=i.reshape(-1,4);Q=V[k];fv=f[k];W=s.W[k];A=_komsu(F2,len(k))
    e=np.sort(np.stack([F2,np.roll(F2,-1,1)],-1).reshape(-1,2),1);u,c=np.unique(e,axis=0,return_counts=True);sn=np.zeros(len(k),bool);sn[u[c==1].ravel()]=1
    N=_nor(Q,F2)
    # sınırı tam kesim çizgisine çek
    for _ in range(4):
        g=np.zeros_like(Q)
        Qf=lambda P:_alan_nokta(s,alan,P,k)
        f0=Qf(Q)
        for a in range(3): D=np.zeros(3);D[a]=.004;g[:,a]=(Qf(Q+D)-f0)/.004
        g-=N*(g*N).sum(1,keepdims=True)*.0;gg=(g*g).sum(1,keepdims=True);Q[sn]-=np.clip((g*f0[:,None]/np.maximum(gg,.2))[sn],-.05,.05)
    for _ in range(duz):
        Q2=A@Q;Q2[sn]=Q[sn]*.6+.4*Q2[sn] if False else Q[sn];Q=Q*.45+Q2*.55
    N=_nor(Q,F2);N=A@(A@N);N/=np.linalg.norm(N,axis=1,keepdims=True);Q=Q+N*np.asarray(pay(Q)).reshape(-1,1)
    for _ in range(2): Q2=A@Q;Q2[sn]=Q[sn];Q=Q*.6+Q2*.4
    o=s.nes(ad,Q,F2,None,None,W,mat);return o
def _alan_nokta(s,alan,P,k):
    V=s.V()[:13380].copy();V[k]=P;return alan(V)[k]
def carpan(o,kal=.003,sur=5):
    if any(m.type=='COLLISION' for m in o.modifiers): return
    o.modifiers.new('c','COLLISION');o.collision.thickness_outer=kal;o.collision.thickness_inner=.02;o.collision.cloth_friction=sur
def benzet(o,carp,tut=None,kare=26,bol=1,sert=8,bukul=.4,kutle=.25,kendi=False,kucul=0.,hava=1.,yer=1.,basinc=0):
    """Blender kumaş benzetimi. tut: tepe başına 0..1 sabitleme"""
    t0=time.time()
    if tut is not None:
        g=o.vertex_groups.new(name='_t')
        for i,v in enumerate(tut):
            if v>.01: g.add([i],float(min(v,1)),'REPLACE')
    if bol: m=o.modifiers.new('s','SUBSURF');m.subdivision_type='CATMULL_CLARK';m.levels=m.render_levels=bol;uygula(o)
    c=o.modifiers.new('k','CLOTH');q=c.settings;q.quality=6;q.mass=kutle;q.tension_stiffness=q.compression_stiffness=sert;q.shear_stiffness=sert*.5;q.bending_stiffness=bukul;q.air_damping=hava;q.tension_damping=q.compression_damping=5
    q.effector_weights.gravity=yer
    if tut is not None: q.vertex_group_mass='_t';q.pin_stiffness=1
    if kucul: q.shrink_min=kucul
    if basinc: q.use_pressure=True;q.uniform_pressure_force=basinc
    c.collision_settings.distance_min=.003;c.collision_settings.collision_quality=3;c.collision_settings.use_self_collision=kendi;c.collision_settings.self_distance_min=.004
    for x in carp: carpan(x)
    s=bpy.context.scene;s.frame_start=1;s.frame_end=kare;c.point_cache.frame_start=1;c.point_cache.frame_end=kare
    for f in range(1,kare+1): s.frame_set(f)
    uygula(o);s.frame_set(1)
    for x in carp:
        for m in [m for m in x.modifiers if m.type=='COLLISION']: x.modifiers.remove(m)
    if o.vertex_groups.get('_t'): o.vertex_groups.remove(o.vertex_groups['_t'])
    print(f'  kumaş {o.name}: {len(o.data.vertices)} tepe {time.time()-t0:.0f} sn');return o
def kenar(o,kal=.004,ic=.012):
    """açık kenarlara kıvrılmış ağız (içe doğru)"""
    bm=bmesh.new();bm.from_mesh(o.data);bm.normal_update();e=[x for x in bm.edges if x.is_boundary];r=bmesh.ops.extrude_edge_only(bm,edges=e);v=[x for x in r['geom'] if isinstance(x,bmesh.types.BMVert)]
    for x in v:
        n=Vc((0,0,0))
        for f in x.link_faces: n+=f.normal
        pass
    # yeni tepeleri eski komşusunun normali boyunca içeri al
    for x in v:
        k=[y.other_vert(x) for y in x.link_edges if y.other_vert(x) not in v]
        if k: x.co=k[0].co-k[0].normal*kal
    if ic:
        e=[y for y in r['geom'] if isinstance(y,bmesh.types.BMEdge) and y.is_boundary];r2=bmesh.ops.extrude_edge_only(bm,edges=e);w=[x for x in r2['geom'] if isinstance(x,bmesh.types.BMVert)]
        for x in w:
            k=[y.other_vert(x) for y in x.link_edges if y.other_vert(x) not in w]
            if not k: continue
            a=k[0];b=[y.other_vert(a) for y in a.link_edges if y.other_vert(a) not in v and y.other_vert(a) is not x]
            if b:
                c=b[0];d=[y.other_vert(c) for y in c.link_edges if not y.other_vert(c).is_boundary and y.other_vert(c) not in v]
                if d: q=(min(d,key=lambda z:-(z.co-c.co).length).co-c.co);x.co=a.co+q.normalized()*ic
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return o
def disa_it(o,altlar,pay=.003,tur=2):
    """giysiyi alttaki yüzeylerin dışına it (iç içe geçmeyi önler)"""
    from mathutils.bvhtree import BVHTree
    d=bpy.context.evaluated_depsgraph_get();B=[BVHTree.FromObject(a,d) for a in altlar];n=0
    for _ in range(tur):
        for v in o.data.vertices:
            for b in B:
                p,nn,i,ds=b.find_nearest(v.co,.05)
                if p is not None:
                    s_=(v.co-p).dot(nn)
                    if s_<pay: v.co+=nn*(pay-s_);n+=1
    return n

def ks(o): a=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',a);a=a.reshape(-1,3);return np.stack([a[:,0],a[:,2],-a[:,1]],1)  # y yukarı
def ks_yaz(o,V): V=np.asarray(V,float);o.data.vertices.foreach_set('co',np.stack([V[:,0],-V[:,2],V[:,1]],1).ravel());o.data.update()
def purussuz(s,tur=26,pay=.004):
    """kumaş için pürüzsüz çarpışma gövdesi (göğüs ucu, kas çizgisi yok)"""
    V=s.V()[:13380].copy();F=mh.govde()[0];A=_komsu(F,len(V));q=1-np.clip(_ag(s,['Hand'])[:13380]+s.W[:13380,mh.SIRA.index('Head')],0,1);q=q[:,None]
    V0=V.copy()
    for _ in range(tur): V=V*(1-.6*q)+(A@V)*.6*q
    N=_nor(V,F);V+=N*np.clip(((V0-V)*N).sum(1),0,.02)[:,None]*.6
    V+=N*pay*q;o=ag('carp',V,F,None,None,_mat('carp'));s.yag=o;return o
def etek(o,V,boy,kat,acil,merkez,yer=None,yatay=False):
    """alt ağız halkasını aşağı uzat. yer(V)-> hangi kenar tepeleri"""
    bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();dl=bm.verts.layers.deform.active
    e=[x for x in bm.edges if x.is_boundary and all(yer(np.array([v.co.x,v.co.z,-v.co.y])) for v in x.verts) and (not yatay or abs(x.verts[0].co.z-x.verts[1].co.z)<.55*x.calc_length())]
    for i in range(kat):
        r=bmesh.ops.extrude_edge_only(bm,edges=e);v=[x for x in r['geom'] if isinstance(x,bmesh.types.BMVert)]
        for x in v:
            d=Vc((x.co.x-merkez[0],x.co.y+merkez[1],0));d=d.normalized() if d.length>1e-4 else d;x.co+=Vc((0,0,-boy/kat))+d*acil/kat
        e=[x for x in r['geom'] if isinstance(x,bmesh.types.BMEdge)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return o
def yuz_atlas(s,sac=None,sacrenk=None,goz='brown',kas='eyebrow001',kir='eyelashes01',kasrenk=(.05,.035,.025),sacboy=1024,gozp='eyes_low-poly',kasc=1.,sacalt=None):
    """saç + göz + kaş + kirpik tek saydam malzeme. Dönen: nesneler"""
    H=1024;at=np.zeros((H,2048,4),np.uint8);orm=np.zeros((H,2048,3),np.uint8);orm[...]=(0,150,255);L=[]
    def yer(o,x,y,w,h):
        for ly in o.data.uv_layers:
            u=np.empty(len(o.data.loops)*2);ly.data.foreach_get('uv',u);u=u.reshape(-1,2);u=np.clip(u,0,1);u[:,0]=(x+u[:,0]*w)/2048;u[:,1]=1-(y+(1-u[:,1])*h)/H;ly.data.foreach_set('uv',u.astype(np.float32).ravel())
    def im(f,w,h):
        a=png(f);a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)]) if a.shape[2]==3 else a;return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    def don(a,r):
        l=a[...,:3].astype(np.float32).mean(2)/255;m=a[...,3]>30;l=l/max(1e-3,np.percentile(l[m],70) if m.any() else 1);c=srgb(np.clip(np.array(r)[None,None]*(l[...,None]**1.4),0,1))[...,::-1]*255;a=a.copy();a[...,:3]=np.clip(c,0,255);return a
    if sac:
        o=s.giy('hair_'+sac,'yuzmat',False);o.name='sac';f=f'hair_{sac}.png' if os.path.exists(T+f'hair_{sac}.png') else f'hair_{sac}.jpg';a=im(f,1024,1024);a=don(a,sacrenk) if sacrenk is not None else a;at[:,:1024]=a;orm[:,:1024,1]=168;yer(o,0,0,1024,1024);L.append(o)
    o=s.giy(gozp,'yuzmat',False);a=im(f'eyes_{goz}.png',512,512);e_=a[...,:3].astype(np.float32)/255;e_=e_**.74;g_=e_.mean(2,keepdims=True);e_=g_+(e_-g_)*(.55 if goz in('green','blue') else .85);a[...,:3]=np.uint8(np.clip(e_*255,0,255));at[:512,1024:1536]=a;orm[:512,1024:1536,1]=18;yer(o,1024,0,512,512);L.append(o)
    o=s.giy('eyebrows_'+kas,'yuzmat',False);a=don(im(f'eyebrows_{kas}.png',512,512),kasrenk);a[...,3]=np.clip(a[...,3].astype(float)*kasc,0,255);at[:512,1536:]=a;yer(o,1536,0,512,512);L.append(o)
    o=s.giy('eyelashes_'+kir,'yuzmat',False);a=don(im(f'eyelashes_{kir}.png',512,512),(.012,.01,.01));at[512:,1024:1536]=a;yer(o,1024,512,512,512);L.append(o)
    # saydam yerlerin rengi: kenar akması olmasın
    m=at[...,3]>20;c,=_yay(m,at[...,:3]);at[...,:3]=c
    y=CIK+s.ad+'_yuz';cv2.imwrite(y+'.png',at);cv2.imwrite(y+'_orm.jpg',orm[...,::-1] if 0 else np.dstack([orm[...,0],orm[...,1],orm[...,2]]),[1,92])
    m=dokulu('sac_goz',y+'.png',None,rmap=y+'_orm.jpg',alfa='kes',cift=True)
    for o in L:o.data.materials[0]=m
    return L
def tenmat(s,f,renk=None,sakal=None,ek=None,boy=2048,pur=.46,tn=1.):
    """ten dokusu: MakeHuman CC0 fotoğraf dokusu + gözenek normali; sakal/ek boyama UV'den 3B konumla"""
    a=sum(cv2.imread(T+x).astype(np.float32) for x in f.split('+'))/len(f.split('+'));a=cv2.resize(a,(boy,boy),interpolation=3) if a.shape[0]!=boy else a
    if renk is not None: a*=np.array(renk)[::-1]
    # el/tırnak ucundaki kirli koyuluk ve bacak kızarıklığı
    gx_,gy_=np.meshgrid(np.arange(boy)/boy,np.arange(boy)/boy);tg=np.median(a[int(.22*boy):int(.40*boy),int(.25*boy):int(.50*boy)].reshape(-1,3),0);im_=np.abs(a-a[2,2]).sum(2)>10
    for m_,w_ in((((gx_<.64)&(gy_>.50)&(gy_<.872)&~((gx_>.25)&(gx_<.44)&(gy_>.635)&(np.abs(gx_-.355)<(gy_-.60)*.42)),.85)),(((gy_>.80)&(gx_<.78)&~((gx_>.13)&(gy_<.828)&(gx_<.34)))|((gy_>.83)&(gx_<.78)),.85)):
        k_=(m_&im_).astype(np.float32);b_=cv2.blur(a*k_[...,None],(121,121))/np.maximum(cv2.blur(k_,(121,121)),1e-3)[...,None];ra=np.clip((gy_-.50)/.12,0,1) if w_>.6 else 1.;a=a+((tg-b_)*(w_*k_*ra)[...,None]).astype(np.float32)
    k_=(gy_>.80)&(gx_<.78)&im_;l_=a.mean(2);b_=cv2.blur(a,(61,61));w_=np.clip((b_.mean(2)*.86-l_)/18,0,1)*k_*.75;a=a*(1-w_[...,None])+b_*w_[...,None]*.93
    if ek or sakal:
        F,FU,UV=mh.govde();V=s.V();P=np.zeros((boy,boy,3),np.float32);k=np.zeros((boy,boy),bool)
        t=np.nonzero(V[F].mean(1)[:,1]>s.E['Neck'][1]-.05)[0] if not ek or ek[1]=='bas' else np.arange(len(F))
        for i in t:
            u=UV[FU[i]]*[boy,-boy]+[0,boy];q=V[F[i]];x0,y0=np.floor(u.min(0)).astype(int)-1;x1,y1=np.ceil(u.max(0)).astype(int)+1;gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1))
            if gx.size>40000: continue
            for tr in((0,1,2),(0,2,3)):
                A,B,C=u[list(tr)];d=(B[1]-C[1])*(A[0]-C[0])+(C[0]-B[0])*(A[1]-C[1])
                if abs(d)<1e-9: continue
                w0=((B[1]-C[1])*(gx+.5-C[0])+(C[0]-B[0])*(gy+.5-C[1]))/d;w1=((C[1]-A[1])*(gx+.5-C[0])+(A[0]-C[0])*(gy+.5-C[1]))/d;w2=1-w0-w1;o=(w0>-.02)&(w1>-.02)&(w2>-.02);yy,xx=gy[o],gx[o];g=(yy>=0)&(yy<boy)&(xx>=0)&(xx<boy);pz=w0[o][:,None]*q[tr[0]]+w1[o][:,None]*q[tr[1]]+w2[o][:,None]*q[tr[2]];P[yy[g],xx[g]]=pz[g];k[yy[g],xx[g]]=1
        a0=a.copy()
        if sakal: a=sakal(a,P,k)
        if ek: a=ek[0](a,P,k)
    if not(ek or sakal): a0=a
    a=np.clip(a,0,255).astype(np.uint8);g=cv2.cvtColor(np.clip(a0,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32);h=g-cv2.GaussianBlur(g,(0,0),5);h=np.clip(h,-14,14)*.9*tn*.42;gx=cv2.Sobel(h,cv2.CV_32F,1,0,scale=.02);gy=cv2.Sobel(h,cv2.CV_32F,0,1,scale=.02);n=np.dstack([np.ones_like(gx),gy,-gx]);n/=np.linalg.norm(n,axis=2,keepdims=True);y=CIK+s.ad+'_ten';cv2.imwrite(y+'.jpg',a,[1,93]);cv2.imwrite(y+'_n.jpg',np.uint8(n*127.5+127.5),[1,92])
    r=np.clip(pur*255+(g-cv2.GaussianBlur(g,(0,0),40))*-.6+0,90,190).astype(np.uint8);o=np.dstack([np.zeros_like(r),r,np.full_like(r,255)]);cv2.imwrite(y+'_o.jpg',o,[1,90]);return sonmat('ten',y+'.jpg',y+'_o.jpg',y+'_n.jpg')
_AG=[None]
def agizix():
    # dudak arası çizginin tepeleri (nötr yüzden bir kez bulunur)
    if _AG[0] is None:
        P=mh.sekil('male');h=mh.agirlik()[:13380,mh.SIRA.index('Head')]>.5;G=np.nonzero(h)[0];q=P[G];o=1.80/(P[:13380,1].max()-P[:13380,1].min());b=q[q[:,2].argmax()];F,FU,UV=mh.govde();n=_nor(P[:13380],F[(F.max(1)<13380)]);d=(b[1]-q[:,1])*o;m=(np.abs(q[:,0])*o<.012)&(d>.016)&(d<.045)&((b[2]-q[:,2])*o<.035);g=G[m];t=n[g,1];ust=P[g[t<-.45],1];alt=P[g[t>.45],1];y=(np.median(ust)+np.median(alt))/2 if len(ust) and len(alt) else b[1]-.030/o
        _AG[0]=g[np.abs(P[g,1]-y)*o<.004]
        print('ağız çizgisi burundan',round((b[1]-y)*o*100,2),'cm',len(_AG[0]))
    return _AG[0] if len(_AG[0]) else None
def sakalci(s,yog=.5,renk=(38,36,36),kir=.4,biyik=1.,uzun=0):
    """3B konuma göre sakal gölgesi/kılları; kir=ak oranı"""
    def f(a,P,k):
        b=s.E['Head'];V=s.V();yz=s.W[:13380,mh.SIRA.index('Head')]>.5;G=V[:13380][yz];zo=G[:,2].max();ys=G[:,1].min();ob=png  # burun ucu
        bu=G[G[:,2].argmax()];ag_=(V[agizix()][:,1].mean() if agizix() is not None else bu[1]-.030);cen=G[(G[:,2]>zo-.06)][:,1].min();x,y,z=np.abs(P[...,0]),P[...,1],P[...,2]
        ust=np.interp(x,[0,.02,.03,.045,.060,.075],[ag_-.012,ag_-.012,ag_+.008,ag_+.012,ag_+.030,bu[1]+.03]);m=yum(ust+.010,ust-.006,y)*yum(cen-.008,cen+.016,y)*yum(bu[2]-.150,bu[2]-.115,z)
        by=yum(ag_+.002,ag_+.007,y)*yum(0,-.005,y-(bu[1]-.007-.26*np.maximum(x-.006,0)))*yum(.037,.028,x)*(z>bu[2]-.05)*biyik;du=np.exp(-((y-ag_)/.0085)**4)*yum(.031,.026,x)*(z>bu[2]-.05);m=np.maximum(m,by)*(1-du)*k
        r=np.random.default_rng(3);n=r.random(a.shape[:2]).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),.62);n=(n-n.min())/(n.max()-n.min());n=cv2.GaussianBlur(r.random(a.shape[:2]).astype(np.float32),(0,0),.8)*.5+n*.5;n=(n-n.mean())/n.std();kl=yog*(.66+.20*np.clip(n,-1.6,1.6));w=np.clip(m*kl,0,.93)[...,None];ak=(r.random(a.shape[:2])<kir)[...,None];ak=cv2.GaussianBlur(ak.astype(np.float32),(0,0),.8)[...,None];c=np.array(renk,np.float32)*(1-ak)+np.array([150,152,156],np.float32)*ak;return a*(1-w)+c*w
    return f
def krampon(s,o_,n=7):
    pass
def yaz(s,sinir,klasor,gor=((25,4),(205,6)),guc=1.,yuzyakin=True,ekyakin=()):
    """iskelete bağla, tabana oturt, GLB yaz, önizle"""
    ob=s.parca;a,b=kutu(ob);tp=kutu([ob[0]])[1][2]
    if getattr(s,'uzun',0): # ayakkabıyla birlikte istenen boy
        fk=s.uzun/(tp-a[2]+.004)
        for o in ob: o.data.transform(Mt.Scale(fk,4))
        for D_ in(s.E,s.U):
            for k in D_: D_[k]=np.asarray(D_[k])*fk
        a,b=kutu(ob)
    for o in ob: o.data.transform(Mt.Translation((0,0,-a[2])))
    for k in s.E: s.E[k]=s.E[k]-[0,a[2],0]
    for k in s.U: s.U[k]=s.U[k]-[0,a[2],0]
    arm=s.iskelet()
    for o in ob:
        o.parent=arm;m=o.modifiers.new('Armature','ARMATURE');m.object=arm;o.name=o.name
    n=ucgen(ob);a,b=kutu(ob);os.makedirs(OUT+klasor,exist_ok=True);y=f'{OUT}{klasor}/{s.ad}.glb';bpy.ops.object.select_all(action='DESELECT')
    for o in ob+[arm]:o.select_set(True)
    # en çok 4 kemik
    for o in ob: sec(o);bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL',limit=4);bpy.ops.object.vertex_group_normalize_all(lock_active=False)
    for o in ob+[arm]:o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=y,export_format='GLB',use_selection=True,export_apply=False,export_yup=True,export_animations=False,export_image_format='AUTO',export_skins=True,export_cameras=False,export_lights=False,export_def_bones=False)
    print(f'{s.ad}: {n} üçgen / {sinir} {"TAMAM" if n<=sinir else "AŞTI"} | boy {b[2]-a[2]:.3f} | {os.path.getsize(y)/1e6:.1f} MB | '+', '.join(f'{o.name} {ucgen([o])}' for o in ob))
    dunya(guc);studyo();D=[];gb=560 if T_ or os.environ.get("HIZ") else 800;hd=s.E['Head'];os.makedirs(OUT+'onizleme',exist_ok=True)
    G=[(g,(0,0,b[2]/2),b[2]*.56) for g in gor]+([((22,2),(0,-.03,hd[1]+.055),.17)] if yuzyakin else [])+list(ekyakin)
    for i,(g,h,r) in enumerate(G): kamera(g,20,ob,hedef=h,boy=r);f=f'{OUT}onizleme/{s.ad}_{i}.jpg';ciz(f,gb,gb,14 if T_ or os.environ.get("HIZ") else 32);D.append(cv2.imread(f))
    cv2.imwrite(f'{OUT}onizleme/{s.ad}.jpg',np.hstack(D),[1,90]);return n
agk=_ag;komsu=_komsu
def ayak(s,paket,mat,hedef=None,cor=None):
    """ayakkabı; çorap parçası ayrılır/silinir"""
    o=s.giy('shoes_'+paket,mat,False);V=ks(o);P_=[tuple(p.vertices) for p in o.data.polygons];n=len(V);k=np.arange(n)
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    e=[(a,b) for p in P_ for a,b in zip(p,p[1:]+p[:1])];e=np.array(e);c,l=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)),False);sil_=np.zeros(n,bool);bil=s.E['LeftFoot'][1]
    for i in range(c):
        q=l==i
        if V[q,1].max()>bil+.055: sil_|=q
    bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.nonzero(sil_)[0]],context='VERTS');bm.to_mesh(o.data);bm.free();o.name='ayakkabi'
    if hedef: azalt(o,hedef)
    return o
def bagcik(P,N,q,x0,y0,y1,renk=(.6,.6,.6),n=6,gen=.021):
    """ayak üstünde bağcık: x0 ayak ekseni, y0 bilek tarafı, y1 burun tarafı"""
    x=np.abs(P[:,0])-x0;y=P[:,1];t=(y-y0)/(y1-y0);ust=(N[:,2]>.25)&(t>-.05)&(t<1.05);dil=ust*yum(gen+.003,gen,np.abs(x));k=np.zeros(len(P));p=(t*n);f=np.abs(x)/gen
    for sg in(1,-1): d=np.abs(((p+sg*x/gen*.5)%1)-.5)/n*abs(y1-y0);k=np.maximum(k,yum(.0036,.0024,d))
    k=k*dil*(t>0)*(t<1);del_=ust*yum(.0036,.0026,np.hypot(np.abs(x)-gen,(((p)%1)-.5)/n*abs(y1-y0)));return dil,k,del_
from mathutils.bvhtree import BVHTree
def agac(L):
    if not isinstance(L,(list,tuple)): L=[L]
    V=[];F=[];n=0
    for o in L: V+=[o.matrix_world@v.co for v in o.data.vertices];F+=[[i+n for i in p.vertices] for p in o.data.polygons];n=len(V)
    return BVHTree.FromPolygons(V,F)
def govdeagac(s):
    if not hasattr(s,'_gb'): s._gb=BVHTree.FromPolygons([tuple(x) for x in bl(s.V()[:13380])],[tuple(map(int,f)) for f in mh.govde()[0]])
    return s._gb
def halka(T_,c,d,pay=.002,n=24,ic=True,R=.6,yuk=None,bas=0,son=2*PI):
    """c (blender) merkezli, d normalli düzlemde yüzeye oturan halka noktaları ve normalleri"""
    d=Vc(d).normalized();u=Vc(yuk) if yuk else Vc((0,-1,0));u=(u-d*u.dot(d)).normalized();w=d.cross(u);P=[];N=[]
    for a in np.linspace(bas,son,n,endpoint=son-bas<6.28):
        e=u*math.cos(a)+w*math.sin(a);h=T_.ray_cast(Vc(c),e,R) if ic else T_.ray_cast(Vc(c)+e*R,-e,R*2)
        q=h[0] if h[0] is not None else (Vc(P[-1])-0*e if P else Vc(c)+e*.05);P.append(np.array(q+e*pay));N.append(np.array(e))
    return np.array(P),np.array(N)
def serit(P,N,gen,kal,mat,kapali=True,**k):
    """yüzeye yatan kayış"""
    return boru(P,1,mat,profil=[(-gen/2,0),(gen/2,0),(gen/2,kal),(-gen/2,kal)],yukari=N,kapali=kapali,aci=50,**k)
def indir(T_,p,d=(0,1,0),pay=.002,R=1.):
    h=T_.ray_cast(Vc(p),Vc(d).normalized(),R);return np.array(h[0]-Vc(d).normalized()*pay) if h[0] is not None else np.array(p)
def kulak(s,yan=1):
    V=s.V()[:13380];h=s.W[:13380,mh.SIRA.index('Head')]>.9;g=V[h&(V[:,0]*yan>0)];return g[(g[:,0]*yan).argmax()]
def dugme(T_,p,r,mat,d=(0,1,0),n=8,kal=.003):
    h=T_.ray_cast(Vc(p),Vc(d),1.);nn=h[1];o=sil(r,kal,(0,0,0),mat,n);o.data.transform(nn.to_track_quat('Z','Y').to_matrix().to_4x4());o.data.transform(Mt.Translation(h[0]+nn*kal*.3));return o
