# Yaprak atlası: fosil yaprak biçimlerinden üç boyutlu dal örnekleri kurar, dik bakışla renk/saydamlık, normal ve kalınlık çizer
import os,bpy,numpy as np,math,cv2,sys
R=np.random.default_rng(4);PI=math.pi
class Y:
    def __init__(s): s.V=[];s.F=[];s.C=[];s.n=0
    def serit(s,P,W,col,z=0.,kub=.25,kiv=0.,uc=None,burk=0.):
        """P: orta çizgi (n,3), W: genişlikler; kub: enine kubbe; col: (n|1,3)"""
        P=np.asarray(P,float);n=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;S=np.stack([T[:,1],-T[:,0],T[:,0]*0],1);S/=np.linalg.norm(S,axis=1,keepdims=True)+1e-9;b=s.n;W=np.asarray(W,float);col=np.broadcast_to(np.asarray(col,float),(n,3))
        for k,q in enumerate((-1,-.5,0,.5,1)):
            v=P+S*(W*q*.5)[:,None];v[:,2]+=z+W*kub*(1-q*q)+q*W*burk;s.V.append(v);s.C.append(col*(1.-.10*abs(q)+(.16 if q==0 else 0)))
        for i in range(n-1):
            for k in range(4): a=b+k*n+i;s.F.append((a,a+1,a+n+1,a+n))
        s.n+=5*n
    def boru(s,P,r,col,z=0.,m=6):
        P=np.asarray(P,float);n=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;S=np.stack([T[:,1],-T[:,0],T[:,0]*0],1);b=s.n;r=np.broadcast_to(r,(n,))
        for k in range(m):
            a=PI*(k/(m-1));v=P+S*(r*math.cos(a))[:,None];v[:,2]+=z+r*math.sin(a);s.V.append(v);s.C.append(np.broadcast_to(np.asarray(col,float),(n,3)).copy())
        for i in range(n-1):
            for k in range(m-1): a=b+k*n+i;s.F.append((a,a+1,a+n+1,a+n))
        s.n+=m*n
def egri(p,a,L,n=8,kv=0.,zk=0.):
    """p'den a açısıyla (y ekseninden) L boyunca kıvrılan çizgi"""
    t=np.linspace(0,1,n);an=a+kv*t;d=np.stack([np.sin(an),np.cos(an)],1)*L/(n-1);q=np.vstack([[0,0],np.cumsum(d[:-1],0)]);return np.c_[q+np.array(p[:2]),p[2]+zk*t*t*L]
ya=lambda t,u=.5,g=1.:np.clip(np.sin(PI*np.clip(t,0,1)**u),0,1)**g
yes=np.array
def ton(c,o=.14):
    h=R.normal(0,o);q=yes(c)*(1+h)*(1+yes([.5,0,-.3])*R.normal(0,o*.55));k=max(0,R.normal(-.05,.16));q=q*(1-k)+yes([.16,.13,.035])*k;return q*.9+q.mean()*.1
H={}
def hucre(ad): 
    def f(g): H[ad]=g;return g
    return f
@hucre('egrelti')   # Cladophlebis / Todites: iki kez tüysü
def g():
    y=Y();C=[.070,.135,.022];y.boru(egri((0,.01,0),0,1.0,20,.05,-.02),np.linspace(.0075,.0018,20),[.20,.13,.05])
    for i in range(27):
        t=.10+.88*i/26;L=.205*math.sin(PI*min(1,(t*.93+.08))**.72)**.9+.008
        for sg in(-1,1):
            p=(0.05*t*t*.5,.01+t*.985+(.006 if sg>0 else 0),.002);a=sg*(1.22-.50*t);P=egri(p,a,L,10,-sg*.28,-.10);y.boru(P,np.linspace(.0026,.0008,10),[.13,.15,.04],.001);m=max(5,int(L/.0092));c0=ton(C,.16)*(1+.25*t)
            for j in range(m):
                u=(j+.6)/m;k=u*9;i0=int(k);b=P[i0]*(1-k+i0)+P[min(9,i0+1)]*(k-i0);dr=P[min(9,i0+1)]-P[i0];an=math.atan2(dr[0],dr[1])
                for s2 in(-1,1):
                    l=.0150*(1-u*.50)*(1-.35*t)*(.6+.4*math.sin(PI*min(1,L/.25)*.5));q=np.linspace(0,1,6);y.serit(egri(b,an+s2*1.12,l,6,-s2*.45,-.25),l*.44*np.sqrt(np.clip(1-q**2.6,0,1))+.0004,ton(c0,.09),.0015*R.random()+.001,.16)
    return y,(.5,1.)
@hucre('sikas')     # Zamites / Otozamites: bir kez tüysü, sert
def g():
    y=Y();C=[.055,.105,.030];y.boru(egri((0,0,0),0,1.0,20,.03,-.03),np.linspace(.012,.003,20),[.16,.15,.06])
    for i in range(44):
        t=.12+.86*i/45;L=.235*(math.sin(PI*min(1,t*.90+.10)**.8)**.6)+.012
        for sg in(-1,1):
            p=(sg*.004,t*.985,.004+.004*(i%2));q=np.linspace(0,1,9);y.serit(egri(p,sg*(1.18-.62*t+R.normal(0,.025)),L,9,-sg*.16,-.06+R.normal(0,.03)),.0122*np.sqrt(np.clip(np.minimum(1,q*9+.35)*(1-q**2.2),0,1)),ton(C,.11),.002,.10,burk=sg*.12)
    return y,(.5,1.)
@hucre('dicroid')   # Dicroidium: çatallanan tohumlu eğrelti yaprağı
def g():
    y=Y();C=[.075,.125,.030];St=egri((0,0,0),0,.34,8,0);y.boru(St,np.linspace(.009,.006,8),[.17,.15,.06])
    for sg in(-1,1):
        P=egri((0,.33,0),sg*.34,.68,18,-sg*.14,-.05);y.boru(P,np.linspace(.006,.0016,18),[.16,.15,.06]);c0=ton(C,.06)
        for i in range(25):
            u=.03+.95*i/24;k=u*17;i0=int(k);b=P[i0]*(1-k+i0)+P[min(17,i0+1)]*(k-i0);dr=P[min(17,i0+1)]-P[i0];an=math.atan2(dr[0],dr[1])
            for s2 in(-1,1):
                l=(.098 if s2==sg else .066)*(math.sin(PI*min(1,u*.86+.14)**.9)**.6)+.006;q=np.linspace(0,1,8);y.serit(egri(b,an+s2*(1.05-.35*u),l,8,-s2*.25,-.12),l*.40*np.sqrt(np.clip(np.minimum(1,q*5+.5)*(1-q**2.4),0,1)),ton(c0,.10),.002+.002*R.random(),.14)
    for i in range(9):
        t=.3+.6*i/9
        for s2 in(-1,1): q=np.linspace(0,1,7);l=.05*(.4+t*.6);y.serit(egri((0,t*.34,0),s2*1.1,l,7,-s2*.2,-.1),l*.4*np.sqrt(np.clip(1-q**2.4,0,1)),ton(C,.1),.002,.14)
    return y,(.5,1.)
@hucre('pul')       # Brachyphyllum / Pagiophyllum sürgünü: pul yapraklı kozalaklı dalı
def g():
    y=Y();C=[.040,.082,.026]
    def sur(p,a,L,r,kv,sv):
        n=max(5,int(L/.02));P=egri(p,a,L,n,kv,-.12*(sv>0));y.boru(P,np.linspace(r,r*.55,n),[.09,.07,.04] if sv<2 else [.045,.075,.028],0.);m=int(L/.0052)
        cc=ton(C,.10)*(1+.12*sv)
        for j in range(m):
            u=(j+.5)/m;k=u*(n-1);i0=int(k);b=P[i0]*(1-k+i0)+P[min(n-1,i0+1)]*(k-i0);dr=P[min(n-1,i0+1)]-P[i0];an=math.atan2(dr[0],dr[1]);rr=r*(1-.4*u)+.0016
            if sv==0 and u<.55: continue
            for w in(-1.15,-.45,.3,1.05):
                l=.0120*(1-.25*u);q=np.linspace(0,1,4);y.serit(egri((b[0]+math.cos(an)*rr*math.sin(w)*.9,b[1]-math.sin(an)*rr*math.sin(w)*.9,b[2]+rr*math.cos(w)),an+w*.62,l,4,-w*.35,.25),.0050*np.sqrt(np.clip(1-q**2,0,1)),ton(cc,.13),.0005,.3)
        return P
    P=sur((0,.0,0),0,.96,.0085,.10,0)
    for i in range(17):
        t=.10+.84*i/16;sg=1 if i%2 else -1;k=t*(len(P)-1);b=P[int(k)];L=(.30*(1-t)**.55+.05)*R.uniform(.8,1.1);Q=sur((b[0],b[1],b[2]+.004),sg*(.95-.35*t+R.normal(0,.08)),L,.0044,-sg*.35,1)
        for j in range(int(L/.036)):
            u=.14+.82*j/max(1,int(L/.036));s2=1 if j%2 else -1;q=Q[int(u*(len(Q)-1))];dr=Q[-1]-Q[0];an=math.atan2(dr[0],dr[1]);sur((q[0],q[1],q[2]+.003),an+s2*(.75+R.normal(0,.1)),L*.40*(1-u*.6)*R.uniform(.7,1.1)+.012,.0016,-s2*.35,2)
    return y,(.5,1.)
@hucre('serit')     # geniş şerit yapraklı kozalaklı (Pelourdea / Podozamites benzeri)
def g():
    y=Y();C=[.065,.115,.030];P=egri((0,0,0),0,.90,24,.08,-.04);y.boru(P,np.linspace(.009,.003,24),[.14,.10,.06])
    for i in range(13):
        t=.06+.88*i/12;sg=1 if i%2 else -1;b=P[int(t*23)];L=.26*(1-t)**.5+.06;Q=egri(b,sg*(.9-.3*t),L,12,-sg*.3,-.1);y.boru(Q,np.linspace(.005,.002,12),[.13,.11,.05]);m=int(L/.0140);cc=ton(C,.10)
        for j in range(m):
            u=(j+.5)/m;k=u*11;q0=Q[int(k)];dr=Q[min(11,int(k)+1)]-Q[max(0,int(k)-1)];an=math.atan2(dr[0],dr[1])
            for s2 in(-1,1): l=.085*(.55+.45*math.sin(PI*(u*.8+.1)))*R.uniform(.8,1.1);q=np.linspace(0,1,7);y.serit(egri(q0,an+s2*(.72-.3*u+R.normal(0,.1)),l,7,-s2*.15,-.2+R.normal(0,.12)),.0068*np.sqrt(np.clip(np.minimum(1,q*3.5+.3)*(1-q**2.6),0,1)),ton(cc,.15),.001+.006*R.random(),.15)
    return y,(.5,1.)
@hucre('baiera')    # Baiera / Sphenobaiera: derin yarıklı ginkgo yaprakları
def g():
    y=Y();C=[.120,.170,.030];P=egri((0,0,0),0,.93,24,-.08,-.04);y.boru(P,np.linspace(.0095,.003,24),[.15,.12,.09])
    def yp(b,a,s):
        c=ton(C,.16);S=egri(b,a,.035*s,5,R.normal(0,.3),.3);y.boru(S,.0010,[.15,.18,.05],.003)
        def bol(p,a,w,d,l):
            n=6;P2=egri(p,a,l,n,R.normal(0,.10),-.05);q=np.linspace(0,1,n);y.serit(P2,(w*(1-.12*q) if d<3 else w*np.sqrt(np.clip(1-q**3,0,1))),ton(c,.05),.004,.06)
            if d<3:
                for sg in(-1,1): bol(P2[-1]-np.r_[np.sin(a),np.cos(a),0]*l*.12,a+sg*(.30-.05*d),w*.62,d+1,l*.82)
        bol(S[-1],a,.0060*s,0,.026*s)
    for i in range(12):
        t=.10+.86*i/11;sg=1 if i%2 else -1;b=P[int(t*23)];L=.22*(1-t)**.5+.04;Q=egri(b,sg*(.95-.3*t),L,10,-sg*.3,-.08);y.boru(Q,np.linspace(.0045,.002,10),[.14,.11,.08]);m=int(L/.045)+2
        for j in range(m):
            q0=Q[int(9*(j+.7)/(m+.5))]
            for k in range(3): yp(q0,sg*(.9-.3*t)+R.uniform(-1.5,1.5),R.uniform(.7,1.05))
    return y,(.5,1.)
@hucre('clath')     # Clathropteris: elsi, dişli loblu yelpaze
def g():
    y=Y();C=[.075,.140,.030];o=(0,.30,0);y.boru([(0,0,0),(.005,.15,-.01),(0,.30,0)],[.008,.007,.006],[.18,.13,.06])
    for i in range(13):
        a=-2.05+4.1*i/12;L=.30*(1-.22*abs(a)/2)+.03;n=26;P=egri(o,a,L*1.35 if abs(a)<1.2 else L*1.15,n,0.05*a,-.22);q=np.linspace(0,1,n);w=.070*ya(q*.93+.05,.72,.8)*(1+.16*np.abs(np.sin(q*26)))+.002;c=ton(C,.08);y.serit(P,w,c[None]*(1+.10*np.sin(q*52))[:,None],.002+.004*(i%2),.10);y.boru(P,np.linspace(.0022,.0006,n),[.14,.17,.05],.009+.004*(i%2))
    return y,(.5,1.)
@hucre('halka')     # Neocalamites boğumu: üstten halka (alt yarı) ve yandan uzun şeritler (üst yarı)
def g():
    y=Y();C=[.080,.135,.030]
    for i in range(26):
        a=2*PI*i/26;q=np.linspace(0,1,10);y.serit(egri((math.sin(a)*.02,.25+math.cos(a)*.02,0),a+R.normal(0,.04),.215*R.uniform(.88,1.04),10,R.normal(0,.12),.05),.0098*np.sqrt(np.clip(np.minimum(1,q*4+.5)*(1-q**2),0,1)),ton(C,.12),.002*R.random(),.15)
    for i in range(19):
        a=-1.42+2.84*i/18+R.normal(0,.05);q=np.linspace(0,1,12);y.serit(egri((a*.012,.53,.004*(i%3)),a,.30*R.uniform(.80,1.04)*(1-.10*abs(a)),12,np.sign(a)*R.uniform(.35,.95),0),.0092*np.sqrt(np.clip(np.minimum(1,q*5+.5)*(1-q**2),0,1)),ton(C,.14),.003*R.random(),.15)
    return y,(.5,1.)
def ciz(ad,f,W=512,HH=1024,ss_=2):
    y,(gx,gy)=f();bpy.ops.wm.read_factory_settings(use_empty=True);V=np.vstack(y.V)*dict(clath=.72,sikas=.91,pul=.89,baiera=.90,halka=.98).get(ad,.96);me=bpy.data.meshes.new('a');me.from_pydata(V.tolist(),[],y.F);at=me.color_attributes.new('c','FLOAT_COLOR','POINT');c=np.ones((len(V),4),np.float32);c[:,:3]=np.vstack(y.C).clip(.003,1);at.data.foreach_set('color',c.ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new('a',me);sc=bpy.context.scene;sc.collection.objects.link(o)
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');em=n.nodes.new('ShaderNodeEmission');n.links.new(em.outputs[0],ou.inputs[0]);o.data.materials.append(m);ca=bpy.data.cameras.new('k');ca.type='ORTHO';ca.ortho_scale=1.;k=bpy.data.objects.new('k',ca);k.location=(0,.5,2);sc.collection.objects.link(k);sc.camera=k;sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=False;sc.cycles.max_bounces=0;sc.render.film_transparent=True;sc.render.resolution_x=W*ss_;sc.render.resolution_y=HH*ss_;sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='32'
    def r(bag):
        for l in list(n.links):
            if l.to_node==em: n.links.remove(l)
        bag();sc.render.filepath='/tmp/_yp.exr';bpy.ops.render.render(write_still=True);im=bpy.data.images.load('/tmp/_yp.exr',check_existing=False);a=np.empty(W*ss_*HH*ss_*4,np.float32);im.pixels.foreach_get(a);bpy.data.images.remove(im);return a.reshape(HH*ss_,W*ss_,4)[::-1]
    def b1():
        v=n.nodes.new('ShaderNodeVertexColor');v.layer_name='c';t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=60;t.inputs['Detail'].default_value=6;ge=n.nodes.new('ShaderNodeNewGeometry');n.links.new(ge.outputs['Position'],t.inputs['Vector']);mp=n.nodes.new('ShaderNodeMapRange');mp.inputs[3].default_value=.62;mp.inputs[4].default_value=1.38;n.links.new(t.outputs[0],mp.inputs[0]);ao=n.nodes.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.03;ao.samples=8;mu=n.nodes.new('ShaderNodeVectorMath');mu.operation='SCALE';n.links.new(v.outputs[0],mu.inputs[0]);ma=n.nodes.new('ShaderNodeMath');ma.operation='MULTIPLY';n.links.new(mp.outputs[0],ma.inputs[0]);po=n.nodes.new('ShaderNodeMapRange');po.inputs[3].default_value=.35;n.links.new(ao.outputs['AO'],po.inputs[0]);n.links.new(po.outputs[0],ma.inputs[1]);n.links.new(ma.outputs[0],mu.inputs['Scale']);n.links.new(mu.outputs[0],em.inputs[0])
    def b2():
        ge=n.nodes.new('ShaderNodeNewGeometry');mm=n.nodes.new('ShaderNodeVectorMath');mm.operation='MULTIPLY_ADD';mm.inputs[1].default_value=(.5,.5,.5);mm.inputs[2].default_value=(.5,.5,.5);n.links.new(ge.outputs['Normal'],mm.inputs[0]);n.links.new(mm.outputs[0],em.inputs[0])
    a=r(b1);q=r(b2);f2=lambda x:x.reshape(HH,ss_,W,ss_,4).mean((1,3));a=f2(a);q=f2(q);al=a[...,3:];c=a[...,:3]/np.maximum(al,1e-3);nn=q[...,:3]/np.maximum(al,1e-3);return c,nn,al[...,0]
def dolgu(c,al,it=24):   # boşluklara en yakın rengi yay: küçültünce açık kenar kalmasın
    m=(al>.35);out=c*m[...,None];w=m.astype(np.float32)
    for k in range(7):
        s=2**k*2+1;b=cv2.blur(out*w[...,None],(s,s));bw=cv2.blur(w,(s,s));yeni=(w==0)&(bw>1e-4);out[yeni]=b[yeni]/bw[yeni][:,None];w[yeni]=1
    out[w==0]=c[m].mean(0);return out
if __name__=='__main__':
    L=['egrelti','sikas','dicroid','clath','pul','serit','baiera','halka'];S=2048;A=np.zeros((S,S,3),np.float32);N=np.zeros((S,S,3),np.float32);M=np.zeros((S,S),np.float32)
    for i,ad in enumerate(L):
        fy=f'w/hc_{ad}.npz'
        if os.path.exists(fy) and ad not in sys.argv: z=np.load(fy);c,n,al=z['c'],z['n'],z['al']
        else: c,n,al=ciz(ad,H[ad]);np.savez(fy,c=c,n=n,al=al)
        y,x=(i//4)*1024,(i%4)*512;al[:3]=al[-3:]=0;al[:,:3]=al[:,-3:]=0;A[y:y+1024,x:x+512]=dolgu(c,al);N[y:y+1024,x:x+512]=dolgu(n,al);M[y:y+1024,x:x+512]=al;print(ad,'kaplama',al.mean().round(3),flush=True)
    sr=np.where(A<=.0031308,A*12.92,1.055*np.maximum(A,1e-6)**(1/2.4)-.055);rgba=np.dstack([sr[...,::-1],M]).clip(0,1);import os;os.makedirs('out/b',exist_ok=True);cv2.imwrite('out/b/yaprak.webp',(rgba*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92]);cv2.imwrite('out/b/yaprak_n.webp',(N[...,::-1].clip(0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90]);bg=np.full((S,S,3),.75,np.float32);p=rgba[...,:3]*M[...,None]+bg*(1-M[...,None]);cv2.imwrite('w/yaprak.jpg',cv2.resize((p.clip(0,1)*255).astype(np.uint8),(1400,1400),interpolation=cv2.INTER_AREA));print(os.path.getsize('out/b/yaprak.webp')>>10,os.path.getsize('out/b/yaprak_n.webp')>>10)
