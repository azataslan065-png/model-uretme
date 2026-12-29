import sys,subprocess,os;sys.path[:0]=['/root/fab','/root/fab/m']
TM='/root/fab/tmp/taraftar/';os.makedirs(TM,exist_ok=True)
i=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else None
if i is not None:
    import ur
    from poz import *;from ortak_y import *
    B=[dict(u=1.78,c='male',yas=36,kas=.5,kilo=.60,ten='skin_middleage_caucasian_male.jpg',sac='short02',sr=(.06,.04,.025),g='mont',atki=1,p='dur',alt=(.045,.06,.10)),
       dict(u=1.68,c='female',yas=29,kas=.48,kilo=.46,ten='skin_young_caucasian_female.jpg',sac='toigo_inverted_bob',sr=(.16,.085,.035),g='kazak',p='kol',alt=(.05,.07,.13)),
       dict(u=1.76,c='male',yas=19,kas=.5,kilo=.40,ten='skin_young_caucasian_male.jpg',sac='short02',sr=(.03,.022,.016),g='tisort',p='sevin',alt=(.07,.09,.14)),
       dict(u=1.68,c='male',yas=71,kas=.38,kilo=.62,ten='skin_old_caucasian_male.jpg',sac=None,sr=(.4,.4,.4),g='mont',bere=1,p='dur2',alt=(.12,.10,.08)),
       dict(u=1.60,c='female',yas=67,kas=.38,kilo=.64,ten='skin_old_caucasian_female.jpg',sac='toigo_inverted_bob',sr=(.42,.40,.38),g='kazak',atki=1,p='alkis',alt=(.07,.06,.07)),
       dict(u=1.66,c='female',yas=21,kas=.5,kilo=.42,ten='skin_young_caucasian_female.jpg',sac='toigo_inverted_bob',sr=(.035,.022,.015),g='tisort',p='alkis',alt=(.04,.05,.08)),
       dict(u=1.75,c='male',yas=49,kas=.45,kilo=.78,ten='skin_middleage_caucasian_male.jpg',sac=None,sr=(.05,.04,.03),g='tisort',p='bel',alt=(.03,.032,.036)),
       dict(u=1.80,c='male',yas=26,kas=.55,kilo=.50,ten='skin_young_caucasian_male2.jpg',sac=None,sr=(.05,.035,.02),g='mont',bere=1,atki=1,p='yumruk',alt=(.055,.055,.06))][i]
    ad=f'taraftar{i}';s=Kisi(ad,B['u'],B['c'],yas=B['yas'],kas=B['kas'],kilo=B['kilo'],boy=.5);s.icsiz=1
    M('ust','kumas',(.80,.80,.79),ip=1100 if B['g']!='kazak' else 500,kivrim=.007,kir=0,esk=0);M('alt','kumas',B['alt'],ip=1000,kivrim=.008,kir=0);M('ayk','deri',(.05,.048,.045),pur=.55);M('orgu_','orgu',(.80,.80,.79),ip=700,kir=0)
    s.ayakkabi('spor','ayk',500);s.alt('pant','alt',paca=s.bilek+.004,bol=(.010,.026),us=.55,hedef=900,kare=26)
    kw=dict(mont=dict(kol=s.kollen-.006,yaka=.016,etek_=.10,bol=(.026,.030),katman=.004,bukul=.3),kazak=dict(kol=s.kollen-.004,yaka=.014,etek_=.07,bol=(.016,.022),katman=.003),tisort=dict(kol=.23,yaka=.004,etek_=.075,bol=(.014,.024)))[B['g']];u=s.ust('ust_','ust',hedef=1500,**kw)
    if B['g']=='mont': s.yakacik(u,'ust',dik=.036,kat=0,ac=.014)
    A_=[]
    if B.get('bere'):
        b=s.bas();T=agac(s.hi) if s.hi else None;hz=b['tp'];hd=bA(s.E['Head']);g=np.array(s.goz(),float);cy=g[1]+.098;z0=g[2]+.032;h=hz-z0;L=[]
        for z,k in((0,1.03),(.036,1.07),(h*.50,1.04),(h*.80,.84),(h+.004,.46)): L.append([(math.cos(a)*.084*k,cy+math.sin(a)*.106*k-.0,z0+z+.010*math.sin(a)*-1+.012) for a in np.arange(11)/11*2*PI])
        o=loft(L,'orgu_',aci=80);o.name='bere';s.par(o,'Head')
    if B.get('atki'):
        nk=bA(s.boyun);c=nk+[0,-.006,.012];P=[c+np.array([math.cos(a)*.088,math.sin(a)*.092-.004,.016*math.sin(a)+(.012 if k else 0)]) for k in(0,) for a in np.linspace(-PI/2-.35,PI*1.5+.35,18)];o=boru(P,1,'orgu_',profil=[(-.020,-.038),(.012,-.040),(.024,0),(.010,.036),(-.016,.030)],yukari=(0,0,1));on=-1.;y=c[1]-.115;TT=agac(s.hi)
        e=[];
        for sx,L_ in((.035,.34),(-.030,.27)):
            pt=[]
            for t in np.linspace(0,1,5): q=indir(TT,(sx*(1+.5*t),-.7,c[2]-.02-L_*t),(0,1,0),.014);pt.append(q)
            e.append(boru(pt,1,'orgu_',profil=[(-.048,-.006),(.048,-.006),(.048,.006),(-.048,.006)],yukari=(0,-1,0)))
        o=birles([o]+e);o.name='atki';s.par(o,'Spine2')
    us=[o for o in s.lo if o.data.materials and o.data.materials[0].name.split('.')[0] in('ust','orgu_')]
    for q,o in enumerate(us): o.name=f'ustparca{q}' if not o.name.startswith('bere') else 'ustbere'
    print('PARCA',[o.name for o in s.lo])
    kk=[o for o in s.lo if o not in us];pisir(ad,'ust',us,1024,0,hi=s.hi,cage=.012,cift=True);
    ay=[o.name.split('.')[0] for o in us]
    s.bitir_kisi(B['ten'],9999,'_t',sac=B['sac'],sacrenk=B['sr'],sachedef=500,kasrenk=tuple(np.array(B['sr'])*.7),tenhedef=2000,koru=.3,atlas=1024,gor=((25,4),),yuzyakin=False,ayri=ay)
    # poz
    p=Poz(s);sh=lambda t:p.bas(t+'Arm');nm=B['p'];rg=np.random.default_rng(i)
    p.e('Spine',2);p.e('Neck',2*rg.normal());p.e('Head',rg.normal()*3,0,rg.normal()*10)
    for t,m in(('Left',1),('Right',-1)):
        S=sh(t)
        H=dict(dur=(m*.14,-.05,-.50),dur2=(m*.05,-.24,-.36) if m>0 else (m*.12,-.04,-.48),kol=(-m*.16,-.20,-.24),sevin=(m*.16,-.10,.52),alkis=(-m*.155,-.34,-.06+.02*m),bel=(m*.05,-.10,-.34),yumruk=(m*.10,-.22,.46) if m<0 else (m*.12,-.06,-.50))[nm];k={'kol':(m*.8,.3,-1),'sevin':(m,.4,.1),'alkis':(m*.9,.25,-1),'bel':(m,.7,-.2),'yumruk':(m*1,.2,.0) if m<0 else (m*.3,1,-.2)}.get(nm,(m*.3,1,-.2))
        p.ik(t+'Arm',t+'ForeArm',t+'Hand',S+np.array(H)*(s.k if hasattr(s,'k') and isinstance(s.k,float) else 1)*B['u']/1.75,k)
        if nm=='alkis': p.yon(t+'Hand',t+'HandMiddle1',(-m*.12,-.75,.65))
        if nm=='sevin': p.yon(t+'Hand',t+'HandMiddle1',(m*.1,-.1,1))
        p.parmak(t,70 if nm in('sevin','yumruk') and (m<0 or nm=='sevin') else 14)
        f=p.bas(t+'Foot');p.ik(t+'UpLeg',t+'Leg',t+'Foot',f+[m*-.03+rg.normal()*.015,-.05*rg.random()*(m>0),0],(m*.1,-1,0))
    ob=s.parca;_z=p.bas('Neck')[2]+.02;p.uygula(ob);sg=next(o for o in ob if o.name.startswith('sac'));U=[o for o in ob if o.name.split('.')[0] in ay and o.name.split('.')[0]!='ustbere'];UB=[o for o in ob if o.name.split('.')[0]=='ustbere']
    te=next(o for o in ob if o.name.startswith('ten'));ky=next(o for o in ob if o.name.startswith('kiyafet'));us=birles(U,'ust')
    # kaş/kirpik at: göz+saç kalsın (UV'ye göre: x>.75 kaş, y alt orta kirpik)
    bm=bmesh.new();bm.from_mesh(sg.data);uv=bm.loops.layers.uv.active;sil_l=[f for f in bm.faces if (lambda u,v:(.5<u<.75 and v<.5))(*np.mean([tuple(l[uv].uv) for l in f.loops],0))];bmesh.ops.delete(bm,geom=sil_l,context='FACES');bm.to_mesh(sg.data);bm.free()
    def ind(o,n):
        nn=ucgen([o]);m=o.modifiers.new('d','DECIMATE');m.ratio=min(1,n/nn);m.use_collapse_triangulate=True;uygula(o)
    _T=agac(us)
    for v_ in te.data.vertices:
        h_=_T.find_nearest(v_.co,.022)
        if h_[0] is not None and v_.co.z<_z: v_.co-=v_.normal*.013
    azalt(te,360 if B['g']!='tisort' else 440,koru=np.where(ks(te)[:,1]>_z,.8,0));ind(sg,170 if B['sac'] else 60);ind(ky,300);ind(us,360-(sum(ucgen([o]) for o in UB)))
    tot=sum(ucgen([o]) for o in[te,sg,ky,us]+UB)
    if tot>1195: ind(us,ucgen([us])-(tot-1190))
    from scipy.spatial import cKDTree
    bm=bmesh.new();bm.from_mesh(us.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bk_=cKDTree(np.array([tuple(e.verts[0].co.lerp(e.verts[1].co,u)) for e in bm.edges if e.is_boundary for u in(0,.25,.5,.75)]));bm.free();_T=agac(us);bm=bmesh.new();bm.from_mesh(te.data);gz=set()
    for v_ in bm.verts:
        if v_.co.z>_z: continue
        h_=_T.find_nearest(v_.co,.06)
        if h_[0] is not None and bk_.query(np.array(h_[0]))[0]>.018: gz.add(v_)
    F_=[f for f in bm.faces if all(v in gz for v in f.verts)];bmesh.ops.delete(bm,geom=F_,context='FACES');bm.to_mesh(te.data);bm.free();print('altta kalan ten yüzü',len(F_))
    print('BERE',[(o.name,ucgen([o])) for o in UB],ucgen([us]))
    if UB: us=birles([us]+UB,'ust')
    # atlas karoları
    def res(o,tip):
        m=o.data.materials[0];p_=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        ims=[n.image for n in m.node_tree.nodes if n.type=='TEX_IMAGE'];
        def bul(sk):
            gez=[l.from_node for l in p_.inputs[sk].links];
            while gez:
                n=gez.pop()
                if n.type=='TEX_IMAGE': return bpy.path.abspath(n.image.filepath)
                for q in n.inputs: gez+=[l.from_node for l in q.links]
        return bul(tip)
    K={}
    for o,(x,y,w,h),k,WH in((te,((i%4)*512,(i//4)*512,512,512),'g',(2048,2048)),(ky,((i%4)*512,1024+(i//4)*384,512,384),'g',(2048,2048)),(sg,(i*256,1792,256,256),'g',(2048,2048)),(us,((i%4)*512,(i//4)*512,512,512),'u',(2048,1024))):
        for sk,nm_ in(('Base Color','b'),('Roughness','o'),('Normal','n')):
            f=res(o,sk);
            if f is None: continue
            a=cv2.imread(f,cv2.IMREAD_UNCHANGED);a=a if a.ndim==3 else np.dstack([a]*3);a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)]) if a.shape[2]==3 else a;cv2.imwrite(f'{TM}{i}_{k}_{nm_}_{x}_{y}.png',cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA))
        L=o.data.uv_layers.active or o.data.uv_layers[0];u_=np.empty(len(o.data.loops)*2);L.data.foreach_get('uv',u_);u_=u_.reshape(-1,2);u_=np.clip(u_,0.002,.998);u_[:,0]=(x+u_[:,0]*w)/WH[0];u_[:,1]=1-(y+(1-u_[:,1])*h)/WH[1];L.data.foreach_set('uv',u_.astype(np.float32).ravel())
        for l in [q for q in o.data.uv_layers if q!=L]: o.data.uv_layers.remove(l)
        L.name='UVMap'
    r_=np.random.default_rng(i);W_,H_=512,384;pn=cv2.resize(r_.random((96,128)).astype(np.float32),(W_,H_),interpolation=2)*.5+cv2.resize(r_.random((6,24)).astype(np.float32),(W_,H_),interpolation=2)*.5;kt=np.array(B['alt'])[None,None]*(.80+.40*pn[...,None]);kt[320:]=np.array([.05,.048,.045])*(.85+.3*pn[320:,:,None]);yy=np.linspace(1,0,320);kt[:320]*=(1-.35*np.exp(-((yy-.88)/.10)**2))[:,None,None]
    kx,ky0=(i%4)*512,1024+(i//4)*384;cv2.imwrite(f'{TM}{i}_g_b_{kx}_{ky0}.png',np.dstack([np.uint8(np.clip(srgb(np.clip(kt,0,1)),0,1)*255)[...,::-1],np.full((H_,W_),255,np.uint8)]));cv2.imwrite(f'{TM}{i}_g_o_{kx}_{ky0}.png',np.dstack([np.full((H_,W_),v_,np.uint8) for v_ in(0,205,255,255)]));cv2.imwrite(f'{TM}{i}_g_n_{kx}_{ky0}.png',np.dstack([np.full((H_,W_),v_,np.uint8) for v_ in(255,128,128,255)]))
    kv=ks(ky);z0_=kv[:,1].min();ul=ky.data.uv_layers[0].data
    for f_ in ky.data.polygons:
        ii=list(f_.vertices);ay__=kv[ii,1].max()<z0_+.115;x_=(kv[ii,0]*np.sign(kv[ii,0].mean()));nx=abs(f_.normal.x)>.7
        for q_,(li,vi) in enumerate(zip(f_.loop_indices,ii)):
            u0=np.clip((kv[vi,2] if nx else kv[vi,0])/.7+.5,.02,.98);v0=(320+8+44*np.clip((kv[vi,1]-z0_)/.115,0,1))/H_ if ay__ else (6+308*(1-np.clip((kv[vi,1]-z0_-.05)/1.0,0,1)))/H_
            ul[li].uv=((kx+u0*W_)/2048,1-(ky0+v0*H_)/2048)
    g=birles([te,sg,ky],'govde')
    for o in(g,us):
        bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3]);bm.to_mesh(o.data);bm.free()
    g.data.materials.clear();us.data.materials.clear();np.savez(f'{TM}{i}.npz',**{f'{n}_{k}':v for n,o in(('g',g),('u',us)) for k,v in(('v',ks(o)),('f',np.array([list(p.vertices) for p in o.data.polygons])),('uv',(lambda a:(o.data.uv_layers[0].data.foreach_get('uv',a),a)[1])(np.empty(len(o.data.loops)*2)).reshape(-1,3,2)))});print(ad,'üçgen',ucgen([g,us]));sys.exit()
for k in ([] if os.environ.get('BIRLES') else range(8)):
    r=subprocess.run([sys.executable,__file__,str(k)],capture_output=True,text=True);l=[x for x in r.stdout.split('\n') if x.startswith('taraftar') or 'PARCA' in x];print(l[-1] if l and r.returncode==0 else 'HATA '+r.stderr[-900:],flush=True)
from ur import *
import glob
from ur import _yay
yeni()
def at(k,WH):
    Y={}
    for nm,df in(('b',(128,128,128,0)),('o',(0,200,255,255)),('n',(255,128,128,255))):
        a=np.zeros((WH[1],WH[0],4),np.uint8);a[:]=df
        for f in glob.glob(f'{TM}*_{k}_{nm}_*.png'): p=os.path.basename(f)[:-4].split('_');t=cv2.imread(f,-1);x,y=int(p[3]),int(p[4]);t=np.uint8(t*.45+np.array([255,128,128,255])*.55) if k=='u' and nm=='n' else t;a[y:y+t.shape[0],x:x+t.shape[1]]=t
        Y[nm]=f'{CIK}saha_taraftar_{k}_{nm}.'+('png' if nm=='b' and k=='g' else 'jpg');cv2.imwrite(Y[nm],a if Y[nm].endswith('png') else a[...,:3],[] if Y[nm].endswith('png') else [1,93])
    return Y
import fb
g=at('g',(2048,2048));u=at('u',(2048,1024));mg=fb.dokulu('taraftar',g['b'],g['n'],rmap=g['o'],alfa='kes',cift=True) if hasattr(fb,'dokulu') else None;b=np.full((64,64,3),232,np.uint8);cv2.imwrite(TM+'beyaz.png',b);mu=fb.dokulu('ust_beyaz',TM+'beyaz.png',None,rough=.85,cift=True)
X=[]
for k in range(8):
    Z=np.load(f'{TM}{k}.npz');dx=(k-3.5)*.72
    for n,m in(('g',mg),('u',mu)):
        me=bpy.data.meshes.new('t');v=Z[n+'_v'][:,[0,2,1]]*[1,-1,1];
        if n=='g': dz=min(Z['g_v'][:,1].min(),Z['u_v'][:,1].min())
        v[:,2]-=dz;v[:,0]+=dx;me.from_pydata(v.tolist(),[],Z[n+'_f'].tolist());me.update();l=me.uv_layers.new(name='UVMap');l.data.foreach_set('uv',Z[n+'_uv'].astype(np.float32).ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(m);me.set_sharp_from_angle(angle=math.radians(62 if n=='u' else 85));o=bpy.data.objects.new(('govde' if n=='g' else 'ust')+f'_{k+1}',me);bpy.context.collection.objects.link(o);X.append(o)
    a=X[-2];o=birles([a,X[-1]]);o.name=o.data.name=f'taraftar_{k+1}';X=X[:-2]+[o];print(o.name,ucgen([o]))
bitir('saha_taraftar_seti','saha',9600,gor=((12,6),(192,6)),yakin=[((10,6),(-1.45,0,1.05),1.05),((10,6),(1.45,0,1.05),1.05),((15,4),(-.4,0,1.35),.5)])
