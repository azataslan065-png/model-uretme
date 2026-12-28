# Tekne takımı: istasyonlardan gövde, güverte, korkuluk. Baş −Y
from arac import *
from arac import _sil,_bom
from scipy.interpolate import PchipInterpolator as Pc
class Tekne:
    """S: (y, omurga z, çene yarı gen, çene z, küpeşte yarı gen, küpeşte z)"""
    def __init__(s,S,nu=36,bomb=.0,acl=.0,bas=1.6,kemer=.12):
        S=np.array(S,float);s.f=Pc(S[:,0],S[:,1:]);t=np.linspace(0,1,nu);s.Y=S[0,0]+(S[-1,0]-S[0,0])*t**bas;s.y0,s.y1=S[0,0],S[-1,0];s.bomb,s.acl,s.kemer=bomb,acl,kemer
    def kes(s,y,n1=4,n2=6):
        zk,bc,zc,bs,zs=s.f(np.clip(y,s.y0,s.y1));P=[]
        for t in np.linspace(0,1,n1+1)[:-1]: P.append((bc*(t+s.kemer*math.sin(t*PI)),zk+(zc-zk)*(t**(1.15))))
        for t in np.linspace(0,1,n2+1): P.append((bc+(bs-bc)*(t**(1+s.acl))+s.bomb*math.sin(t*PI)*min(1,bs*1.5),zc+(zs-zc)*t))
        return np.array(P)
    def gen(s,y,z): P=s.kes(y);return float(np.interp(z,P[:,1],P[:,0]))
    def kup(s,y): v=s.f(y);return float(v[3]),float(v[4])
    def fl(s,y): F=s.f(s.Y);return np.stack([np.interp(y,s.Y,F[:,k]) for k in range(5)],1)
    def govde(s,mat,kal=.05,ic=None,ins=0.):
        G=[]
        for y in s.Y: P=s.kes(y);G.append([(-(x),y,z) for x,z in P[::-1]]+[(x,y,z) for x,z in P[1:]])
        o=yuzey(G,mat,0,aci=35)
        bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();y1=max(v.co.y for v in bm.verts);e=[e for e in bm.edges if len(e.link_faces)==1 and all(abs(v.co.y-y1)<1e-4 for v in e.verts)]
        vs=[v for v in bm.verts if abs(v.co.y-y1)<1e-4];zm=max(u.co.z for u in vs)+.001;vs.sort(key=lambda v:(math.atan2(v.co.z-zm,v.co.x)));bm.faces.new(vs);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        c=sum(((f.calc_center_median().x)*f.normal.x)*f.calc_area() for f in bm.faces)
        if c<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
        bm.to_mesh(o.data);bm.free()
        if kal:
            m=o.modifiers.new('s','SOLIDIFY');m.thickness=kal;m.offset=-1;uygula(o)
        o.data.set_sharp_from_angle(angle=math.radians(35));return o
    def guverte(s,ya,yb,z,mat,ins=.04,n=14,bomb=0.,nx=2):
        z=z if callable(z) else (lambda y,z=z:z);G=[]
        for y in np.linspace(ya,yb,n): b=max(.004,s.gen(y,z(y))-ins);G.append([(b*u,y,z(y)+bomb*(1-u*u)) for u in np.linspace(-1,1,nx+1)])
        return yuzey(G,mat,.02)
    def yol(s,ya,yb,n=20,ins=0.,dz=0.,q=1): 
        P=[]
        for y in np.linspace(ya,yb,n): b,z=s.kup(y);P.append((q*max(b-ins,.0),y,z+dz))
        return P
    def kupeste(s,ya,yb,mat,w=.08,h=.04,ins=.0,dz=.0,n=26):
        L=[]
        for q in(-1,1): L.append(boru(s.yol(ya,yb,n,ins,dz,q),1,mat,profil=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],yukari=(0,0,1)))
        return L
def korkuluk(P,h,mat,ara=1.0,r=.014,orta=(.5,),nd=6,kapali=False,sekiz=None):
    """P taban yolu; dikmeler eşit aralıkta"""
    P=np.array(P,float);D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];L=[boru(P+[0,0,h],r*1.25,mat,nd)]
    for o in orta: L.append(boru(P+[0,0,h*o],r*.7,mat,4))
    n=max(1,int(round(D[-1]/ara)))
    for d in np.linspace(0,D[-1],n+1): p=[np.interp(d,D,P[:,k]) for k in range(3)];L.append(sil(r,h,(p[0],p[1],p[2]+h/2),mat,nd,kapak=False))
    return L
def simit(p,r=.34,yon='x',mat='simit'): return torna([(r-.07,0),(r-.05,.05),(r,.07),(r+.05,.05),(r+.07,0),(r+.05,-.05),(r,-.07),(r-.05,-.05),(r-.07,0)],mat,18,p,{'x':(0,90,0),'y':(90,0,0),'z':(0,0,0)}[yon],alt=False,ust=False,aci=70)
def merdiven(p0,p1,g,n,mat,yan_mat=None,kal=.03,der=.24):
    """p0 alt orta, p1 üst orta (y ekseni boyunca)"""
    p0,p1=np.array(p0,float),np.array(p1,float);L=[]
    for i in range(1,n+1): p=p0+(p1-p0)*i/n;L.append(kut((g,der,kal),tuple(p),mat,.004))
    if yan_mat:
        for q in(-1,1): L.append(boru([p0+[q*g/2,0,0],p1+[q*g/2,0,0]],1,yan_mat,profil=[(-.02,-.10),(.02,-.10),(.02,.06),(-.02,.06)],yukari=(0,0,1)))
    return L

def yanserit(TK,ya,yb,dz,mat,w=.05,h=.07,n=26):
    """gövde yüzeyine oturan yatay kuşak: küpeşteden dz aşağıda"""
    L=[]
    for q in(-1,1): L.append(boru([(q*(TK.gen(y,TK.kup(y)[1]-dz)+.005),y,TK.kup(y)[1]-dz) for y in np.linspace(ya,yb,n)],1,mat,profil=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],yukari=(0,0,1)))
    return L
