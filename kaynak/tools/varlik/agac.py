# Milyonlarca üçgenli taranmış ağacı dal kartlarına pişirir: yapraklar kümelenir, her küme iki dik düzleme doku olarak çizilir
import requests,json,os,sys,io,numpy as np
from numba import njit
from PIL import Image
H={'User-Agent':'model-uretme/1.0 (github.com/azataslan065-png/model-uretme)'};O='/tmp/ag';os.makedirs(O,exist_ok=True)
S=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/secim.json'))['agac']
def g(u):
    for i in range(4):
        try:
            r=requests.get(u,headers=H,timeout=180);r.raise_for_status();return r.content
        except Exception as e: h=e
    raise h
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def acc(j,B,i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t=CT[a['componentType']];n=NC[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0);s=v.get('byteStride',0);z=np.dtype(t).itemsize*n
    if s and s!=z: r=np.lib.stride_tricks.as_strided(np.frombuffer(B[v['buffer']],np.uint8,offset=o),(a['count'],z),(s,1)).copy().reshape(-1).view(t)
    else: r=np.frombuffer(B[v['buffer']],t,a['count']*n,o)
    return r.reshape(-1,n) if n>1 else r
@njit(cache=True)
def ciz(P,UV,T,tex,W,x0,y0,s,zb,im,al,ao,seed):
    np.random.seed(seed);h,w=tex.shape[:2]
    for t in range(T.shape[0]):
        a,b,c=T[t,0],T[t,1],T[t,2]
        ax,ay=(P[a,0]-x0)*s,(P[a,1]-y0)*s;bx,by=(P[b,0]-x0)*s,(P[b,1]-y0)*s;cx,cy=(P[c,0]-x0)*s,(P[c,1]-y0)*s
        ar=abs((bx-ax)*(cy-ay)-(cx-ax)*(by-ay))*.5;n=int(ar*2.6)+1
        if n>4000:n=4000
        for k in range(n):
            r1,r2=np.random.random(),np.random.random()
            if r1+r2>1:r1,r2=1-r1,1-r2
            q=1-r1-r2;X=int(ax*q+bx*r1+cx*r2);Y=int(ay*q+by*r1+cy*r2)
            if X<0 or Y<0 or X>=W or Y>=W:continue
            u=UV[a,0]*q+UV[b,0]*r1+UV[c,0]*r2;v=UV[a,1]*q+UV[b,1]*r1+UV[c,1]*r2;i=int((v-np.floor(v))*h)%h;j=int((u-np.floor(u))*w)%w
            if tex[i,j,3]<110:continue
            z=P[a,2]*q+P[b,2]*r1+P[c,2]*r2
            if z>zb[Y,X]:
                zb[Y,X]=z;f=ao[a];al[Y,X]=255
                for m in range(3):im[Y,X,m]=tex[i,j,m]*f
def kume(p,K,it=14):
    r=np.random.default_rng(3);s=p[r.choice(len(p),min(24000,len(p)),False)];c=[s[r.integers(len(s))]]
    d=((s-c[0])**2).sum(1)
    for _ in range(K-1): q=s[r.choice(len(s),p=d/d.sum())];c.append(q);d=np.minimum(d,((s-q)**2).sum(1))
    c=np.array(c)
    ata=lambda x:np.concatenate([((y[:,None]-c[None])**2).sum(2).argmin(1) for y in np.array_split(x,max(1,len(x)//20000))])
    for _ in range(it):
        a=ata(s)
        for k in range(K):
            m=a==k
            if m.any():c[k]=s[m].mean(0)
    return ata(p),c
def agac(x):
    F=json.loads(g('https://api.polyhaven.com/files/'+x['i']))['gltf']['1k']['gltf'];j=json.loads(g(F['url']));R={k:g(v['url']) for k,v in F['include'].items()};B=[R[b['uri']] for b in j['buffers']]
    def tex(m):
        t=j['materials'][m]['pbrMetallicRoughness'].get('baseColorTexture')
        if t is None:return np.full((4,4,4),120,np.uint8)
        return np.array(Image.open(io.BytesIO(R[j['images'][j['textures'][t['index']]['source']]['uri']])).convert('RGBA'))
    TX={};nd=next(n for n in j['nodes'] if 'mesh' in n and x['dug'] in n['name']);tr=np.array(nd.get('translation',[0,0,0]),np.float32)
    PP,UU,TT,MM=[],[],[],[];o=0
    for p in j['meshes'][nd['mesh']]['primitives']:
        ad=j['materials'][p['material']]['name']
        if not x.get('ot') and ('trunk' in ad or ad==x['i']) or x.get('daldis') and 'branches' in ad:continue
        P=acc(j,B,p['attributes']['POSITION']).astype(np.float32);U=acc(j,B,p['attributes']['TEXCOORD_0']).astype(np.float32);T=acc(j,B,p['indices']).reshape(-1,3).astype(np.int64)
        TX[p['material']]=tex(p['material']);PP.append(P);UU.append(U);TT.append(T);MM.append(np.full(len(T),p['material']))
    n=np.cumsum([0]+[len(p) for p in PP]);P=np.concatenate(PP);U=np.concatenate(UU);T=np.concatenate([t+n[i] for i,t in enumerate(TT)]);M=np.concatenate(MM);print(x['ad'],len(T),flush=True)
    kok=np.array([np.median(P[:,0]),0,np.median(P[:,2])],np.float32);C=P[T].mean(1)
    # iç kısım koyu: taç merkezinden göreli uzaklık
    y0,y1=np.percentile(P[:,1],[1,99]);bn=np.clip(((P[:,1]-y0)/(y1-y0)*20).astype(int),0,19);rd=np.hypot(P[:,0]-kok[0],P[:,2]-kok[2]);mr=np.array([np.percentile(rd[bn==b],97) if (bn==b).any() else 1 for b in range(20)])+.05
    ao=np.clip((.8 if x.get('ot') else .58)+.5*(rd/mr[bn])**1.1,.5,1.1).astype(np.float32)
    K=x.get('k',72);w=C*np.array([1,x.get('dy',1.6),1]);a,_=kume(w,K);N=2*K;kn=int(np.ceil(np.sqrt(N)));A=512 if x.get('ot') else 2048;h=A//kn;ss=2;at=np.zeros((A,A,4),np.uint8);Q=[]
    for k in range(K):
        m=a==k
        if m.sum()<4:continue
        t=T[m];mt=M[m];c=C[m];o=np.median(c,0);d=c-o;e,v=np.linalg.eigh(np.cov(d.T)+np.eye(3)*1e-9);v=v[:,::-1]
        for yz in range(2):
            ex=v[:,0];ey=v[:,1] if yz==0 else v[:,2];ez=np.cross(ex,ey);X=(P[t].reshape(-1,3)-o)@np.stack([ex,ey,ez]).T
            lo=np.percentile(X[:,:2],.6,0);hi=np.percentile(X[:,:2],99.4,0);bo=max((hi-lo).max(),.05);mid=(lo+hi)/2;W=(h-4)*ss;im=np.zeros((W,W,3),np.uint8);al=np.zeros((W,W),np.uint8);zb=np.full((W,W),-1e9,np.float32)
            for mi in np.unique(mt):
                q=t[mt==mi];ix=q.reshape(-1);Y=((P[ix]-o)@np.stack([ex,ey,ez]).T).astype(np.float32);ciz(Y,U[ix],np.arange(len(ix)).reshape(-1,3),TX[mi],W,mid[0]-bo/2,mid[1]-bo/2,W/bo,zb,im,al,ao[ix],k)
            # renk kenarlardan dışa taşar, küçültülünce beyaz hale olmaz
            f=im.astype(np.float32);wt=(al>0).astype(np.float32)
            I=np.concatenate([f*wt[...,None],wt[...,None]*255],2).reshape(h-4,ss,h-4,ss,4).mean((1,3));wa=I[...,3:]/255;rgb=I[...,:3]/np.maximum(wa,1e-3);do=(wa[...,0]>0)
            for _ in range(8):
                z=np.zeros_like(rgb);cn=np.zeros(do.shape)
                for sy,sx in((0,1),(1,0),(0,-1),(-1,0)): z+=np.roll(rgb*do[...,None],(sy,sx),(0,1));cn+=np.roll(do,(sy,sx),(0,1))
                yn=(~do)&(cn>0);rgb[yn]=z[yn]/cn[yn][:,None];do|=yn
            rgb[~do]=rgb[do].mean(0) if do.any() else 60
            i=len(Q);cx,cy=(i%kn)*h+2,(i//kn)*h+2;at[cy:cy+h-4,cx:cx+h-4,:3]=np.clip(rgb,0,255);at[cy:cy+h-4,cx:cx+h-4,3]=np.clip(I[...,3]*1.5,0,255)
            cr=[o+ex*(mid[0]+sx*bo/2)+ey*(mid[1]+sy*bo/2) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];uv=[[(cx+(h-4)*u)/A,(cy+(h-4)*v)/A] for u,v in((0,0),(1,0),(1,1),(0,1))]
            nn=[]
            for q in cr: z=np.array([q[0]-kok[0],(q[1]-(y0+(y1-y0)*.35))*.55,q[2]-kok[2]]);nn.append((z/max(np.linalg.norm(z),1e-6)).tolist())
            Q.append(dict(p=[(q+tr).tolist() for q in cr],u=uv,n=nn))
    Image.fromarray(at).save(f"{O}/{x['ad']}.webp",quality=88,alpha_quality=90);json.dump(Q,open(f"{O}/{x['ad']}.json",'w'))
for x in S:
    try:agac(x)
    except Exception as e:
        import traceback;traceback.print_exc()
