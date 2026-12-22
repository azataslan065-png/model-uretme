import json,struct,numpy as np
b=open('/root/app/data/pack.bin','rb').read();l=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+l]);D=b[4+l:]
g=lambda n:np.frombuffer(D,h['a'][n]['t'],h['a'][n]['n'],h['a'][n]['o'])
uv=g('uv').reshape(-1,2);P=g('pos').reshape(-1,3)
for k in['body','tights','skirt','hair','lash','teeth','tongue','eye']:
    u=uv[g('t_'+k)];p=P[g('f_'+k)];a=np.linalg.norm(np.cross(p.reshape(-1,4,3)[:,2]-p.reshape(-1,4,3)[:,0],p.reshape(-1,4,3)[:,3]-p.reshape(-1,4,3)[:,1]),axis=1).sum()/2
    q=u.reshape(-1,4,2);d1=q[:,2]-q[:,0];d2=q[:,3]-q[:,1];ua=np.abs(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0]).sum()/2
    print(k,len(u)//4,'uv',u.min(0).round(3),u.max(0).round(3),'pos',p.min(0).round(3),p.max(0).round(3),'alan',a.round(3),'uvalan',ua.round(4))
for r in('human','fox'):print([x for x in h['rigs'][r]['b'] if x[0] in('Armature','root','pelvis','hips','thigh_l','hand_l')])
J=P[h['nv']:]
for n in('pelvis','spine_01','spine_02','spine_03','neck_01','head','jaw','upperarm_l','lowerarm_l','hand_l','thigh_l','calf_l','foot_l','ball_l'):print(n,J[h['bones'].index(n)].round(3))
F=g('f_body').reshape(-1,4)
for k in('lip','brow','nose','cheek','ear','jaw','head'):
    m=g('m_'+k);i=np.where(m[:13380]>120)[0];p=P[i];print(k,len(i),p.min(0).round(3),p.max(0).round(3))
for y in(.85,.8,.77,.75,.73,.71,.69,.67,.65,.63,.61,.59):
    q=P[:13380];s=q[(abs(q[:,1]-y)<.006)&(abs(q[:,0])<.012)];w=q[(abs(q[:,1]-y)<.006)&(abs(q[:,0])<.2)];print(y,'z',s[:,2].min().round(3) if len(s) else'',s[:,2].max().round(3) if len(s) else'','x',abs(w[:,0]).max().round(3))
