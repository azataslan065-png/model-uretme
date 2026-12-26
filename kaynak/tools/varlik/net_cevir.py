# UpscalerJS esrgan-medium x4 (MIT) → ONNX (float16 ağırlık)
import json,numpy as np,onnx,sys
from onnx import helper as h,numpy_helper as nh,TensorProto as T
D='/tmp/ozel/sr/m/package/models/x4/';j=json.load(open(D+'model.json'));b=open(D+'group1-shard1of1.bin','rb').read();W={};o=0
for w in j['weightsManifest'][0]['weights']:
    n=int(np.prod(w['shape']));W[w['name']]=np.frombuffer(b,'<f4',n,o).reshape(w['shape']);o+=n*4
assert o==len(b)
N=[];I=[];ad={}
def ek(k,v):
    I.append(nh.from_array(v.astype(np.float16),k+'_h'));N.append(h.make_node('Cast',[k+'_h'],[k],to=T.FLOAT));return k
L=j['modelTopology']['model_config']['config']['layers']
for l in L:
    c=l['config'];n=c['name'];g=[ad[i[0]] for i in l['inbound_nodes'][0]] if l['inbound_nodes'] else []
    k=l['class_name']
    if k=='InputLayer':ad[n]='x'
    elif k=='Conv2D':
        w=W[n+'/kernel'];p=w.shape[0]//2;assert c['strides']==[1,1]
        N.append(h.make_node('Conv',[g[0],ek(n+'_w',w.transpose(3,2,0,1)),ek(n+'_b',W[n+'/bias'])],[n],kernel_shape=w.shape[:2],pads=[p]*4));ad[n]=n
        if c['activation']!='linear':raise SystemExit(c['activation'])
    elif k=='Activation':N.append(h.make_node('Relu',g,[n]));ad[n]=n
    elif k=='Concatenate':N.append(h.make_node('Concat',g,[n],axis=1));ad[n]=n
    elif k=='Add':N.append(h.make_node('Add',g,[n]));ad[n]=n
    elif k=='UpSampling2D':
        print(c);I.append(nh.from_array(np.array([1,1,c['size'][0],c['size'][1]],np.float32),'olc'));bl=c['interpolation']=='bilinear'
        N.append(h.make_node('Resize',[g[0],'','olc'],[n],mode='linear' if bl else 'nearest',coordinate_transformation_mode='half_pixel' if bl else 'asymmetric',**({} if bl else{'nearest_mode':'floor'})));ad[n]=n
N[-1].output[0]='y'
G=h.make_graph(N,'net',[h.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[h.make_tensor_value_info('y',T.FLOAT,[1,3,None,None])],I)
m=h.make_model(G,opset_imports=[h.make_opsetid('',17)],producer_name='UpscalerJS esrgan-medium x4, MIT');m.ir_version=8;onnx.checker.check_model(m);onnx.save(m,'/root/derin/net.onnx')
