import numpy as np,onnx
from onnx import helper as h,TensorProto as T,numpy_helper as nh
c=(2*np.arange(64)+1)/64-1
t=np.zeros((1,3,40,64,64),np.float32)
for p in range(3): t[0,p,0]=c[None,:]; t[0,p,1]=c[:,None]
pad=np.random.rand(3_000_000).astype(np.float32);qv=np.random.rand(1,16,3072,64).astype(np.float32)*.1
g=h.make_graph([h.make_node('ReduceMean',['image'],['m'],keepdims=0),h.make_node('Mul',['m','z'],['a']),h.make_node('ReduceMean',['pad'],['pm'],keepdims=0),h.make_node('Mul',['pm','z'],['b']),h.make_node('Transpose',['qv'],['kt'],perm=[0,1,3,2]),h.make_node('MatMul',['qv','kt'],['mm']),h.make_node('Softmax',['mm'],['sm'],axis=-1),h.make_node('MatMul',['sm','qv'],['av']),h.make_node('ReduceMean',['av'],['avm'],keepdims=0),h.make_node('Mul',['avm','z'],['avz']),h.make_node('Add',['a','avz'],['a2']),h.make_node('Add',['a2','b'],['s']),h.make_node('Add',['tp','s'],['triplane'])],'g',[h.make_tensor_value_info('image',T.FLOAT,[1,3,512,512])],[h.make_tensor_value_info('triplane',T.FLOAT,[1,3,40,64,64])],[nh.from_array(t,'tp'),nh.from_array(np.float32(0),'z'),nh.from_array(pad,'pad'),nh.from_array(qv,'qv')])
m=h.make_model(g,opset_imports=[h.make_opsetid('',17)],ir_version=8)
onnx.save(m,'/root/app/out/mot/triplane_q8.onnx',save_as_external_data=True,location='triplane_q8.onnx.data',size_threshold=1024)
# x=f0(xy.u) y=f1(xy.v) z=f81(yz.v) ; gövde + önde-üstte burun ; sol (+y) yanda küçük çıkıntı
N=[];I=[]
def ini(n,v):I.append(nh.from_array(np.array(v,np.float32) if n[0]!='i' else np.array(v,np.int64),n));return n
def nd(o,i,n,**k):N.append(h.make_node(o,i,[n],**k));return n
for n,k in(('x',0),('y',1),('z',81)):nd('Gather',['features',ini('i'+n,[k])],n,axis=1)
def top(nm,cx,cy,cz,rx,ry,rz):
    s=[]
    for a,q,r in(('x',cx,rx),('y',cy,ry),('z',cz,rz)):
        d=nd('Div',[nd('Sub',[a,ini(nm+a+'c',[q])],nm+a+'d'),ini(nm+a+'r',[r])],nm+a+'e');s.append(nd('Mul',[d,d],nm+a+'k'))
    return nd('Sub',[ini(nm+'one',[1.]),nd('Add',[nd('Add',[s[0],s[1]],nm+'s1'),s[2]],nm+'s2')],nm+'v')
v=nd('Max',[top('g',0,0,-.1,.6,.3,.3),top('n',.5,0,.3,.15,.12,.2),top('l',0,.35,0,.1,.12,.1)],'v')
nd('Exp',[nd('Add',[nd('Mul',[v,ini('k',[8.])],'v2'),ini('o',[3.2189])],'v3')],'density')
r=nd('Sigmoid',[nd('Mul',['x',ini('k2',[20.])],'q')],'r');nd('Concat',[r,ini('dummy_g_unused',[0.]) and nd('Mul',['r',ini('zz',[.0])],'g0'),nd('Sub',[ini('bir',[1.]),'r'],'b0')],'color',axis=1)
g=h.make_graph(N,'d',[h.make_tensor_value_info('features',T.FLOAT,['N',120])],[h.make_tensor_value_info('density',T.FLOAT,['N',1]),h.make_tensor_value_info('color',T.FLOAT,['N',3])],I)
m=h.make_model(g,opset_imports=[h.make_opsetid('',17)],ir_version=8);onnx.checker.check_model(m);onnx.save(m,'/root/app/out/mot/decoder.onnx')
from PIL import Image,ImageDraw
i=Image.new('RGB',(900,700),(235,235,230));d=ImageDraw.Draw(i);d.ellipse((250,200,650,560),fill=(180,40,30));d.rectangle((420,120,480,240),fill=(20,60,140));i.save('/root/app/out/mot/foto.jpg')
# aynı kameradan görüntü: çizgili, saydam zeminli
n=900;T_=np.tan(np.radians(20));yy,xx=np.mgrid[0:n,0:n];sx=(xx+.5)/n*2-1;sy=1-(yy+.5)/n*2
dv=np.stack([-np.ones_like(sx),sx*T_,sy*T_],-1);o_=np.array([1.9,0,0])/.87;dv=dv/.87
def val(p):
    e=lambda c,r:1-(((p-np.array(c))/np.array(r))**2).sum(-1)
    return np.maximum(np.maximum(e((0,0,-.1),(.6,.3,.3)),e((.5,0,.3),(.15,.12,.2))),e((0,.35,0),(.1,.12,.1)))
hit=np.full((n,n),-1.);P=np.zeros((n,n,3))
for t in np.linspace(.9,2.9,700):
    p=o_+dv*t;v=val(p);k=(hit<0)&(v>0);hit[k]=t;P[k]=p[k]
m=hit>0;st=(np.floor(P[...,2]*14)%2==0);im=np.zeros((n,n,4),np.uint8);im[m]=[200,40,30,255];im[m&st]=[20,200,40,255];Image.fromarray(im).save('/root/app/out/mot/foto.png')
import skimage,os;Image.open(os.path.join(os.path.dirname(skimage.__file__),'data/coffee.png')).convert('RGB').save('/root/app/out/mot/fincan.jpg')
