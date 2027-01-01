# Sert yüzey üretim takımı. Blender ekseni: Z yukarı, ön = -Y (GLB'de +Z). Ölçü: metre.
from fb import *
import numba as nb,cv2,time,shutil
PI=math.pi
MATS={}   # ad → özellik
def M(ad,tur,renk=(.5,.5,.5),**k): MATS[ad]=dict(tur=tur,renk=np.array(renk,float),**k);return ad
def onalti(h): 
    h=h.lstrip('#');c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def yeni():
    MATS.clear();return temiz()
def _mat(ad):
    m=bpy.data.materials.get(ad)
    if not m:
        m=bpy.data.materials.new(ad);m.use_nodes=True;m['id']=len(bpy.data.materials)
    return m
def _ob(bm,mat,ad='p',grup=None,aci=38,duz=False):
    me=bpy.data.meshes.new(ad);bm.normal_update();bm.to_mesh(me);bm.free();o=bpy.data.objects.new(ad,me);bpy.context.collection.objects.link(o)
    if len(me.materials)==0: me.materials.append(_mat(mat))
    me.polygons.foreach_set('use_smooth',[not duz]*len(me.polygons))
    if not duz: me.set_sharp_from_angle(angle=math.radians(aci))
    if grup: o['grup']=grup
    return o
def sec(o):
    bpy.ops.object.select_all(action='DESELECT')
    for x in (o if isinstance(o,(list,tuple)) else [o]): x.select_set(True)
    bpy.context.view_layer.objects.active=o[0] if isinstance(o,(list,tuple)) else o
def uygula(o):
    """değiştiricileri ve dönüşümü ağa işle"""
    d=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(d);m=bpy.data.meshes.new_from_object(e,depsgraph=d);m.transform(o.matrix_world);o.modifiers.clear();o.data=m
    if o.matrix_world.determinant()<0: m.flip_normals()
    o.matrix_world=Mt();return o
def koy(o,p=(0,0,0),rot=(0,0,0),s=None):
    o.location=p;o.rotation_euler=[math.radians(a) for a in rot]
    if s: o.scale=s if hasattr(s,'__len__') else (s,)*3
    bpy.context.view_layer.update();o.data.transform(o.matrix_world)
    if o.matrix_world.determinant()<0:o.data.flip_normals()
    o.matrix_world=Mt();return o
def tut(o,p,rot=(0,0,0)):
    """döndürme noktası p olan ayrı parça"""
    o.data.transform(Mt.Translation(-Vc(p)));o.location=p;return o
def pahla(bm,w,seg=1,aci=30,kenar=None):
    if w<=0: return
    e=kenar or [x for x in bm.edges if len(x.link_faces)==2 and x.calc_face_angle(0)>math.radians(aci)]
    bmesh.ops.bevel(bm,geom=e,offset=w,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
def kut(b,p=(0,0,0),mat='',pah=.004,rot=(0,0,0),seg=1,**k):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=b,verts=bm.verts);pahla(bm,min(pah,min(b)*.45),seg);return koy(_ob(bm,mat,**k),p,rot)
def sil(r,h,p=(0,0,0),mat='',n=16,eks='z',r2=None,pah=0,kapak=True,rot=(0,0,0),seg=1,**k):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=kapak,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
    if pah: pahla(bm,pah,seg,50)
    o=_ob(bm,mat,**k);R={'z':(0,0,0),'x':(0,90,0),'y':(90,0,0)}[eks];koy(o,(0,0,0),R);return koy(o,p,rot)
def kure(r,p=(0,0,0),mat='',n=16,s=(1,1,1),**k):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=max(4,n//2),radius=r);return koy(_ob(bm,mat,aci=80,**k),p,(0,0,0),s)
def egri(P,n=8,kapali=False):
    P=[np.array(p,float) for p in P];N=len(P);R=[]
    for i in range(N if kapali else N-1):
        a,b,c,d=(P[(i-1)%N],P[i],P[(i+1)%N],P[(i+2)%N]) if kapali else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N-1)])
        for t in np.arange(n)/n: R.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not kapali: R.append(P[-1])
    return np.array(R)
def cerceve(P,kapali=False,yukari=None):
    P=np.asarray(P,float);T=(np.roll(P,-1,0)-np.roll(P,1,0)) if kapali else np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12
    if yukari is not None and np.ndim(yukari)==2: N=np.asarray(yukari,float);N=N-T*(N*T).sum(1,keepdims=True);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;return T,N,np.cross(T,N)
    u=np.array(yukari if yukari is not None else (0,0,1.)) ;u=u if abs(T[0]@u)<.95 else np.array([1.,0,0]);N=[]
    for i in range(len(P)):
        if yukari is not None: u=np.array(yukari,float)
        u=u-T[i]*(T[i]@u)
        if np.linalg.norm(u)<1e-5:u=np.cross(T[i],[0,1,0])
        u=u/np.linalg.norm(u);N.append(u)
    N=np.array(N);return T,N,np.cross(T,N)
def boru(P,r,mat='',n=8,kapali=False,profil=None,kapak=True,yukari=None,aci=50,**k):
    """yol boyunca kesit; r sayı/dizi, profil [(yan,yukarı)]"""
    P=np.asarray(P,float);T,N,B=cerceve(P,kapali,yukari);r=np.broadcast_to(np.asarray(r,float),(len(P),));bm=bmesh.new()
    pr=np.array(profil) if profil is not None else np.array([(math.cos(a),math.sin(a)) for a in np.arange(n)/n*2*PI]);L=[]
    for i in range(len(P)): L.append([bm.verts.new(P[i]+(B[i]*x+N[i]*y)*(r[i] if profil is None else r[i])) for x,y in pr])
    m=len(pr)
    for i in range(len(P) if kapali else len(P)-1):
        a,b=L[i],L[(i+1)%len(P)]
        for j in range(m): bm.faces.new((a[j],a[(j+1)%m],b[(j+1)%m],b[j]))
    if kapak and not kapali: bm.faces.new(L[0][::-1]);bm.faces.new(L[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return _ob(bm,mat,aci=aci,**k)
def torna(pr,mat='',n=24,p=(0,0,0),rot=(0,0,0),aci=38,fn=None,**k):
    """pr [(r,z)]; fn(aci,z,r)→r yivler için"""
    bm=bmesh.new();L=[]
    for r,z in pr:
        L.append([bm.verts.new((0,0,z))] if r<1e-6 else [bm.verts.new(((r if fn is None else fn(a,z,r))*math.cos(a),(r if fn is None else fn(a,z,r))*math.sin(a),z)) for a in np.arange(n)/n*2*PI])
    for a,b in zip(L,L[1:]):
        for j in range(n):
            q=[a[j%len(a)],a[(j+1)%len(a)],b[(j+1)%len(b)],b[j%len(b)]];u=list(dict.fromkeys(q))
            if len(u)>2: bm.faces.new(u)
    ak=len(L[0])>1 and not k.get('alt',True) or len(L[-1])>1 and not k.get('ust',True)
    if len(L[0])>1 and k.pop('alt',True): bm.faces.new(L[0][::-1])
    if len(L[-1])>1 and k.pop('ust',True): bm.faces.new(L[-1])
    k.pop('alt',0);k.pop('ust',0);hlk=np.allclose(pr[0],pr[-1],atol=1e-7)
    if hlk: bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if ak and not hlk:   # açık yüzey: profil yönünün sağı dışarıdır (n=(dz,−dr))
        tp=0.;q=np.array(pr,float)
        for f in bm.faces:
            c=f.calc_center_median();r=math.hypot(c.x,c.y)
            if len(f.verts)>4 or r<1e-6: continue
            d=np.hypot(q[:,0]-r,q[:,1]-c.z);
            z=[v.co.z for v in f.verts];g=min(range(len(q)-1),key=lambda i:abs((q[i,0]+q[i+1,0])/2-r)+abs((q[i,1]+q[i+1,1])/2-c.z));dr,dz=q[g+1]-q[g];tp+=((f.normal.x*c.x+f.normal.y*c.y)/r*dz-f.normal.z*dr)*f.calc_area()/max(1e-9,math.hypot(dr,dz))
        if tp<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    return koy(_ob(bm,mat,aci=aci,**k),p,rot)
def cek(pts,kal,mat='',p=(0,0,0),rot=(0,0,0),pah=0,seg=1,delik=(),orta=True,**k):
    """xy çokgenini z yönünde kalınlaştır (delikli)"""
    from mathutils.geometry import tessellate_polygon as tp
    H=[[(x,y,0) for x,y in pts]]+[[(x,y,0) for x,y in d] for d in delik];F=tp(H);A=[q for h in H for q in h];bm=bmesh.new();z=-kal/2 if orta else 0
    a=[bm.verts.new((x,y,z)) for x,y,_ in A];b=[bm.verts.new((x,y,z+kal)) for x,y,_ in A]
    if not delik: bm.faces.new(a);bm.faces.new(b)
    else:
        for f in F: 
            try: bm.faces.new([a[i] for i in f]);bm.faces.new([b[i] for i in f])
            except ValueError: pass
    s=0
    for h in H:
        n=len(h)
        for i in range(n): bm.faces.new((a[s+i],a[s+(i+1)%n],b[s+(i+1)%n],b[s+i]))
        s+=n
    if delik: bmesh.ops.dissolve_limit(bm,angle_limit=.01,verts=bm.verts,edges=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)<.001])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if pah: pahla(bm,pah,seg)
    return koy(_ob(bm,mat,**k),p,rot)
def yuzey(G,mat='',kal=0,kapaliu=False,kapaliv=False,aci=50,orta=False,**k):
    """G[u][v] noktaları → yüzey; kal>0 kalınlık"""
    G=np.asarray(G,float);U,V=G.shape[:2];bm=bmesh.new();v=[[bm.verts.new(G[i,j]) for j in range(V)] for i in range(U)]
    for i in range(U if kapaliu else U-1):
        for j in range(V if kapaliv else V-1):
            q=list(dict.fromkeys([v[i][j],v[(i+1)%U][j],v[(i+1)%U][(j+1)%V],v[i][(j+1)%V]]))
            try: bm.faces.new(q)
            except ValueError: pass
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
    o=_ob(bm,mat,aci=aci,**k)
    if kal:
        s=o.modifiers.new('s','SOLIDIFY');s.thickness=kal;s.offset=0 if orta else -1;uygula(o);o.data.set_sharp_from_angle(angle=math.radians(aci))
    return o
def loft(K,mat='',kapak=True,aci=60,**k):
    """K[i] = kapalı kesit noktaları (n×3)"""
    o=yuzey(np.asarray(K,float),mat,kapaliv=True,aci=aci,**k)
    if kapak:
        bm=bmesh.new();bm.from_mesh(o.data);e=[x for x in bm.edges if len(x.link_faces)==1]
        if e: bmesh.ops.holes_fill(bm,edges=e,sides=0)
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();o.data.set_sharp_from_angle(angle=math.radians(aci))
    return o
def _hac(o):
    bm=bmesh.new();bm.from_mesh(o.data);v=bm.calc_volume(signed=False);bm.free();return v
def bol(o,k,op='DIFFERENCE',sil_=True):
    """boolean; sonuç hacmi mantıksızsa öbür çözücüyle yeniden dener"""
    vo,vk=_hac(o),_hac(k);yed=o.data.copy();ok=False
    for sv in('EXACT','MANIFOLD','FLOAT'):
        try:
            m=o.modifiers.new('b','BOOLEAN');m.object=k;m.operation=op;m.solver=sv;uygula(o);v=_hac(o);d=.004*vo+1e-7
            ok=(v<=min(vo,vk)+d and v>1e-9) if op=='INTERSECT' else (v>=max(0,vo-vk)-d and v<=vo+d and len(o.data.polygons)>3 and v>1e-9)
        except (RuntimeError,TypeError): ok=False
        if ok: break
        o.modifiers.clear();o.data=yed.copy()
    if not ok: print('    UYARI: kesim başarısız',o.name,op,round(vo,4),round(vk,4))
    if sil_: bpy.data.objects.remove(k)
    o.data.set_sharp_from_angle(angle=math.radians(38));return o
def yumusat(o,n=1,aci=60):
    m=o.modifiers.new('s','SUBSURF');m.levels=n;m.render_levels=n;uygula(o);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.data.set_sharp_from_angle(angle=math.radians(aci));return o
def kop(o,p=(0,0,0),rot=(0,0,0),s=None,ortak=False):
    if isinstance(o,(list,tuple)): return [kop(x,p,rot,s) for x in o]
    n=o.copy();n.data=o.data.copy();bpy.context.collection.objects.link(n);return koy(n,p,rot,s)
def ayna(o,eks='x'):
    s={'x':(-1,1,1),'y':(1,-1,1),'z':(1,1,-1)}[eks];return kop(o,s=s)
AYIR_ON=True
def ayir(L,A=.0016):
    """çakışan yüzeyleri (z-savaşı, kararan pişirme) önlemek için her parçayı mikron farkla şişir"""
    for i,o in enumerate(_d(L)):
        n=len(o.data.vertices)
        if not n: continue
        c=np.zeros(n*3,np.float32);o.data.vertices.foreach_get('co',c);c=c.reshape(-1,3);lo,hi=c.min(0),c.max(0);m=(lo+hi)/2;s_=hi-lo;b=((i*7)%13+1)*A/13*min(1,max(s_)*2);k=np.where(s_>1e-5,(s_+2*b)/np.maximum(s_,1e-5),1);k=np.where(s_<.004,1,k);o.data.vertices.foreach_set('co',((c-m)*k+m).ravel().astype(np.float32));o.data.update()
def birles(L,ad=None,grup=None):
    L=[x for x in _d(L)]
    if AYIR_ON and 1<len(L)<900 and all(o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in MATS for o in L): ayir(L)
    sec(L)
    if len(L)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active
    if ad: o.name=ad;o.data.name=ad
    if grup:o['grup']=grup
    return o
def _d(L):
    for x in L:
        if isinstance(x,(list,tuple)): yield from _d(x)
        else: yield x
# ---------- gürültü
@nb.njit(fastmath=True,parallel=True,cache=True)
def _gur(P,f,okt,sd):
    n=len(P);R=np.empty(n,np.float32)
    def _(): pass
    for i in nb.prange(n):
        a=1.;t=0.;s=0.;x,y,z=P[i,0]*f[0],P[i,1]*f[1],P[i,2]*f[2]
        for o in range(okt):
            X=math.floor(x);Y=math.floor(y);Z=math.floor(z);u=x-X;v=y-Y;w=z-Z;u=u*u*u*(u*(u*6-15)+10);v=v*v*v*(v*(v*6-15)+10);w=w*w*w*(w*(w*6-15)+10);q=0.
            for dx in range(2):
                for dy in range(2):
                    for dz in range(2):
                        h=(int(X)+dx)*374761393+(int(Y)+dy)*668265263+(int(Z)+dz)*2147483647+sd*1274126177+o*97;h=(h^(h>>13))*1274126177;h=h^(h>>16);g=(h&0xffff)/65535.
                        q+=g*(u if dx else 1-u)*(v if dy else 1-v)*(w if dz else 1-w)
            t+=q*a;s+=a;a*=.5;x=x*2.03+7.1;y=y*2.03+3.7;z=z*2.03+1.3
        R[i]=t/s
    return R
def gur(P,f=1.,okt=4,sd=0): return _gur(np.ascontiguousarray(P,np.float64),np.broadcast_to(np.asarray(f,float),(3,)).copy(),okt,sd)
def yum(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def kar(a,b,t): t=t[:,None] if np.ndim(a)>1 or np.ndim(b)>=1 and np.ndim(t)==1 else t;return a*(1-t)+b*t
# ---------- malzeme boyama. P konum, N normal, ao, kn kenar, z taban üstü
def _eksen(N): return np.argmax(np.abs(N),1)
def duz2(P,N):
    a=_eksen(N);u=np.where(a==0,P[:,1],P[:,0]);v=np.where(a==2,P[:,1],P[:,2]);return u,v
def boya(d,P,N,ao,kn):
    t=d['tur'];c=np.tile(d['renk'],(len(P),1)).astype(np.float32);r=np.full(len(P),d.get('pur',.5),np.float32);m=np.zeros(len(P),np.float32);h=np.zeros(len(P),np.float32);kir=d.get('kir',.35);esk=d.get('esk',.3)
    n1=gur(P,d.get('leke',3.),5,1);n2=gur(P,45.,4,2)
    if t in('boya','plastik'):
        r+=(n1-.5)*.16+(n2-.5)*.1;c*=(1+(n1-.5)*.12)[:,None]
        if esk:
            w=yum(.42,.72,kn*.75+(n2-.5)*.9*(kn>.12)+(n1-.5)*.35)*esk
            alt=np.array(d.get('altrenk',(.42,.41,.4) if t=='boya' else d['renk']*1.5+.03));c=kar(c,alt,np.clip(w*1.4,0,1));r=r+w*(.05 if t=='boya' else .15)
            if t=='boya': m=np.clip(w*1.5-.3,0,1);h-=w*.00012
        if t=='plastik': h+=(gur(P,900.,2,3)-.5)*.00005*d.get('doku',1)
    elif t=='metal':
        e=d.get('firca');f=np.array([260.,260.,260.]);
        if e is not None: f['xyz'.index(e)]=6.
        s=gur(P,f,3,4);m[:]=1;c*=(.93+(n1-.5)*.16+(s-.5)*.12)[:,None];r+=(s-.5)*.18+(n1-.5)*.22;h+=(s-.5)*.00002
        c=kar(c,c*1.18,kn*.6);r-=kn*.06
    elif t=='kaucuk':
        r[:]=d.get('pur',.86);r+=(n1-.5)*.1;c*=(1+(n1-.5)*.35+(n2-.5)*.2)[:,None];h+=(gur(P,500.,3,5)-.5)*.0002
    elif t in('kumas','orgu'):
        u,v=duz2(P,N);k=d.get('ip',1100.);w=(np.sin(u*k)*np.sin(v*k)) if t=='kumas' else np.abs(np.sin(u*k*.5))*np.abs(np.sin(v*k*.5+np.floor(u*k*.5/PI)*0+np.abs(np.sin(u*k*.5))*1.2))
        r[:]=d.get('pur',.88);h+=w*.00012+(gur(P,(14,14,9),4,6)-.5)*d.get('kivrim',.006);c*=(1+w*.05+(n1-.5)*.14+(n2-.5)*.07)[:,None];c*=(1+kn*.10)[:,None]
    elif t=='deri':
        q=gur(P,240.,3,7);r[:]=d.get('pur',.48);r+=(q-.5)*.25+(n1-.5)*.12;h-=yum(.52,.3,q)*.00025;c*=(1+(n1-.5)*.18-(yum(.5,.3,q))*.14)[:,None];c=kar(c,c*1.45+.01,kn*.4*esk*2)
    elif t=='ahsap':
        e='xyz'.index(d.get('eks','z'));f=np.array([24.,24.,24.]);f[e]=1.6;g=gur(P,f,5,8);ha=np.sin((g*9+n1*1.5)*2*PI)*.5+.5;ip=gur(P,np.where(np.arange(3)==e,9.,520.),3,9)
        c*=(.72+.42*ha*.5+(ip-.5)*.5+(n1-.5)*.4)[:,None];r+=(ip-.5)*.25+(n1-.5)*.12;h+=(ip-.5)*.0003+(ha-.5)*.00015;c=kar(c,c*1.3+.02,kn*.35*esk*2)
        if d.get('boyali'): c=kar(np.tile(d['boyali'],(len(P),1)),c,yum(.60,.72,n1*.55+ip*.25+kn*.35*esk*2))
    elif t=='mermer':
        q=gur(P,9.,6,10);da=np.exp(-np.abs(np.sin((P@np.array([7.,5,9])+q*9)))*d.get('damar',22));c=kar(c,np.array(d.get('damarrenk',(.6,.58,.55))),da*.55*yum(.4,.65,n1));r+=da*.05+(n1-.5)*.04
    elif t=='beton':
        c*=(1+(n1-.5)*.35+(n2-.5)*.25)[:,None];r[:]=.88;h+=(n2-.5)*.0012-yum(.72,.8,gur(P,60.,2,11))*.0015
    elif t=='isik': r[:]=.4
    elif t=='ekran': r[:]=d.get('pur',.12);r+=(n1-.5)*.04
    elif t=='doku':
        im=_dok(d['dosya']);u=d['_eu'];S=im.shape[0];x=np.clip(u[:,0],0,1)*(im.shape[1]-1);y=(1-np.clip(u[:,1],0,1))*(S-1);q=cv2.remap(im,np.float32(x).reshape(-1,1) if 0 else np.float32(x)[None].reshape(-1,1000) if len(x)%1000==0 else np.float32(np.pad(x,(0,-len(x)%1000),mode='edge')).reshape(-1,1000),np.float32(np.pad(y,(0,-len(y)%1000),mode='edge')).reshape(-1,1000),cv2.INTER_LINEAR).reshape(-1,im.shape[2])[:len(x)];c=q[:,:3];l=c.mean(1);h+=l*d.get('kab',.0006);c=d['boya'](c,P) if d.get('boya') else c;r[:]=d.get('pur',.85);r+=(n1-.5)*.1
        c=np.asarray(c,np.float32)
    fn=d.get('fn')
    if fn:
        q=fn(P,N,dict(c=c,r=r,m=m,h=h,n1=n1,n2=n2,ao=ao,kn=kn))
        if q: c,r,m,h=(q.get(a,b) for a,b in zip('crmh',(c,r,m,h)))
    if kir and t not in('isik','ekran'):
        z=P[:,2];g=np.clip((1-ao)*1.3-.18,0,1)*(.45+n1)*kir+yum(.22,0,z-_z0)*(.25+n1*.9)*kir*.55*d.get('alt',1);g=np.clip(g,0,.85);kr=np.array(d.get('kirrenk',(.105,.085,.062)));c=kar(c,kr if c.mean()>.05 else kr*.9,g*.7);r=r+(0.85-r)*g;m=m*(1-g*.75)
        toz=np.clip(N[:,2],0,1)**3*(n1-.25)*kir*.28;toz=np.clip(toz,0,1);c=kar(c,np.array((.30,.27,.23)),toz);r=r+(.9-r)*toz
    return np.clip(c,0.003,.95),np.clip(r,.04,1),np.clip(m,0,1),h
_z0=0.
_dc={}
def _dok(f):
    if f not in _dc: a=cv2.imread(f)[:,:,:3][...,::-1].astype(np.float32)/255;_dc[f]=np.ascontiguousarray(np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).astype(np.float32))
    return _dc[f]
def _uvbin(o,n=1024):
    """dokuda üst üste binen yüzlerin dizinleri"""
    me=o.data;u=np.empty(len(me.loops)*2);me.uv_layers[0].data.foreach_get('uv',u);u=u.reshape(-1,2)*n;me.calc_loop_triangles();m=len(me.loop_triangles);t=np.empty(m*3,int);me.loop_triangles.foreach_get('loops',t);pf=np.empty(m,int);me.loop_triangles.foreach_get('polygon_index',pf);q=u[t.reshape(-1,3)];B={};K={}
    for i in range(m):
        a,b,c=q[i];e1=b-a;e2=c-a;D=e1[0]*e2[1]-e1[1]*e2[0]
        if abs(D)<1e-6: continue
        x0,y0=np.floor(q[i].min(0)).astype(int);x1,y1=np.ceil(q[i].max(0)).astype(int);gx,gy=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);px=gx-a[0];py=gy-a[1];w1=(px*e2[1]-e2[0]*py)/D;w2=(e1[0]*py-px*e1[1])/D;ic=(w1>.03)&(w2>.03)&(w1+w2<.97)
        for X,Y in zip(gx[ic].astype(int),gy[ic].astype(int)):
            k=(X,Y);j=B.get(k)
            if j is not None and pf[j]!=pf[i]: K[pf[i]]=K.get(pf[i],0)+1
            B[k]=i
    return [k for k,v in K.items() if v>2]
def uv_ac(o,aci=60,pay=.004,yan=None):
    sec(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
    if not o.get('uvhazir'): bpy.ops.uv.smart_project(angle_limit=math.radians(aci),island_margin=0,area_weight=0,correct_aspect=True,scale_to_bounds=False)
    if os.environ.get('UVAYIR') and len(o.data.polygons)>3000:
        # kendi üstüne katlanan ada (koltuk altı gibi) ayrı adaya alınır
        for tur in range(5):
            bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(margin=pay,rotate=True,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT');kt=_uvbin(o);print('uv binen',len(kt),flush=True)
            bpy.ops.object.mode_set(mode='EDIT')
            if not kt: bpy.ops.mesh.select_all(action='SELECT');break
            bpy.ops.mesh.select_mode(type='FACE');bpy.ops.mesh.select_all(action='DESELECT');bpy.ops.object.mode_set(mode='OBJECT')
            for f in kt: o.data.polygons[f].select=True
            bpy.ops.object.mode_set(mode='EDIT')
            if tur<2: bpy.ops.mesh.select_more()
            bpy.ops.uv.smart_project(angle_limit=math.radians(35),island_margin=0,area_weight=0,correct_aspect=True,scale_to_bounds=False);bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(margin=pay,rotate=True,shape_method='CONCAVE' if len(o.data.polygons)<30000 else 'AABB');bpy.ops.object.mode_set(mode='OBJECT')
    if _uval(o)<.2:
        bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(margin=pay/2,rotate=True,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
def _uval(o):
    me=o.data;u=np.empty(len(me.loops)*2);me.uv_layers[0].data.foreach_get('uv',u);u=u.reshape(-1,2);me.calc_loop_triangles();t=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('loops',t);q=u[t.reshape(-1,3)];a=q[:,1]-q[:,0];b=q[:,2]-q[:,0];return np.abs(a[:,0]*b[:,1]-a[:,1]*b[:,0]).sum()/2
def _bake(o,img,tip,orn,seviye=None):
    s=bpy.context.scene;s.cycles.samples=orn;s.cycles.use_denoising=False;s.render.bake.margin=0;s.render.bake.use_clear=True;s.render.bake.target='IMAGE_TEXTURES'
    for ms in o.material_slots:
        t=ms.material.node_tree;n=t.nodes.get('HED') or t.nodes.new('ShaderNodeTexImage');n.name='HED';n.image=img;t.nodes.active=n
    sec(o)
    if tip=='NORMAL': bpy.ops.object.bake(type='NORMAL',normal_space='TANGENT')
    else: bpy.ops.object.bake(type=tip)
    b=np.empty(img.size[0]*img.size[1]*4,np.float32);img.pixels.foreach_get(b);return b.reshape(img.size[1],img.size[0],4).copy()
def _yay(M_,*A,n=6):
    """ada kenarlarını dışa doğru doldur"""
    d,l=cv2.distanceTransformWithLabels((~M_).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);iy,ix=np.nonzero(M_);L=np.zeros(l.max()+1,np.int64);L[l[M_]]=np.arange(len(iy));k=L[l];return [a[iy[k],ix[k]] for a in A]
CIK='/root/fab/tmp/'
T_=os.environ.get('TASLAK')=='1'
def _gltfcikis():
    g=bpy.data.node_groups.get('glTF Material Output')
    if not g: g=bpy.data.node_groups.new('glTF Material Output','ShaderNodeTree');g.interface.new_socket('Occlusion',in_out='INPUT',socket_type='NodeSocketFloat')
    return g
def sonmat(ad,b,orm,nr,alfa=None,isik=None,cift=False,guc=1.):
    m=dokulu(ad,b,nr,cift=cift);t=m.node_tree;p=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');n=t.nodes.new('ShaderNodeTexImage');n.image=res(orm,False);s=t.nodes.new('ShaderNodeSeparateColor');t.links.new(n.outputs[0],s.inputs[0]);t.links.new(s.outputs[1],p.inputs['Roughness']);t.links.new(s.outputs[2],p.inputs['Metallic'])
    g=t.nodes.new('ShaderNodeGroup');g.node_tree=_gltfcikis();t.links.new(s.outputs[0],g.inputs[0])
    if isik:
        e=t.nodes.new('ShaderNodeTexImage');e.image=res(isik);t.links.new(e.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=guc
    if alfa is not None: p.inputs['Alpha'].default_value=alfa
    return m
def cammat(ad,renk=(.55,.62,.62),alfa=.28,pur=.05):
    m=dokulu(ad,renk,rough=pur,cift=True);p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');p.inputs['Alpha'].default_value=alfa;return m
def srgb(c): return np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-9,None)**(1/2.4)-.055)
def pisir(ad,grup,obs,boy=2048,pahr=.004,ornao=12,aci=60,pay=.004,ayri=True,isikguc=1.,cift=False,uvtut=False,hi=None,cage=.012):
    """obs (ayrı adlı nesneler) tek atlas malzemesine pişer; nesneler ayrı kalır"""
    t0=time.time();k=boy=boy//2 if T_ else boy;os.makedirs(CIK,exist_ok=True)
    # birleşik kopya
    for i,o in enumerate(obs):
        a=o.data.attributes.get('_nes') or o.data.attributes.new('_nes','INT','FACE');a.data.foreach_set('value',[i]*len(o.data.polygons))
        if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
        o.data.uv_layers[0].name='UVMap'
    c=[]
    for o in obs: n=o.copy();n.data=o.data.copy();bpy.context.collection.objects.link(n);n.data.transform(o.matrix_world);n.matrix_world=Mt();n.parent=None;c.append(n)
    J=birles(c)
    if not uvtut: uv_ac(J,aci,pay)
    for o in obs:o.hide_render=True
    adl=[ms.material.name for ms in J.material_slots]
    # geçici malzemeler
    ti=[]
    for i,ms in enumerate(J.material_slots):
        m=bpy.data.materials.new('t%d'%i);m.use_nodes=True;t=m.node_tree;t.nodes.clear();oo=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');g=t.nodes.new('ShaderNodeNewGeometry');t.links.new(e.outputs[0],oo.inputs[0]);ti.append((m,t,oo,e,g));ms.material=m
    yi=lambda:bpy.data.images.new('b',k,k,alpha=True,float_buffer=True,is_data=True)
    for m,t,oo,e,g in ti: t.links.new(g.outputs['Position'],e.inputs[0])
    im=yi();P=_bake(J,im,'EMIT',1);Mk=P[...,3]>.5
    for m,t,oo,e,g in ti: t.links.new(g.outputs['Normal'],e.inputs[0])
    N=_bake(J,im,'EMIT',1)
    for i,(m,t,oo,e,g) in enumerate(ti):
        for l in list(e.inputs[0].links): t.links.remove(l)
        e.inputs[0].default_value=(i/255,0,0,1)
    I=np.rint(_bake(J,im,'EMIT',1)[...,0]*255).astype(int)
    if pahr:
        for m,t,oo,e,g in ti:
            b=t.nodes.new('ShaderNodeBevel');b.samples=6;b.inputs[0].default_value=pahr;t.links.new(b.outputs[0],e.inputs[0])
        NB=_bake(J,im,'EMIT',4 if T_ else 8)
    else: NB=N
    EU=None
    if 'eski' in J.data.uv_layers:
        for m,t,oo,e,g in ti:
            u=t.nodes.new('ShaderNodeUVMap');u.uv_map='eski';t.links.new(u.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],oo.inputs[0])
        EU=_bake(J,im,'EMIT',1)[...,:2]
    # yumuşatılmış normal tanjant
    for m,t,oo,e,g in ti:
        p=t.nodes.new('ShaderNodeBsdfDiffuse');t.links.new(p.outputs[0],oo.inputs[0])
        if pahr: t.links.new(next(n for n in t.nodes if n.type=='BEVEL').outputs[0],p.inputs['Normal'])
    TN=_bake(J,im,'NORMAL',(4 if T_ else 8) if pahr else 1)[...,:3]*2-1
    if hi:
        h=[x.copy() for x in hi]
        for x in h: x.data=x.data.copy();bpy.context.collection.objects.link(x);x.hide_render=False
        HJ=birles(h);dt=[]
        for x in HJ.material_slots: x.material=ti[0][0]
        sc=bpy.context.scene;sc.cycles.samples=1;sec([J,HJ]);bpy.context.view_layer.objects.active=J
        for ms in J.material_slots: ms.material.node_tree.nodes.active=ms.material.node_tree.nodes['HED']
        # hi malzemesi aynı düğümü paylaşmasın
        hm=bpy.data.materials.new('hm');hm.use_nodes=True
        for x in HJ.material_slots:x.material=hm
        bpy.ops.object.bake(type='NORMAL',normal_space='TANGENT',use_selected_to_active=True,cage_extrusion=cage,max_ray_distance=cage*2.2)
        b_=np.empty(k*k*4,np.float32);im.pixels.foreach_get(b_);b_=b_.reshape(k,k,4);nh=b_[...,:3]*2-1;ok=(b_[...,3]>.5)&(np.linalg.norm(nh,axis=2)>.5)&(nh[...,2]>.15);TN=np.where(ok[...,None],nh,TN);bpy.data.objects.remove(HJ)
    bpy.context.scene.world=bpy.context.scene.world or bpy.data.worlds.new('w');AO=_bake(J,im,'AO',6 if T_ else ornao)[...,0]
    for o in obs:o.hide_render=False
    # ada içi yumuşat ao
    w=cv2.GaussianBlur(Mk.astype(np.float32),(0,0),1.6);AO=np.where(Mk,cv2.GaussianBlur(AO*Mk,(0,0),1.6)/np.maximum(w,1e-4),1);AO=np.clip(AO,0,1)**1.35
    p=P[Mk][:,:3];n=N[Mk][:,:3];nl=np.linalg.norm(n,axis=1,keepdims=True);n=n/np.maximum(nl,1e-6);b=NB[Mk][:,:3];b/=np.maximum(np.linalg.norm(b,axis=1,keepdims=True),1e-6);kn=np.clip((1-(n*b).sum(1))*5,0,1);ao=AO[Mk];ix=I[Mk]
    global _z0;_z0=0.
    C=np.zeros((len(p),3),np.float32);R=np.zeros(len(p),np.float32);Me=np.zeros(len(p),np.float32);H=np.zeros(len(p),np.float32);E=np.zeros((len(p),3),np.float32)
    for i,a in enumerate(adl):
        s=ix==i
        if s.any():
            d=MATS[a];d['_eu']=EU[Mk][s] if EU is not None else None;C[s],R[s],Me[s],H[s]=boya(d,p[s],n[s],ao[s],kn[s])
            if d['tur']=='isik': E[s]=d.get('isik',d['renk'])
    # yükseklik → tanjant normal (texel başına metre)
    me=J.data;uvl=np.empty(len(me.loops)*2);me.uv_layers[0].data.foreach_get('uv',uvl);uvl=uvl.reshape(-1,2);me.calc_loop_triangles();lt=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('loops',lt);q=uvl[lt.reshape(-1,3)];e1=q[:,1]-q[:,0];e2=q[:,2]-q[:,0];a1=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]).sum();vi=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',vi);co=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)[vi[lt.reshape(-1,3)]];a3=np.linalg.norm(np.cross(co[:,1]-co[:,0],co[:,2]-co[:,0]),axis=1).sum();tx=math.sqrt(a3/max(a1,1e-9))/k
    Hi=np.zeros((k,k),np.float32);Hi[Mk]=H;Hi,=_yay(Mk,Hi);gx=cv2.Sobel(Hi,cv2.CV_32F,1,0,scale=.125)/tx;gy=cv2.Sobel(Hi,cv2.CV_32F,0,1,scale=.125)/tx
    T=TN.copy();T[...,0]-=gx;T[...,1]-=gy;T[...,2]=np.maximum(T[...,2],.05);T/=np.linalg.norm(T,axis=2,keepdims=True)
    def img(v,kn_=3): a=np.zeros((k,k,kn_),np.float32);a[Mk]=v;return a
    Ci,Oi,Ti=_yay(Mk,img(srgb(C)),img(np.stack([ao**.8,R,Me],1)),T*.5+.5)
    f=lambda x:(np.clip(x[::-1],0,1)*255+.5).astype(np.uint8)[...,::-1]
    y=f'{CIK}{ad}_{grup}';cv2.imwrite(y+'_renk.jpg',f(Ci),[1,93]);cv2.imwrite(y+'_orm.jpg',f(Oi),[1,92]);cv2.imwrite(y+'_normal.jpg',f(Ti),[1,93])
    ip=None
    if E.any(): Ei,=_yay(Mk,img(srgb(E)));Ei[~cv2.dilate((I*0+Mk).astype(np.uint8),np.ones((5,5))).astype(bool)]=0;ip=y+'_isik.jpg';cv2.imwrite(ip,f(Ei),[1,92])
    mt=sonmat(grup,y+'_renk.jpg',y+'_orm.jpg',y+'_normal.jpg',isik=ip,cift=cift,guc=isikguc)
    # uv'yi asıllara geri dağıt (sıra korunur)
    s=0
    for o in obs:
        L=len(o.data.loops);o.data.uv_layers[0].data.foreach_set('uv',uvl[s:s+L].astype(np.float32).ravel());s+=L;o.data.materials.clear();o.data.materials.append(mt);o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons));o.data.attributes.remove(o.data.attributes['_nes'])
    bpy.data.objects.remove(J)
    print(f'  {ad}/{grup}: {len(obs)} parça, texel {tx*1000:.1f} mm, doluluk {Mk.mean():.2f}, {time.time()-t0:.0f} sn');return mt
OUT='/root/fab/cikti/'
def tabana(obs=None):
    a,b=kutu(obs)
    for o in (obs or [x for x in bpy.context.scene.objects if x.type in('MESH',)]):
        if not o.parent: o.location.z-=a[2]
    bpy.context.view_layer.update()
def bitir(ad,klasor,sinir,cam=(),gor=((35,12),(215,14)),kok=True,gorboy=560 if T_ or os.environ.get("HIZ") else 800,yakin=(),guc=1.,disa=True):
    """boş kök altında topla, denetle, GLB yaz, önizle"""
    ob=[o for o in bpy.context.scene.objects if o.type=='MESH' and not o.get('stüdyo')];bpy.context.view_layer.update();tabana(ob);a,b=kutu(ob);n=ucgen(ob)
    os.makedirs(OUT+klasor,exist_ok=True);y=f'{OUT}{klasor}/{ad}.glb'
    if kok:
        e=bpy.data.objects.new(ad,None);bpy.context.collection.objects.link(e)
        for o in ob:
            if not o.parent:o.parent=e
    if disa: bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in bpy.context.scene.objects];bpy.ops.export_scene.gltf(filepath=y,export_format='GLB',use_selection=True,export_apply=True,export_yup=True,export_animations=False,export_image_format='AUTO',export_tangents=False,export_cameras=False,export_lights=False)
    print(f'{ad}: {n} üçgen / {sinir} {"TAMAM" if n<=sinir else "AŞTI"} | boyut x{b[0]-a[0]:.3f} y{b[1]-a[1]:.3f} z{b[2]-a[2]:.3f} taban {a[2]:.4f} | {(os.path.getsize(y) if os.path.exists(y) else 0)/1e6:.1f} MB | {sorted(o.name for o in ob)[:14]}')
    dunya(guc);studyo();os.makedirs(OUT+'onizleme',exist_ok=True);D=[]
    for i,g in enumerate(gor): kamera(g[:2],g[2] if len(g)>2 else 28,ob);f=f'{OUT}onizleme/{ad}_{i}.jpg';ciz(f,gorboy,gorboy,12 if T_ or os.environ.get("HIZ") else 28);D.append(cv2.imread(f))
    for i,(g,h,r) in enumerate(yakin): kamera(g,24,ob,hedef=h,boy=r);f=f'{OUT}onizleme/{ad}_y{i}.jpg';ciz(f,gorboy,gorboy,12 if T_ or os.environ.get("HIZ") else 28);D.append(cv2.imread(f))
    cv2.imwrite(f'{OUT}onizleme/{ad}.jpg',np.hstack(D),[1,90]);return n
