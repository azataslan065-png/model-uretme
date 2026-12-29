# Hayvan takımı: SDF yoğurma → yüksek ağ → düşük ağ + normal pişirme → iskelet, ağırlık, hareketler (tek GLB). Ön −Y, z yukarı
from arac import *
from arac import _sil,_bom,ayir
import ur,json,struct
from skimage.measure import marching_cubes
from scipy.spatial.transform import Rotation as Ro
from scipy.interpolate import PchipInterpolator as Pc, CubicSpline as Cs
A=lambda *v:np.array(v,float)
def d_kon(P,a,b,r1,r2):   # yuvarlak koni
    ba=b-a;l2=ba@ba+1e-12;t=np.clip((P-a)@ba/l2,0,1);return np.linalg.norm(P-a-t[:,None]*ba,axis=1)-(r1+(r2-r1)*t)
def d_eli(P,c,r,rot=None):
    q=P-c;q=q@Ro.from_euler('xyz',rot,degrees=True).as_matrix() if rot is not None else q;k0=np.linalg.norm(q/r,axis=1);k1=np.linalg.norm(q/(np.array(r)**2),axis=1)+1e-9;return k0*(k0-1)/k1
class Yogur:
    def __init__(s): s.L=[]
    def kon(s,a,b,r1,r2,kemik,k=.01,ayna=False,op='+',bas=None):
        """bas: x ezme katsayısı (yassı)"""
        s.L.append(('kon',np.array(a,float),np.array(b,float),r1,r2,kemik,k,op,bas));
        if ayna: m=A(-1,1,1);s.L.append(('kon',a*m,b*m,r1,r2,kemik.replace('Sol','Sag'),k,op,bas))
    def eli(s,c,r,kemik,k=.01,rot=None,ayna=False,op='+'):
        s.L.append(('eli',np.array(c,float),np.array(r,float),rot,None,kemik,k,op,None))
        if ayna: s.L.append(('eli',c*A(-1,1,1),np.array(r,float),None if rot is None else (rot[0],-rot[1],-rot[2]),None,kemik.replace('Sol','Sag'),k,op,None))
    def bir(s,P,e):
        t,a,b,r1,r2,_,_,_,bas=e
        if bas is not None: P=P.copy();c=(a[0]+b[0])/2;P[:,0]=c+(P[:,0]-c)/bas
        return (d_kon(P,a,b,r1,r2)*(min(1,bas) if bas else 1)) if t=='kon' else d_eli(P,a,b,r1)
    def __call__(s,P):
        d=np.full(len(P),1e3)
        for e in s.L:
            q=s.bir(P,e);k=e[6]
            if e[7]=='+': h=np.clip(.5+.5*(d-q)/k,0,1) if k>0 else (q<d)*1.;d=d*(1-h)+q*h-k*h*(1-h)
            else: h=np.clip(.5-.5*(d+q)/k,0,1) if k>0 else (-q>d)*1.;d=d*(1-h)-q*h+k*h*(1-h)
        return d
    def ag(s,lo,hi,h,puruz=None):
        n=np.ceil((np.array(hi)-lo)/h).astype(int)+1;X,Y,Z=[lo[i]+np.arange(n[i])*h for i in range(3)];D=np.empty(n,np.float32);YZ=np.stack(np.meshgrid(Y,Z,indexing='ij'),-1).reshape(-1,2)
        for i,x in enumerate(X):
            P=np.c_[np.full(len(YZ),x),YZ];d=s(P)
            if puruz is not None: m=np.abs(d)<h*6;d[m]+=puruz(P[m])
            D[i]=d.reshape(n[1],n[2])
        v,f,_,_=marching_cubes(D,0,spacing=(h,h,h));return v+lo,f
    def agirlik(s,P,kemikler,tau):
        W=np.zeros((len(P),len(kemikler)));ix={k:i for i,k in enumerate(kemikler)};B=np.full(W.shape,9.)
        for e in s.L:
            if e[7]!='+': continue
            for kk in(e[5].split('+')): B[:,ix[kk]]=np.minimum(B[:,ix[kk]],s.bir(P,e))
        m=B.min(1,keepdims=True);return np.exp(-(B-m)/tau)
def mesh(v,f,ad='a',duz=False):
    me=bpy.data.meshes.new(ad);me.from_pydata(v.tolist(),[],f.tolist());me.update();me.polygons.foreach_set('use_smooth',[not duz]*len(me.polygons));o=bpy.data.objects.new(ad,me);bpy.context.collection.objects.link(o);return o
def azalt(o,n):
    k=kop(o);m=k.modifiers.new('d','DECIMATE');m.ratio=min(1,n/max(1,len(o.data.polygons)));m.use_collapse_triangulate=True;m.use_symmetry=False;uygula(k);bm=bmesh.new();bm.from_mesh(k.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6);e=[x for x in bm.edges if len(x.link_faces)==1];r=bmesh.ops.holes_fill(bm,edges=e,sides=0) if e else {'faces':[]};bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(k.data);bm.free();print('   kapanan delik kenarı',len(e));k.data.polygons.foreach_set('use_smooth',[True]*len(k.data.polygons));return k
class Iskelet:
    def __init__(s,K):
        """K: [(ad, üst, baş, uç)]"""
        s.ad=[k[0] for k in K];s.ust=[s.ad.index(k[1]) if k[1] else -1 for k in K];s.J=np.array([k[2] for k in K],float);s.U=np.array([k[3] for k in K],float);s.ix={a:i for i,a in enumerate(s.ad)}
def yuzeyden_v(o): c=np.zeros(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',c);return c.reshape(-1,3)
def aci3(u,v):
    """u→v en kısa dönme"""
    u=u/np.linalg.norm(u);v=v/np.linalg.norm(v);c=np.cross(u,v);s=np.linalg.norm(c);a=math.atan2(s,u@v);return Ro.from_rotvec(c/s*a) if s>1e-9 else Ro.identity()
def yaz(yol,ob,isk,Wf,klip,fps=30,bilgi=None):
    """ob: [mesh nesneleri (dokulu)], Wf(o)->(n,kemik) ağırlık; klip {ad:(D,H)} D[f,b] dünya döndürme farkı (Ro matris), H[f] kök konumu"""
    ky='/root/fab/tmp/_hv.glb';bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in ob];bpy.ops.export_scene.gltf(filepath=ky,export_format='GLB',use_selection=True,export_apply=True,export_yup=True,export_animations=False)
    b=open(ky,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);bn=bytearray(b[28+n:28+n+struct.unpack('<I',b[20+n:24+n])[0]])
    def ekle(a,tip,ct,hd=None,mm=False):
        a=np.ascontiguousarray(a);q=a.tobytes();
        while len(bn)%4: bn.append(0)
        j['bufferViews'].append(dict(buffer=0,byteOffset=len(bn),byteLength=len(q),**({'target':hd} if hd else {})));bn.extend(q);d=dict(bufferView=len(j['bufferViews'])-1,componentType=ct,count=len(a),type=tip)
        if mm: d['min']=np.atleast_1d(a.min(0)).tolist();d['max']=np.atleast_1d(a.max(0)).tolist()
        j['accessors'].append(d);return len(j['accessors'])-1
    C=np.array([[1,0,0],[0,0,1],[0,-1,0]],float)   # blender→gltf
    J=isk.J@C.T;nb_=len(isk.ad);n0=len(j['nodes']);kd=lambda k:[i for i in range(nb_) if isk.ust[i]==k]
    for i,a in enumerate(isk.ad):
        p=isk.ust[i];x=dict(name=a,translation=(J[i]-(J[p] if p>=0 else 0)).tolist(),rotation=[0,0,0,1]);c=kd(i)
        if c:x['children']=[n0+k for k in c]
        j['nodes'].append(x)
    ib=np.tile(np.eye(4),(nb_,1,1));ib[:,3,:3]=-J;j['skins']=[dict(name='iskelet',joints=[n0+i for i in range(nb_)],inverseBindMatrices=ekle(ib.astype('<f4').reshape(-1,16),'MAT4',5126),skeleton=n0)]
    ng=[i for i,x in enumerate(j['nodes'][:n0]) if 'mesh' in x]
    for i in ng:
        x=j['nodes'][i];o=next(o for o in ob if o.name==x['name']);x['skin']=0
        for p in j['meshes'][x['mesh']]['primitives']:
            a=j['accessors'][p['attributes']['POSITION']];bv=j['bufferViews'][a['bufferView']];s=bv.get('byteOffset',0)+a.get('byteOffset',0);V=np.frombuffer(bytes(bn[s:s+a['count']*12]),'<f4').reshape(-1,3)@C;W=Wf(o,V.astype(float));q=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,q,1);w/=w.sum(1,keepdims=True);w=np.where(w<.004,0,w);w/=w.sum(1,keepdims=True);q=np.where(w==0,0,q)
            p['attributes']['JOINTS_0']=ekle(q.astype('<u1'),'VEC4',5121,34962);p['attributes']['WEIGHTS_0']=ekle(w.astype('<f4'),'VEC4',5126,34962)
    ad=os.path.basename(yol)[:-4];j['nodes'].append(dict(name=ad,children=ng+[n0]));j['scenes'][0]['nodes']=[len(j['nodes'])-1];j['animations']=[]
    for a,(D,H) in klip.items():
        F=len(D);t=ekle((np.arange(F)/fps).astype('<f4'),'SCALAR',5126,None,True);sm=[];ch=[]
        for i in range(nb_):
            p=isk.ust[i];R=D[:,i] if p<0 else np.einsum('fba,fbc->fac',D[:,p],D[:,i]);R=C@R@C.T;q=Ro.from_matrix(R).as_quat()
            for f in range(1,F):
                if q[f]@q[f-1]<0:q[f]*=-1
            if p>=0 and np.abs(q-[0,0,0,1]).max()<1e-5: continue
            sm.append(dict(input=t,output=ekle(q.astype('<f4'),'VEC4',5126),interpolation='LINEAR'));ch.append(dict(sampler=len(sm)-1,target=dict(node=n0+i,path='rotation')))
        sm.append(dict(input=t,output=ekle((H@C.T).astype('<f4'),'VEC3',5126),interpolation='LINEAR'));ch.append(dict(sampler=len(sm)-1,target=dict(node=n0,path='translation')))
        j['animations'].append(dict(name=a,samplers=sm,channels=ch))
    while len(bn)%4: bn.append(0)
    j['buffers']=[dict(byteLength=len(bn))];s=json.dumps(j,separators=(',',':')).encode();s+=b' '*(-len(s)%4);os.makedirs(os.path.dirname(yol),exist_ok=True)
    open(yol,'wb').write(b'glTF'+struct.pack('<II',2,28+len(s)+len(bn))+struct.pack('<I',len(s))+b'JSON'+s+struct.pack('<I',len(bn))+b'BIN\0'+bytes(bn));print(f'  {ad}: {os.path.getsize(yol)/1e6:.1f} MB, kemik {nb_}, hareketler {list(klip)}')
def konum(isk,D,H):
    """ileri kinematik: eklem konumları (f,b,3)"""
    F=len(D);P=np.zeros((F,len(isk.ad),3))
    for i,p in enumerate(isk.ust): P[:,i]=H if p<0 else P[:,p]+np.einsum('fab,b->fa',D[:,p],isk.J[i]-isk.J[p])
    return P
def bicim(isk,V,W,D,H,f):
    P=konum(isk,D[f:f+1],H[f:f+1])[0];o=np.zeros_like(V)
    for i in range(len(isk.ad)):
        w=W[:,i:i+1]
        if w.max()>1e-4:o+=w*((V-isk.J[i])@D[f,i].T+P[i])
    return o
def kareler(ad,ob,isk,Wf,klip,cik,kam=((60,12),),n=6,boy=300,mercek=35,izle=True):
    """her hareketten n kare: gerçek dokulu render"""
    dunya=ur.dunya;ur.dunya(1.);ur.studyo();S=[]
    R=[(o,yuzeyden_v(o)) for o in ob];W={o.name:(lambda w:w/w.sum(1,keepdims=True))(Wf(o,v)) for o,v in R}
    for a,(D,H) in klip.items():
        for g in kam:
            L=[]
            for f in np.linspace(0,len(D)-1,n+1)[:n].astype(int) if np.allclose(D[0],D[-1],atol=1e-3) else np.linspace(0,len(D)-1,n).astype(int):
                mn=9
                for o,v in R: q=bicim(isk,v,W[o.name],D,H,f);o.data.vertices.foreach_set('co',q.astype(np.float32).ravel());o.data.update();mn=min(mn,q[:,2].min())
                bpy.context.view_layer.update();ur.kamera(g,mercek,ob);y='/root/fab/tmp/_hk.jpg';ur.ciz(y,boy,boy,10);im=cv2.imread(y);cv2.putText(im,f'{a} {f} z{mn*100:.1f}',(6,16),0,.45,(0,0,0),1,cv2.LINE_AA);L.append(im)
            S.append(np.hstack(L))
    for o,v in R: o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());o.data.update()
    for o in list(bpy.data.objects):
        if o.get('stüdyo') or o.type in('LIGHT','CAMERA'): bpy.data.objects.remove(o)
    cv2.imwrite(cik,np.vstack(S),[1,88])
