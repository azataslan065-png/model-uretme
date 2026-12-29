# Bina takımı: döşenen (karo) 2K malzemeler + metre ölçekli kutu UV + köşe rengine AO; ayrıntılar ayrı atlasta
import numba as nb
from tekne import *
from arac import _sil,_bom
import ur,cv2,os,tempfile
@nb.njit(fastmath=True,parallel=True,cache=True)
def _gurp(P,n0,okt,sd,T):
    n=len(P);R=np.empty(n,np.float32)
    for i in nb.prange(n):
        a=1.;t=0.;s=0.
        for o in range(okt):
            k=1<<o;nx,ny,nz=n0[0]*k,n0[1]*k,n0[2]*k;x=P[i,0]/T*nx;y=P[i,1]/T*ny;z=P[i,2]/T*nz;X=math.floor(x);Y=math.floor(y);Z=math.floor(z);u=x-X;v=y-Y;w=z-Z;u=u*u*u*(u*(u*6-15)+10);v=v*v*v*(v*(v*6-15)+10);w=w*w*w*(w*(w*6-15)+10);q=0.
            for dx in range(2):
                for dy in range(2):
                    for dz in range(2):
                        h=(int(X+dx)%nx)*374761393+(int(Y+dy)%ny)*668265263+(int(Z+dz)%nz)*2147483647+sd*1274126177+o*97;h=(h^(h>>13))*1274126177;h=h^(h>>16);g=(h&0xffff)/65535.
                        q+=g*(u if dx else 1-u)*(v if dy else 1-v)*(w if dz else 1-w)
            t+=q*a;s+=a;a*=.5
        R[i]=t/s
    return R
_eskigur=ur.gur
def _pgur(T): 
    def g(P,f=1.,okt=4,sd=0): f=np.broadcast_to(np.asarray(f,float),(3,));n=np.maximum(1,np.round(f*T)).astype(np.int64);return _gurp(np.ascontiguousarray(P,np.float64),n,okt,sd,float(T))
    return g
KM={}
def karo(ad,tur,renk,T=2.,yatay=False,boy=2048,hk=1.,fn=None,**k):
    """T metrelik kesintisiz döşenen malzeme. fn(P,N,q,g): g=periyodik gürültü"""
    S=boy//2 if TASLAK_ else boy;v,u=np.mgrid[0:S,0:S].astype(np.float32);u=(u+.5)/S*T;v=(S-v-.5)/S*T;z=np.zeros_like(u)
    P=np.stack([u,v,z] if yatay else [u,z,v],-1).reshape(-1,3);N=np.tile(np.array([0,0,1.] if yatay else [0,-1.,0]),(S*S,1));g=_pgur(T);e=ur.gur;ur.gur=g
    M('_k',tur,renk,kir=0,esk=0,**k);d=MATS['_k']
    if fn: d['fn']=lambda P,N,q:fn(P,N,q,g)
    c,r,m,h=ur.boya(d,P,N,np.ones(S*S,np.float32),np.zeros(S*S,np.float32));ur.gur=e
    r=np.broadcast_to(r,(S*S,));m=np.broadcast_to(m,(S*S,));h=(h*hk).reshape(S,S).astype(np.float32);px=T/S;gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px);gy=(np.roll(h,1,0)-np.roll(h,-1,0))/(2*px);n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
    y='/root/fab/tmp/karo_'+ad+'_';L=cv2.GaussianBlur(h,(0,0),max(1,.02/px),borderType=cv2.BORDER_REFLECT);ao=np.clip(1-np.clip(L-h,0,1)/.02,.35,1)
    w=lambda nm,a:cv2.imwrite(y+nm+'.jpg',np.clip(a[...,::-1]*255+.5,0,255).astype(np.uint8),[1,90])
    w('b',ur.srgb(np.clip(c.reshape(S,S,3),0,1)));w('o',np.stack([ao,r.reshape(S,S),m.reshape(S,S)],-1));w('n',n*.5+.5)
    mt=ur.sonmat(ad,y+'b.jpg',y+'o.jpg',y+'n.jpg');t=mt.node_tree;p=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');l=p.inputs['Base Color'].links[0];a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1.;t.links.new(l.from_socket,mx.inputs[6]);t.links.new(a.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],p.inputs['Base Color']);KM[ad]=(mt,T);return ad
TASLAK_=bool(os.environ.get('TASLAK'))
def cizg(x,p,w):  # x'in p periyotlu derz maskesi (yarı genişlik w)
    f=(x/p)%1;return np.minimum(f,1-f)*p<w
def rnd2(a,b): v=np.sin(a*12.9898+b*78.233)*43758.5453;return v-np.floor(v)
# hazır karolar
def k_siva(ad,renk,T=3.,ince=1.): return karo(ad,'beton',renk,T,fn=lambda P,N,q,g:(q.__setitem__('h',(g(P,38,3,2)-.5)*.0016*ince+(g(P,6,3,5)-.5)*.002),q.__setitem__('c',np.array(renk)*(1+(g(P,2,4,3)-.5)*.16+(g(P,60,2,8)-.5)*.05)[:,None]),q.__setitem__('r',.82+(q['n1']-.5)*.1),q)[3])
def k_tugla(ad,renk,T=2.4,derz=(.42,.40,.37),e=.24,b=.08):
    def fn(P,N,q,g):
        x,z=P[:,0],P[:,2];s=np.floor(z/b);xx=x+(s%2)*e/2;i=np.floor(xx/e)%round(T/e);w=(g(P,30,2,4)-.5)*.003;fx=(xx/e)%1*e;fz=(z/b)%1*b;d=np.minimum(np.minimum(fx,e-fx),np.minimum(fz,b-fz))+w;m=yum(.004,.008,d);k=rnd2(i,s%round(T/b));c=np.array(renk)*(.72+.5*k+(g(P,20,3,6)-.5)*.35)[:,None];c=kar(c,c*np.array([.55,.45,.45]),(rnd2(i+3,s)>.86)*.7);q['c']=kar(np.array(derz)*(1+(g(P,80,2,2)-.5)*.3)[:,None],c,m);q['h']=m*.006+(g(P,90,3,9)-.5)*.0012;q['r']=.88-.06*m;return q
    return karo(ad,'beton',renk,T,fn=fn)
def k_beton(ad,renk=(.42,.41,.39),T=3.,yatay=False,panel=None,pur=.75):
    def fn(P,N,q,g):
        l=g(P,2,5,3);q['c']=np.array(renk)*(1+(l-.5)*.42+(g(P,50,3,4)-.5)*.18)[:,None];q['r']=pur+(l-.5)*.25;q['h']=(g(P,30,4,5)-.5)*.0012-yum(.74,.80,g(P,26,2,7))*.003
        if panel: a,b=(P[:,0],P[:,1] if yatay else P[:,2]);k=cizg(a,panel[0],.006)|cizg(b,panel[1],.006);q['h']-=k*.006;q['c']*=(1-.5*k)[:,None]
        return q
    return karo(ad,'beton',renk,T,yatay,fn=fn)
def k_karo(ad,renk,T=2.4,p=.60,derz=(.30,.30,.29),yatay=True,pur=.28,w=.0025,renk2=None,oyn=.08):
    def fn(P,N,q,g):
        a,b=P[:,0],(P[:,1] if yatay else P[:,2]);k=cizg(a,p,w)|cizg(b,p,w);i,j=np.floor(a/p),np.floor(b/p);c=np.array(renk)*np.ones((len(a),1))
        if renk2 is not None: c=np.where(((i+j)%2==0)[:,None],c,np.array(renk2))
        c=c*(1-oyn/2+oyn*rnd2(i,j)+(g(P,8,5,3)-.5)*.14+(g(P,120,2,3)-.5)*.10)[:,None];q['c']=np.where(k[:,None],np.array(derz),c);q['r']=np.where(k,.85,pur+(g(P,5,4,6)-.5)*.16);q['h']=k*-.0025;return q
    return karo(ad,'beton',renk,T,yatay,fn=fn)
def k_sac(ad,renk,T=2.,p=.20,pur=.42,kesit='trapez',yatay=False,kir=.25):
    def fn(P,N,q,g):
        f=(P[:,0]/p)%1;pr=yum(.10,.20,f)*yum(.60,.50,f) if kesit=='trapez' else .5+.5*np.cos(f*2*PI);l=g(P*[1,1,1],[5,5,1],4,3);q['c']=np.array(renk)*(.80+.24*pr+(l-.5)*.12)[:,None];pa=yum(.66,.82,g(P,[9,9,1],4,8))*kir;q['c']=kar(q['c'],np.array([.24,.13,.07]),pa);q['r']=pur+(l-.5)*.18+pa*.3;q['m']=np.zeros(len(f),np.float32);q['h']=pr*.022;return q
    return karo(ad,'boya',renk,T,yatay,hk=.9,fn=fn)
def k_ahsap(ad,renk,T=2.4,p=.15,dik=True,yatay=False,pur=.7,yip=.3,derz=.003,boya_=None):
    """dik: tahtalar düşey uzar"""
    def fn(P,N,q,g):
        a=P[:,0];b=P[:,1] if yatay else P[:,2]
        if not dik: a,b=b,a
        i=np.floor(a/p);o=rnd2(i,i*0+3)*T;Q=np.stack([a,i*0+rnd2(i,i*0)*T,(b+0)],1);f1=g(Q,[34,3,1.7],5,8);ha=np.sin((f1*8+g(Q,[4,3,.9],3,2)*2)*2*PI)*.5+.5;ip=g(Q,[330,3,5],3,9);t=.70+.36*rnd2(i,i*0+7);c=np.array(renk)*(t*(.78+.22*ha+(ip-.5)*.45))[:,None]
        if boya_ is not None: s=yum(.55,.68,g(Q,[22,3,2.5],4,4)*.8+ip*.2)*yip;c=kar(np.array(boya_)*(.92+.10*rnd2(i,i*0+5)+(ip-.5)*.10)[:,None],c*.8,s)
        f=(a/p)%1*p;k=np.minimum(f,p-f)<derz;ek=np.abs((b-o+T/2)%T-T/2)<derz*.7;k=k|ek;c=np.where(k[:,None],c*.18,c);q['c']=c;q['r']=pur+(ip-.5)*.25;q['h']=np.where(k,-.004,(ip-.5)*.0012+(ha-.5)*.0005-((f/p-.5)**2)*.004);return q
    return karo(ad,'beton',renk,T,yatay,fn=fn)
def k_kiremit(ad,renk=(.46,.16,.08),T=2.4,p=.30,s=.40):
    def fn(P,N,q,g):
        x,z=P[:,0],P[:,2];j=np.floor(z/s);fz=(z/s)%1;fx=(x/p)%1;i=np.floor(x/p);dal=np.sin(fx*PI)**.7*.045+(1-fz)*.018;k=rnd2(i,j);l=g(P,3,5,3);c=np.array(renk)*(.70+.5*k+(g(P,40,3,4)-.5)*.4)[:,None];y=yum(.58,.78,l)*.5;c=kar(c,np.array([.16,.14,.08]),y);go=np.exp(-(fz/.05)**2)*.55+np.exp(-(np.minimum(fx,1-fx)/.05)**2)*.5;q['c']=c*(1-np.clip(go,0,.7))[:,None];q['h']=dal;q['r']=.82;return q
    return karo(ad,'beton',renk,T,fn=fn,hk=.8)
def k_tas(ad,renk=(.46,.42,.35),T=3.,e=.60,b=.30):
    def fn(P,N,q,g):
        x,z=P[:,0],P[:,2];s=np.floor(z/b);xx=x+(s%2)*e*.5;i=np.floor(xx/e)%round(T/e);fx=(xx/e)%1*e;fz=(z/b)%1*b;d=np.minimum(np.minimum(fx,e-fx),np.minimum(fz,b-fz))+(g(P,14,3,4)-.5)*.022;m=yum(.004,.018,d);k=rnd2(i,s%round(T/b));c=np.array(renk)*(.72+.5*k+(g(P,9,5,6)-.5)*.5)[:,None];q['c']=kar(np.array([.34,.32,.28])*np.ones((len(x),1)),c,m);q['h']=m*.014+(g(P,14,5,9)-.5)*.014*m;q['r']=.9;return q
    return karo(ad,'beton',renk,T,fn=fn)
class Bina(Tasit):
    def __init__(s,ad): super().__init__(ad,None);s.K=[];s.b=1.6
    # --- karo yüzeyler
    def yz(s,Q,mat,b=None,cift=False):
        """dörtgen (4 nokta, dıştan bakışta saat yönü tersi), b metrede bir böl"""
        b=b or s.b;Q=np.array(Q,float);m=max(1,int(math.ceil(max(np.linalg.norm(Q[1]-Q[0]),np.linalg.norm(Q[2]-Q[3]))/b-.01)));n=max(1,int(math.ceil(max(np.linalg.norm(Q[3]-Q[0]),np.linalg.norm(Q[2]-Q[1]))/b-.01)));bm=bmesh.new()
        V=[[bm.verts.new((Q[0]*(1-i/m)+Q[1]*i/m)*(1-j/n)+(Q[3]*(1-i/m)+Q[2]*i/m)*j/n) for j in range(n+1)] for i in range(m+1)]
        for i in range(m):
            for j in range(n): 
                try: bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
                except ValueError: pass
        s.K.append(s._k(bm,mat));return s.K[-1]
    def _k(s,bm,mat): 
        me=bpy.data.meshes.new('k');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('k',me);bpy.context.collection.objects.link(o);me.materials.append(KM[mat][0]);return o
    def kk(s,b,p,mat,yuz='xXyYzZ',mats={}):
        """karo kutu: b boyut, p merkez; yuz: çizilecek yüzler (küçük = −, büyük = +)"""
        x,y,z=p;a,c,h=b[0]/2,b[1]/2,b[2]/2;F={'y':[(x-a,y-c,z-h),(x+a,y-c,z-h),(x+a,y-c,z+h),(x-a,y-c,z+h)],'Y':[(x+a,y+c,z-h),(x-a,y+c,z-h),(x-a,y+c,z+h),(x+a,y+c,z+h)],'x':[(x-a,y+c,z-h),(x-a,y-c,z-h),(x-a,y-c,z+h),(x-a,y+c,z+h)],'X':[(x+a,y-c,z-h),(x+a,y+c,z-h),(x+a,y+c,z+h),(x+a,y-c,z+h)],'Z':[(x-a,y-c,z+h),(x+a,y-c,z+h),(x+a,y+c,z+h),(x-a,y+c,z+h)],'z':[(x-a,y+c,z-h),(x+a,y+c,z-h),(x+a,y-c,z-h),(x-a,y-c,z-h)]}
        for f in yuz: s.yz(F[f],mats.get(f,mat))
    def ko(s,o,mat):  # hazır nesneyi karo malzemeye al
        o.data.materials.clear();o.data.materials.append(KM[mat][0]);o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons));s.K.append(o);return o
    def duvar(s,a,b,z0,z1,dis,ic,kal=.25,ac=(),kenar=None,ust=True,uc=(0,0)):
        """a→b (dış sağda kalır). ac: [(u0,z0,u1,z1)] açıklıklar"""
        a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);t=(b-a)/L;n=np.array([t[1],-t[0]]);kenar=kenar or dis;p=lambda u,d,z:(a[0]+t[0]*u-n[0]*d,a[1]+t[1]*u-n[1]*d,z)
        U=sorted({0.,L,*[x for q in ac for x in(q[0],q[2])]});Z=sorted({z0,z1,*[x for q in ac for x in(q[1],q[3])]});U=[u for u in U if -1e-6<=u<=L+1e-6];Z=[z for z in Z if z0-1e-6<=z<=z1+1e-6]
        for u0,u1 in zip(U,U[1:]):
            for w0,w1 in zip(Z,Z[1:]):
                um,zm=(u0+u1)/2,(w0+w1)/2
                if any(q[0]<um<q[2] and q[1]<zm<q[3] for q in ac): continue
                s.yz([p(u0,0,w0),p(u1,0,w0),p(u1,0,w1),p(u0,0,w1)],dis);i0,i1=max(u0,kal*uc[0]),min(u1,L-kal*uc[1])
                if i1>i0: s.yz([p(i1,kal,w0),p(i0,kal,w0),p(i0,kal,w1),p(i1,kal,w1)],ic)
        for u0,w0,u1,w1 in ac:
            s.yz([p(u0,0,w0),p(u0,kal,w0),p(u0,kal,w1),p(u0,0,w1)][::1],kenar);s.yz([p(u1,kal,w0),p(u1,0,w0),p(u1,0,w1),p(u1,kal,w1)],kenar);s.yz([p(u0,kal,w1),p(u1,kal,w1),p(u1,0,w1),p(u0,0,w1)],kenar)
            if w0>z0+.01: s.yz([p(u0,0,w0),p(u1,0,w0),p(u1,kal,w0),p(u0,kal,w0)],kenar)
        if ust: s.yz([p(0,0,z1),p(L,0,z1),p(L,kal,z1),p(0,kal,z1)],kenar)
        return p
    def dogr(s,p,q,mat='alum',w=.06,d=.06): 
        """detay çubuk p→q dikdörtgen kesit"""
        p,q=np.array(p,float),np.array(q,float);v=q-p;yk=(0,0,1) if abs(v[2])<.9*np.linalg.norm(v) else (0,1,0);s.D.append(boru([p,q],1,mat,profil=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)],yukari=yk))
    def pencere(s,P,u0,z0,u1,z1,nx=1,nz=1,mat='alum',d=.12,w=.06,cam=True,alt=True):
        """P: duvar() döndürdüğü yer fonksiyonu; açıklığa çerçeve + cam"""
        for i in range(nx+1): u=u0+(u1-u0)*i/nx+(w/2 if i==0 else -w/2 if i==nx else 0);o_=0 if i in(0,nx) else w;s.dogr(P(u,d,z0+o_*alt),P(u,d,z1-o_),mat,w,w)
        for j in range(nz+1):
            if j==0 and not alt: continue
            z=z0+(z1-z0)*j/nz+(w/2 if j==0 else -w/2 if j==nz else 0);s.dogr(P(u0+w,d,z),P(u1-w,d,z),mat,w*.8 if 0<j<nz else w,w*.8 if 0<j<nz else w)
        if cam: s.camd([P(u0,d,z0),P(u1,d,z0),P(u1,d,z1),P(u0,d,z1)])
    def camd(s,Q): 
        bm=bmesh.new();bm.faces.new([bm.verts.new(q) for q in Q]);s.CM.append(ur._ob(bm,'cam'))
    def zemin(s,x0,y0,x1,y1,z,mat,alt=None): 
        s.yz([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],mat)
        if alt: s.yz([(x0,y1,z-.001),(x1,y1,z-.001),(x1,y0,z-.001),(x0,y0,z-.001)],alt)
    def tavan(s,x0,y0,x1,y1,z,mat): s.yz([(x0,y1,z),(x1,y1,z),(x1,y0,z),(x0,y0,z)],mat)
    def kaplama(s,o,T_):
        """kutu izdüşüm UV (metre/T); eğimlide eğim boyunca"""
        me=o.data
        if not me.uv_layers: me.uv_layers.new(name='UVMap')
        nl=len(me.loops);vi=np.zeros(nl,int);me.loops.foreach_get('vertex_index',vi);co=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)[vi];no=np.zeros(len(me.polygons)*3);me.polygons.foreach_get('normal',no);no=no.reshape(-1,3);ls=np.zeros(len(me.polygons),int);me.polygons.foreach_get('loop_total',ls);n=np.repeat(no,ls,0);mi=np.zeros(len(me.polygons),int);me.polygons.foreach_get('material_index',mi);T=np.array(T_)[np.repeat(mi,ls)]
        dz=np.abs(n[:,2])>.985;h=np.hypot(n[:,0],n[:,1])+1e-9;tx,ty=-n[:,1]/h,n[:,0]/h;u=co[:,0]*tx+co[:,1]*ty;ax=np.abs(n[:,2]);v=np.where(ax<.17,co[:,2],co[:,2]/np.maximum(np.sqrt(np.clip(1-n[:,2]**2,0,1)),.05));u=np.where(dz,co[:,0],u);v=np.where(dz,co[:,1],v);uv=np.stack([u/T,v/T],1);me.uv_layers[0].data.foreach_set('uv',uv.ravel())
    def bitir(s,sinir,atlas=2048,cam=((.35,.42,.44),.22,.04),pahr=.006,grup=1,dilim=0,klasor='yalikent',kose=None,**k):
        for o in s.K:
            if not o.get('uvli'): s.kaplama(o,[KM[m.name][1] for m in o.data.materials])
        kb=birles(s.K,'yapi');bm=bmesh.new();bm.from_mesh(kb.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005);bmesh.ops.split_edges(bm,edges=[e for e in bm.edges if len(e.link_faces)!=2 or e.calc_face_angle(0)>.6 or e.link_faces[0].material_index!=e.link_faces[1].material_index]);bm.to_mesh(kb.data);bm.free()
        kb.data.set_sharp_from_angle(angle=math.radians(40))
        ag=kb.data.color_attributes.new('Col','BYTE_COLOR','CORNER');kb.data.color_attributes.active_color=ag
        if grup>1 or dilim: [dil(o,dilim) for o in _d(s.D)] if dilim else 0
        P=[]
        if s.D:
            ayir(s.D)
            L=sorted(_d(s.D),key=lambda o:-alan(o));t=0;kk=0;Z=[[] for _ in range(grup)];top=sum(alan(o) for o in L)/grup
            for o in L:
                Z[kk].append(o);t+=alan(o)
                if t>=top*(kk+1) and kk<grup-1: kk+=1
            for i,z in enumerate(Z):
                if z: b=birles(z,f'ayrinti{i}');pisir(s.ad,f'ayrinti{i}',[b],atlas,pahr,isikguc=1.3,pay=.002,cift=True);P.append(b)
        # köşe rengine AO
        sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=24 if TASLAK_ else 96;w=bpy.data.worlds.new('ao') if not sc.world else sc.world;w.light_settings.distance=2.2;sec(kb);bpy.context.view_layer.objects.active=kb
        for o in s.CM: o.hide_render=True
        bpy.ops.object.bake(type='AO',target='VERTEX_COLORS');[setattr(o,'hide_render',False) for o in s.CM]
        n=len(ag.data);c=np.zeros(n*4,np.float32);ag.data.foreach_get('color',c);c=c.reshape(-1,4);a=np.clip(c[:,0],0,1);print('   AO köşe ort',round(float(a.mean()),3),'köşe',n);a=.58+.42*np.clip(a*1.08,0,1)**.8;c[:,:3]=a[:,None];c[:,3]=1;ag.data.foreach_set('color',c.ravel())
        if s.CM: cm=birles(s.CM,'cam');boya_(cm,'cam');cm.data.materials[0]=cammat('cam',*cam)
        if P: P[0].name='ayrinti'
        return bitir(s.ad,klasor,sinir,**k)
from ur import _d
from arac import alan,dil,ayir
import numba as nb

def silindir(B,r0,r1,z0,z1,mat,n=24,p=(0,0),nz=None,a0=0,a1=2*PI,ic=False,at=()):
    """karo malzemeli dönel yüzey (UV: çevre boyunca)"""
    nz=nz or max(1,int((z1-z0)/1.6));bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap');T=KM[mat][1];tur=max(1,round(2*PI*max(r0,r1)/T))*T/(2*PI);V=[[bm.verts.new((p[0]+math.cos(a)*(r0+(r1-r0)*t),p[1]+math.sin(a)*(r0+(r1-r0)*t),z0+(z1-z0)*t)) for a in np.linspace(a0,a1,n+1)] for t in np.linspace(0,1,nz+1)]
    for j in range(nz):
        for i in range(n):
            if any(x0<=(a0+(a1-a0)*(i+.5)/n)%(2*PI)<=x1 and y0<=z0+(z1-z0)*(j+.5)/nz<=y1 for x0,x1,y0,y1 in at): continue
            q=[V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]];g=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
            if ic: q=q[::-1];g=g[::-1]
            f=bm.faces.new(q);f.smooth=True
            for l,(a,b) in zip(f.loops,g): l[uv].uv=((a0+(a1-a0)*a/n)*tur/T,(z0+(z1-z0)*b/nz)/T)
    o=B._k(bm,mat);o['uvli']=1;B.K.append(o);return o
def disk(B,r0,r1,z,mat,n=24,p=(0,0),alt=False,sek=0.,bos=()):
    bm=bmesh.new();A=np.arange(n)/n*2*PI+sek;R=[[bm.verts.new((p[0]+math.cos(a)*r,p[1]+math.sin(a)*r,z)) for a in A] if r>0 else [bm.verts.new((p[0],p[1],z))] for r in(r0,r1)]
    for i in range(n):
        if any(b0<=(A[i]+PI/n)%(2*PI)<=b1 for b0,b1 in bos): continue
        q=list(dict.fromkeys([R[0][i%len(R[0])],R[1][i],R[1][(i+1)%n],R[0][(i+1)%len(R[0])]]));bm.faces.new(q[::-1] if alt else q)
    B.K.append(B._k(bm,mat))
