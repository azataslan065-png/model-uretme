import bpy,json,struct,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
exec(open('/root/app/tools/chk.py').read().split("for k in['body'")[0])
def morph(k):
    a=h['a']['y_'+k];z=np.frombuffer(D,'u1',a['n'],a['o']);n=len(z)//2;z=(z[:n].astype('i4')<<8)|z[n:];d=((z>>1)^-(z&1)).astype('i2').reshape(3,-1);q=np.cumsum(d,1).astype('i2').T*h['morph'][k]
    F=np.zeros((len(P),3))
    if'x_'+k in h['a']:F[g('x_'+k)]=q
    else:F[:]=q
    return F
if __name__=='__main__':
    X=P+(morph('u_male_young_avg_avg')+morph('u_female_young_avg_avg'))/2
    F=g('f_body').reshape(-1,4);print('boy',X[:13380].min(0),X[:13380].max(0))
    t=BVHTree.FromPolygons(X[:13380].tolist(),F.tolist())
    N=np.zeros((13380,3));p=X[F];fn=np.cross(p[:,2]-p[:,0],p[:,3]-p[:,1])
    for c in range(4):np.add.at(N,F[:,c],fn)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
    R=np.random.default_rng(1).normal(size=(72,3));R/=np.linalg.norm(R,axis=1,keepdims=True)
    ao=np.ones(13380)
    for i in range(13380):
        s=0
        for r in R:
            d=N[i]+r*.999;d/=np.linalg.norm(d)+1e-9
            if t.ray_cast(Vector(X[i]+N[i]*.0015),Vector(d),.35)[0] is not None:s+=1
        ao[i]=1-s/72
    np.save('/root/app/data/ao.npy',ao);print(ao.min(),ao.mean())
