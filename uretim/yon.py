# GLB'lerde yüz yönü denetimi: malzeme başına, ışınla dışa bakan yüz oranı
import json,struct,numpy as np,glob,sys,os
def oku(p):
    b=open(p,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=b[28+n:]
    def ac(i):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t={5123:'<u2',5125:'<u4',5126:'<f4',5121:'u1'}[a['componentType']];c={'SCALAR':1,'VEC3':3,'VEC2':2,'VEC4':4}[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0);return np.frombuffer(B[o:],t,a['count']*c).reshape(-1,c)
    return j,ac
for p in sorted(sys.argv[1:] or glob.glob('/root/fab/cikti/saha/*.glb')+glob.glob('/root/fab/cikti/yalikent/*.glb')):
    j,ac=oku(p);o=[]
    for m in j['meshes']:
        v=0;A=0
        for q in m['primitives']:
            V=ac(q['attributes']['POSITION']).astype(float);N=ac(q['attributes']['NORMAL']);T=ac(q['indices']).reshape(-1,3) if 'indices' in q else np.arange(len(V)).reshape(-1,3);n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);c=V.mean(0);v+=((V[T[:,0]]-c)*n).sum()/6;A+=np.linalg.norm(n,axis=1).sum()/2;u=(n*N[T[:,0]]).sum(1);ters=(u<0).mean()
        if v<-1e-6: o.append(f"{m['name']}:hacim {v:.4f}")
    if o: print(os.path.basename(p),o)
