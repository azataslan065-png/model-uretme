# TripoSR ölçüsünde dikkat katmanları (rastgele ağırlık): 3072 belirteç, 16 baş, 1024 boyut; öz + çapraz
import numpy as np,onnx,sys
from onnx import helper as h,TensorProto as T,numpy_helper as nh
rs=np.random.RandomState(1);I=[];N=[];kat=int(sys.argv[1]);op=int(sys.argv[2])
def ini(n,a):I.append(nh.from_array(a,n));return n
def nd(o,i,n,**k):N.append(h.make_node(o,i,[n],name=n,**k));return n
D,H=1024,16
ini('sh',np.array([1,-1,H,D//H],np.int64));ini('sh2',np.array([1,-1,D],np.int64));ini('sc',np.float32(.353553))
def att(x,c,p):
    q,k,v=[nd('Transpose',[nd('Reshape',[nd('MatMul',[s,ini(p+n+'w',(rs.randn(D,D)/32).astype(np.float32))],p+n),'sh'],p+n+'r')],p+n+'t',perm=pp) for s,n,pp in((x,'q',[0,2,1,3]),(c,'k',[0,2,3,1]),(c,'v',[0,2,1,3]))]
    m=nd('MatMul',[nd('Mul',[q,'sc'],p+'qs'),nd('Mul',[k,'sc'],p+'ks')],p+'m');s=nd('Softmax',[m],p+'s',axis=-1)
    o=nd('MatMul',[s,v],p+'o');return nd('Add',[x,nd('Reshape',[nd('Transpose',[o],p+'ot',perm=[0,2,1,3]),'sh2'],p+'or')],p+'son')
x='x'
for l in range(kat):x=att(x,x,f'l{l}a_');x=att(x,'c',f'l{l}b_')
N.append(h.make_node('Identity',[x],['y']))
g=h.make_graph(N,'g',[h.make_tensor_value_info('x',T.FLOAT,[1,3072,D]),h.make_tensor_value_info('c',T.FLOAT,[1,1025,D])],[h.make_tensor_value_info('y',T.FLOAT,[1,3072,D])],I)
m=h.make_model(g,opset_imports=[h.make_opsetid('',op)],ir_version=8);onnx.save(m,'/tmp/a.onnx',save_as_external_data=True,location='a.data',size_threshold=1024)
