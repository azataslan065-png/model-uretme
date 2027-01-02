# Yok oluş modelleri çekirdeği: ayrıntılı ağ → düşük ağ → xatlas → normal, renk, AO, pürüz, ışıma pişirme → GLB. y yukarı, metre (ayrıca yazılmadıkça)
import numpy as np,math,os,sys,json,struct,io,time,cv2
from numba import njit,prange
import xatlas,fast_simplification as fs,trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
PI=math.pi;CIK='/root/tri/yo/cik/';HIZ=bool(os.environ.get('HIZLI'))
A=lambda *a:np.array(a,float)
def yum(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def kar(a,b,t): t=np.asarray(t);t=t[:,None] if t.ndim==1 else t;return np.asarray(a)*(1-t)+np.asarray(b)*t
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def bir(v): return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
@njit(inline='always')
def _h(i,j,k,s):
    h=(i*374761393+j*668265263+k*1274126177+s*1103515245)&0xffffffff;h=((h^(h>>13))*1274126177)&0xffffffff;h=((h^(h>>16))*2246822519)&0xffffffff;return h^(h>>13)
@njit(inline='always')
def _g(h,x,y,z):
    h&=15;u=x if h<8 else y;v=y if h<4 else (x if h==12 or h==14 else z);return (u if h&1==0 else -u)+(v if h&2==0 else -v)
@njit(inline='always')
def _gn(x,y,z,s):
    i=int(math.floor(x));j=int(math.floor(y));k=int(math.floor(z));x-=i;y-=j;z-=k;u=x*x*x*(x*(x*6-15)+10);v=y*y*y*(y*(y*6-15)+10);w=z*z*z*(z*(z*6-15)+10);r=0.
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): r+=(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)*_g(_h(i+a,j+b,k+c,s),x-a,y-b,z-c)
    return r
@njit(parallel=True,cache=True)
def _fbm(P,fx,fy,fz,o,s,g,rid):
    R=np.empty(len(P))
    for n in prange(len(P)):
        x=P[n,0]*fx;y=P[n,1]*fy;z=P[n,2]*fz;a=1.;t=0.;q=0.;w=1.
        for k in range(o):
            v=_gn(x,y,z,s+k)
            if rid: v=1-abs(v)*1.6;v=v*v*w;w=min(1.,max(0.,v*1.6))
            t+=v*a;q+=a;a*=g;x=x*2.03+17.1;y=y*2.03-9.7;z=z*2.03+4.3
        R[n]=t/q
    return R
def gur(P,f=1.,o=4,s=0,g=.5,rid=False): f=np.broadcast_to(np.asarray(f,float),(3,));return _fbm(np.ascontiguousarray(P,np.float64),f[0],f[1],f[2],o,s*31+7,g,rid)*(1. if rid else 1.5)
@njit(parallel=True,cache=True)
def _wor(P,fx,fy,fz,s,jit):
    o=np.empty((len(P),6))
    for n in prange(len(P)):
        x=P[n,0]*fx;y=P[n,1]*fy;z=P[n,2]*fz;a=int(math.floor(x));b=int(math.floor(y));c=int(math.floor(z));f1=f2=99.;kk=0.;cx=cy=cz=0.
        for i in range(-1,2):
            for j in range(-1,2):
                for k in range(-1,2):
                    h=_h(a+i,b+j,c+k,s);u=(h&1023)/1023.;v=((h>>10)&1023)/1023.;h2=_h(a+i,b+j,c+k,s+91);w=(h2&1023)/1023.;e=.5-jit*.5;qx=a+i+e+jit*u;qy=b+j+e+jit*v;qz=c+k+e+jit*w;d=(qx-x)**2+(qy-y)**2+(qz-z)**2
                    if d<f1: f2=f1;f1=d;kk=((h2>>10)&1023)/1023.;cx=qx;cy=qy;cz=qz
                    elif d<f2: f2=d
        o[n,0]=math.sqrt(f1);o[n,1]=math.sqrt(f2);o[n,2]=kk;o[n,3]=cx/fx;o[n,4]=cy/fy;o[n,5]=cz/fz
    return o
def wor(P,f=1.,s=0,jit=.9): f=np.broadcast_to(np.asarray(f,float),(3,));return _wor(np.ascontiguousarray(P,np.float64),f[0],f[1],f[2],s*17+3,jit)
# ---- ağlar
def ico(n):
    m=trimesh.creation.icosphere(subdivisions=n);return np.array(m.vertices,float),np.array(m.faces,np.int64)
def sdfag(f,lo,hi,h,blok=2000000):
    from skimage.measure import marching_cubes as mc
    lo=np.asarray(lo,float);hi=np.asarray(hi,float);h=h*(1.7 if HIZ else 1);n=np.ceil((hi-lo)/h).astype(int)+1;X=[lo[i]+np.arange(n[i])*h for i in range(3)];V=np.empty(n,np.float32);yz=np.stack(np.meshgrid(X[1],X[2],indexing='ij'),-1).reshape(-1,2);k=max(1,blok//len(yz))
    for a in range(0,n[0],k):
        x=X[0][a:a+k];P=np.empty((len(x)*len(yz),3));P[:,0]=np.repeat(x,len(yz));P[:,1:]=np.tile(yz,(len(x),1));V[a:a+k]=f(P).reshape(len(x),n[1],n[2])
    V=np.pad(V,1,constant_values=float(h));v,q,_,_=mc(V,0.);return v*h+lo-h,q[:,::-1].astype(np.int64)
def enbuyuk(v,f,az=.02):
    """kopuk küçük parçaları atar"""
    m=trimesh.Trimesh(v,f,process=False);L=trimesh.graph.connected_components(m.face_adjacency,nodes=np.arange(len(f)));B=max(len(x) for x in L);k=np.concatenate([x for x in L if len(x)>=B*az]);return kirp(v,f[k])
def kirp(v,f): u,i=np.unique(f,return_inverse=True);return v[u],i.reshape(-1,3)
def vn(v,f):
    a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]];n=np.cross(b-a,c-a);o=np.zeros_like(v)
    for i in range(3):
        for k in range(3): o[:,k]+=np.bincount(f[:,i],n[:,k],len(v))
    return bir(o)
def azalt(v,f,n,ag=7):
    if len(f)<=n: return v,f
    a,b=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_reduction=1-n/len(f),agg=ag);return kirp(np.asarray(a,float),np.asarray(b,np.int64))
def birles(L):
    """[(v,f,kimlik)] → v,f,yüz kimliği"""
    V=[];F=[];I=[];n=0
    for v,f,i in L: V.append(v);F.append(f+n);I.append(np.full(len(f),i));n+=len(v)
    return np.vstack(V),np.vstack(F),np.concatenate(I)
def don(v,ax,a):
    ax=bir(np.asarray(ax,float));c,s=math.cos(a),math.sin(a);return v*c+np.cross(ax,v)*s+ax*(v@ax)[:,None]*(1-c)
def hiza(v,y):
    """+y eksenini verilen yöne çevirir"""
    y=bir(np.asarray(y,float));ax=np.cross([0,1,0],y);s=np.linalg.norm(ax);return v*([1,1,1] if y[1]>0 else [1,-1,-1]) if s<1e-6 else don(v,ax,math.atan2(s,y[1]))
def boru(P,R,n=12,kapak=True):
    """orta çizgi + yarıçap → ağ (uçları kapalı)"""
    P=np.asarray(P,float);R=np.broadcast_to(np.asarray(R,float),(len(P),));T=bir(np.gradient(P,axis=0));U=np.cross(T[0],[0,0,1] if abs(T[0][2])<.9 else [1,0,0]);V=[];a=np.arange(n)/n*2*PI
    for i in range(len(P)): U=U-T[i]*(U@T[i]);U/=np.linalg.norm(U)+1e-12;W=np.cross(T[i],U);V.append(P[i]+R[i]*(np.cos(a)[:,None]*U+np.sin(a)[:,None]*W))
    V=np.vstack(V);F=[]
    for i in range(len(P)-1):
        for k in range(n): a,b=i*n+k,i*n+(k+1)%n;F+=[(a,b,b+n),(a,b+n,a+n)]
    if kapak:
        m=len(V);V=np.vstack([V,P[0],P[-1]]);e=(len(P)-1)*n
        for k in range(n): F+=[(m,(k+1)%n,k),(m+1,e+k,e+(k+1)%n)]
    return V,np.array(F,np.int64)
def cr(P,n=8):
    from scipy.interpolate import CubicSpline;P=np.asarray(P,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(t,P)(np.linspace(0,t[-1],(len(P)-1)*n+1))
# ---- pişirme
@njit(cache=True)
def _ras(T,V,N,k,pay):
    """T: n×3×2 piksel uv; çıktı konum, normal, üçgen"""
    P=np.zeros((k,k,3));Q=np.zeros((k,k,3));I=np.full((k,k),-1,np.int32);E=np.full((k,k),1e9)
    for t in range(len(T)):
        x0,y0,x1,y1,x2,y2=T[t,0,0],T[t,0,1],T[t,1,0],T[t,1,1],T[t,2,0],T[t,2,1];d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(d)<1e-12: continue
        for j in range(max(0,int(min(y0,y1,y2)-pay)),min(k-1,int(max(y0,y1,y2)+pay))+1):
            for i in range(max(0,int(min(x0,x1,x2)-pay)),min(k-1,int(max(x0,x1,x2)+pay))+1):
                x=i+.5;y=j+.5;b=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d;c=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d;a=1-b-c;m=min(a,b,c);e=0.
                if m<0:
                    A_=max(0.,a);B_=max(0.,b);C_=max(0.,c);s=A_+B_+C_;a=A_/s;b=B_/s;c=C_/s;e=math.hypot(a*x0+b*x1+c*x2-x,a*y0+b*y1+c*y2-y)
                    if e>pay: continue
                if e<E[j,i]:
                    E[j,i]=e;I[j,i]=t
                    for q in range(3): P[j,i,q]=a*V[t,0,q]+b*V[t,1,q]+c*V[t,2,q];Q[j,i,q]=a*N[t,0,q]+b*N[t,1,q]+c*N[t,2,q]
    return P,Q,I
def uvac(v,f,k,pay=3):
    o=xatlas.ChartOptions();o.max_iterations=2;o.normal_deviation_weight=1.5;p=xatlas.PackOptions();p.padding=pay;p.resolution=k;p.bilinear=True;p.create_image=False
    at=xatlas.Atlas();at.add_mesh(v.astype(np.float32),f.astype(np.uint32),vn(v,f).astype(np.float32));at.generate(o,p);m,i,uv=at[0];return v[m],i.astype(np.int64),np.asarray(uv,float),vn(v,f)[m]
def srgb(c): c=np.clip(c,0,1);return np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
def lin(h): h=h.lstrip('#');c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
R0=np.random.default_rng(1)
def isin(ri,O,D): return ri.intersects_any(O,D)
def aohes(ri,P,N,uz,n=32):
    """kosinüs dağılımlı örtülme; uzak çarpma az sayılır"""
    a=np.zeros(len(P));T=bir(np.cross(N,np.where(np.abs(N[:,:1])<.8,[[1.,0,0]],[[0,1.,0]])));B=np.cross(N,T);ro=R0.random(len(P))*2*PI;r0=R0.random(len(P))
    for i in range(n):
        u=(i+r0)/n;u=(u*1.)%1;t=ro+i*2.39996;s=np.sqrt(u);D=T*(np.cos(t)*s)[:,None]+B*(np.sin(t)*s)[:,None]+N*np.sqrt(1-u)[:,None];O=P+N*uz*.0025
        L,ir,_=ri.intersects_location(O,D,multiple_hits=False);d=np.full(len(P),9e9);d[ir]=np.linalg.norm(L-O[ir],axis=1);a+=np.clip(1-d/uz,0,1)**.6*(d<uz)
    return 1-a/n
def pisir(ad,hi,lo,renk,boy=2048,kafes=None,ao=None,uv=None,isik=0.,ek=None,cift=False,taban=None):
    """hi/lo: (v,f[,kimlik]). renk(P,N,kim) → dict c (doğrusal), r, h (kabartma yüksekliği, metre; fonksiyon 'hf' olarak), e (ışıma, doğrusal)"""
    t0=time.time();k=boy//2 if HIZ else boy;hv,hf=hi[0],hi[1];hk=hi[2] if len(hi)>2 else np.zeros(len(hf),int);hn=vn(hv,hf);B=np.ptp(hv,axis=0).max()
    if uv is None: v,f,UV,n=uvac(lo[0],lo[1],k)
    elif isinstance(uv,str): v,f=lo[0],lo[1];n=vn(v,f);a=v[:,[0,2]];mn=a.min(0);UV=(a-mn)/np.ptp(a,axis=0).max()*.996+.002
    else: v,f=lo[0],lo[1];UV=uv;n=vn(v,f)
    T=np.stack([UV[f][...,0]*k,UV[f][...,1]*k],-1);P,N,I=_ras(T,v[f],n[f],k,2.5);M=I>=0;P=P[M];N=bir(N[M]);I=I[M];kf=kafes or B*.02
    # ince ağa izdüşüm: dışarıdan içeri
    m=trimesh.Trimesh(hv,hf,process=False);ri=RI(m);sc=np.zeros(len(P),bool);H=P.copy();Nh=N.copy();kim=np.zeros(len(P),int)
    L,ir,it=ri.intersects_location(P+N*kf,-N,multiple_hits=False);d=np.linalg.norm(L-P[ir],axis=1);g=d<kf*2.2;L,ir,it=L[g],ir[g],it[g]
    a,b,c=(hv[hf[it,i]] for i in range(3));ba=trimesh.triangles.points_to_barycentric(np.stack([a,b,c],1),L);ba=np.clip(ba,0,1);ba/=ba.sum(1,keepdims=True);nn=bir((hn[hf[it]]*ba[...,None]).sum(1));H[ir]=L;Nh[ir]=nn;kim[ir]=hk[it];sc[ir]=1
    if (~sc).any():
        from scipy.spatial import cKDTree as KD;q=KD(hv).query(P[~sc])[1];H[~sc]=hv[q];Nh[~sc]=hn[q];vk=np.zeros(len(hv),int);vk[hf.ravel()]=np.repeat(hk,3);kim[~sc]=vk[q]
    tx=math.sqrt(float(np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1).sum()/2)/max(1,M.sum()))   # doku pikselinin metresi
    q=renk(H,Nh,kim)
    Nb=Nh
    if 'hf' in q:
        e=tx*.9;h0=[]
        for s in((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)): h0.append(q['hf'](H+np.array(s)*e*.577,kim)*np.array(s,float)[:,None])
        G=sum(h.T for h in h0)*.75/(e*.577)/3;G=G-Nh*(G*Nh).sum(1,keepdims=True);gl=np.linalg.norm(G,axis=1,keepdims=True);G*=np.minimum(1,1.8/(gl+1e-9));Nb=bir(Nh-G)
    AO=1.
    if ao!=0:
        uzk=ao or B*.22;im=np.zeros((k,k));idx=np.zeros((k,k),bool);idx[::2,::2]=1;s=idx[M];val=aohes(ri,H[s],Nh[s],uzk,12 if HIZ else 40);im=np.zeros((k,k),np.float32);w=np.zeros((k,k),np.float32);yy,xx=np.nonzero(M&idx);im[yy,xx]=val;w[yy,xx]=1;im=cv2.GaussianBlur(im,(5,5),1.1);w=cv2.GaussianBlur(w,(5,5),1.1);AO=np.where(w>1e-4,im/np.maximum(w,1e-4),1)[M]
    c=np.asarray(q['c'],float)
    if 'ao' in q: c,q2=q['ao'](c,AO,H,Nb);q.update(q2)
    # teğet uzayı
    p0,p1,p2=v[f[I,0]],v[f[I,1]],v[f[I,2]];u0,u1,u2=UV[f[I,0]],UV[f[I,1]],UV[f[I,2]];a,b=p1-p0,p2-p0;du=u1-u0;dv=u2-u0;dt=du[:,0]*dv[:,1]-dv[:,0]*du[:,1];dt=np.where(np.abs(dt)<1e-14,1e-14,dt);Ta=(a*dv[:,1:]-b*du[:,1:])/dt[:,None];Bi=(b*du[:,:1]-a*dv[:,:1])/dt[:,None];Ta=bir(Ta-N*(Ta*N).sum(1,keepdims=True));Bb=np.cross(N,Ta);Bb*=np.sign((Bb*Bi).sum(1))[:,None]
    tn=np.stack([(Nb*Ta).sum(1),(Nb*Bb).sum(1),np.maximum(.06,(Nb*N).sum(1))],1);tn=bir(tn)
    def doldur(x,nk):
        o=np.zeros((k,k,nk),np.float32);o[M]=x if np.ndim(x)>1 else np.asarray(x)[:,None] if nk==1 else x;m_=(~M).astype(np.uint8);_,lb=cv2.distanceTransformWithLabels(m_,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yy,xx=np.nonzero(m_==0);la=lb[yy,xx];mp=np.zeros((lb.max()+1,nk),np.float32);mp[la]=o[yy,xx];return mp[lb]
    D=dict(v=v,f=f,uv=UV,n=n,c=doldur(srgb(c),3),n_=doldur(tn*.5+.5,3),orm=doldur(np.stack([AO*np.ones(len(c)),np.clip(q['r']*np.ones(len(c)),.03,1),np.zeros(len(c))+q.get('m',0.)],1),3),cift=cift,ad=ad)
    if 'e' in q:
        e=np.asarray(q['e'],float);g=max(1.,float(np.percentile(e.max(1),99.9)));D['e']=doldur(srgb(e/g),3);D['eg']=g
    if 'a' in q: D['a']=doldur(q['a'],1)[...,0]
    print(f"  {ad}: yüksek {len(hf)} düşük {len(f)} {k}px isabet %{100*sc.mean():.1f} texel {tx:.4g} {time.time()-t0:.0f}s",flush=True);return D
# ---- GLB
def _img(x,ty,q=92):
    x=np.clip(x*255+.5,0,255).astype(np.uint8);x=x[...,::-1] if x.shape[-1]==3 else np.concatenate([x[...,2::-1],x[...,3:]],-1) if x.shape[-1]==4 else x;return cv2.imencode('.'+ty,x,[cv2.IMWRITE_JPEG_QUALITY,q] if ty=='jpg' else [])[1].tobytes()
def glb(yol,L,bilgi=None):
    """L: [dict(pisir çıktısı) + isteğe bağlı 'yer' (konum), 'ad']"""
    bl=bytearray();bv=[];ac=[];im=[];tx=[];mt=[];me=[];no=[]
    def buf(b,t=None):
        while len(bl)%4: bl.append(0)
        o=len(bl);bl.extend(b);d=dict(buffer=0,byteOffset=o,byteLength=len(b));d.update(dict(target=t) if t else {});bv.append(d);return len(bv)-1
    def acc(x,ct,tp,t,mm=False):
        d=dict(bufferView=buf(x.tobytes(),t),componentType=ct,count=len(x),type=tp);d.update(dict(min=x.min(0).tolist(),max=x.max(0).tolist()) if mm else {});ac.append(d);return len(ac)-1
    def dok(x,ty='jpg',q=92): im.append(dict(bufferView=buf(_img(x,ty,q)),mimeType='image/'+('jpeg' if ty=='jpg' else 'png')));tx.append(dict(source=len(im)-1,sampler=0));return dict(index=len(tx)-1)
    ort={}
    for D in L:
        key=id(D.get('ortak',D))
        if key not in ort:
            E=D.get('ortak',D);al='a' in E;t=dok(np.concatenate([E['c'],E['a'][...,None]],-1),'png') if al else dok(E['c']);o=dok(E['orm'],q=88);m=dict(name=E['ad'],pbrMetallicRoughness=dict(baseColorTexture=t,metallicRoughnessTexture=o,metallicFactor=1.,roughnessFactor=1.),normalTexture=dok(E['n_'],q=94),occlusionTexture=o)
            if al: m.update(dict(alphaMode='BLEND') if E.get('karis') else dict(alphaMode='MASK',alphaCutoff=.5))
            if E.get('cift'): m['doubleSided']=True
            if 'e' in E: m['emissiveTexture']=dok(E['e'],q=94);m['emissiveFactor']=[1,1,1];m['extensions']=dict(KHR_materials_emissive_strength=dict(emissiveStrength=E['eg']))
            mt.append(m);ort[key]=len(mt)-1
        i=D['f'].astype(np.uint32).ravel();pr=dict(attributes=dict(POSITION=acc(D['v'].astype(np.float32),5126,'VEC3',34962,True),NORMAL=acc(D['n'].astype(np.float32),5126,'VEC3',34962),TEXCOORD_0=acc(D['uv'].astype(np.float32),5126,'VEC2',34962),**(dict(COLOR_0=acc(np.c_[D['vc'],np.ones(len(D['vc']))].astype(np.float32),5126,'VEC4',34962)) if 'vc' in D else {})),indices=acc(i,5125,'SCALAR',34963),material=ort[key]);me.append(dict(name=D['ad'],primitives=[pr]));n=dict(name=D['ad'],mesh=len(me)-1);n.update(dict(translation=list(map(float,D['yer']))) if 'yer' in D else {});no.append(n)
    while len(bl)%4: bl.append(0)
    j=dict(asset=dict(version='2.0',generator='Model Üretme',extras=bilgi or {}),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=mt,textures=tx,images=im,samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)],accessors=ac,bufferViews=bv,buffers=[dict(byteLength=len(bl))])
    if any('e' in D for D in L): j['extensionsUsed']=['KHR_materials_emissive_strength']
    s=json.dumps(j,ensure_ascii=False).encode();s+=b' '*(-len(s)%4);open(yol,'wb').write(struct.pack('<III',0x46546C67,2,28+len(s)+len(bl))+struct.pack('<II',len(s),0x4E4F534A)+s+struct.pack('<II',len(bl),0x004E4942)+bl);print('  yazıldı',os.path.basename(yol),f'{os.path.getsize(yol)/1e6:.1f} MB',sum(len(D['f']) for D in L),'üçgen',flush=True)
# kor rengi: sıcaklık (0..1) → doğrusal ışıma
def kor(t):
    t=np.clip(t,0,1);return np.stack([yum(.05,.45,t)*(.25+2.6*t**1.5),yum(.28,.95,t)*1.45*t**2.0,yum(.62,1.1,t)*.95*t**4],1)
# ---- dönemli (uç uca eklenen) gürültüler: per = (px,py,pz) metre, 0 = dönemsiz; f*per tam sayı olmalı
@njit(inline='always')
def _m(i,p): return i%p if p>0 else i
@njit(inline='always')
def _gnp(x,y,z,s,a_,b_,c_):
    i=int(math.floor(x));j=int(math.floor(y));k=int(math.floor(z));x-=i;y-=j;z-=k;u=x*x*x*(x*(x*6-15)+10);v=y*y*y*(y*(y*6-15)+10);w=z*z*z*(z*(z*6-15)+10);r=0.
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): r+=(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)*_g(_h(_m(i+a,a_),_m(j+b,b_),_m(k+c,c_),s),x-a,y-b,z-c)
    return r
@njit(parallel=True,cache=True)
def _fbmp(P,fx,fy,fz,o,s,g,rid,a_,b_,c_):
    R=np.empty(len(P))
    for n in prange(len(P)):
        x=P[n,0]*fx;y=P[n,1]*fy;z=P[n,2]*fz;a=1.;t=0.;q=0.;w=1.;pa,pb,pc=a_,b_,c_
        for k in range(o):
            v=_gnp(x,y,z,s+k,pa,pb,pc)
            if rid: v=1-abs(v)*1.6;v=v*v*w;w=min(1.,max(0.,v*1.6))
            t+=v*a;q+=a;a*=g;x*=2;y*=2;z*=2;pa*=2;pb*=2;pc*=2
        R[n]=t/q
    return R
def _pr(f,per): r=[int(round(a*b)) for a,b in zip(f,per)];return [r[i]/per[i] if per[i] else f[i] for i in range(3)],r
def gurp(P,f,per,o=4,s=0,g=.5,rid=False): f,r=_pr(np.broadcast_to(np.asarray(f,float),(3,)),per);return _fbmp(np.ascontiguousarray(P,np.float64),f[0],f[1],f[2],o,s*31+7,g,rid,*r)*(1. if rid else 1.5)
@njit(parallel=True,cache=True)
def _worp(P,fx,fy,fz,s,jit,pa,pb,pc):
    o=np.empty((len(P),3))
    for n in prange(len(P)):
        x=P[n,0]*fx;y=P[n,1]*fy;z=P[n,2]*fz;a=int(math.floor(x));b=int(math.floor(y));c=int(math.floor(z));f1=f2=99.;kk=0.;e=.5-jit*.5
        for i in range(-1,2):
            for j in range(-1,2):
                for k in range(-1,2):
                    A_,B_,C_=_m(a+i,pa),_m(b+j,pb),_m(c+k,pc);h=_h(A_,B_,C_,s);h2=_h(A_,B_,C_,s+91);d=(a+i+e+jit*(h&1023)/1023.-x)**2+(b+j+e+jit*((h>>10)&1023)/1023.-y)**2+(c+k+e+jit*(h2&1023)/1023.-z)**2
                    if d<f1: f2=f1;f1=d;kk=((h2>>10)&1023)/1023.
                    elif d<f2: f2=d
        o[n,0]=math.sqrt(f1);o[n,1]=math.sqrt(f2);o[n,2]=kk
    return o
def worp(P,f,per,s=0,jit=.9): f,r=_pr(np.broadcast_to(np.asarray(f,float),(3,)),per);return _worp(np.ascontiguousarray(P,np.float64),f[0],f[1],f[2],s*17+3,jit,*r)
def bukum(P,f,g,s=0,per=None): return P+g*np.stack([(gurp(P,f,per,3,s+i) if per else gur(P,f,3,s+i)) for i in range(3)],1)
def sm(ad,f,lo,hi,h,n,renk,boy=2048,ao=None,az=.02,kes=None,ag=7,kafes=None,tek=True):
    """SDF'den model. kes(v) → tutulacak köşeler (açık uçlar, alt yüz)"""
    v,q=sdfag(f,lo,hi,h)
    if tek: v,q=enbuyuk(v,q,az)
    lv,lq=azalt(v,q,n,ag)
    if kes is not None: k=kes(lv);lv,lq=kirp(lv,lq[k[lq].any(1)]);k=kes(v);v,q=kirp(v,q[k[q].any(1)])
    B=np.ptp(v,axis=0).max();return pisir(ad,(v,q),(lv,lq),renk,boy,kafes or B*.03,ao or B*.25)
def karo(ad,bil,*D): glb(CIK+ad+'.glb',list(D),bil)
aok=lambda a=.42:(lambda c,AO,H,N:(c*(a+(1-a)*AO)[:,None],{}))
