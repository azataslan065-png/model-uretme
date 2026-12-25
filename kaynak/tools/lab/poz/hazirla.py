# Duruş ağları (RTMPose-m, Apache-2.0): insan 26 nokta (Halpe), hayvan 17 nokta (AP-10K). Ağırlıklar 8 bit saklanır, hesap tam duyarlıkta. Verir: insan.onnx, hayvan.onnx
import onnx,numpy as np,os,sys,zipfile,urllib.request,onnxruntime as O,glob
from onnx import numpy_helper as nh,helper as oh,shape_inference
def kucult(g_,c_):
    M=onnx.load(g_);G=M.graph;kul={};yeni=[]
    for n in G.node:
        for i in n.input:kul.setdefault(i,[]).append(n.op_type)
    for t in list(G.initializer):
        a=nh.to_array(t)
        if a.dtype!=np.float32 or a.size<3000 or a.ndim<2:continue
        ax=0 if a.ndim==4 else a.ndim-1;d=tuple(i for i in range(a.ndim) if i!=ax);sc=np.maximum(np.abs(a).max(d),1e-9)/127;sh=[1]*a.ndim;sh[ax]=-1;q=np.clip(np.round(a/sc.reshape(sh)),-127,127).astype('i1');n=t.name;G.initializer.remove(t);G.initializer.extend([nh.from_array(q,n+'_q'),nh.from_array(sc.astype('f4'),n+'_s'),nh.from_array(np.zeros(len(sc),'i1'),n+'_z')]);yeni.append(oh.make_node('DequantizeLinear',[n+'_q',n+'_s',n+'_z'],[n],axis=ax,name='dq_'+n))
    ds=list(G.node);del G.node[:];G.node.extend(yeni+ds)
    for o in M.opset_import:
        if o.domain in('','ai.onnx') and o.version<13:M=onnx.version_converter.convert_version(M,13) if False else M;o.version=max(o.version,13) if False else o.version;print('opset',o.version)
    onnx.save(M,c_)
K='https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/';os.makedirs('cik',exist_ok=True)
for ad,z in(('insan','rtmpose-m_simcc-body7_pt-body7-halpe26_700e-256x192-4d3e73dd_20230605'),('hayvan','rtmpose-m_simcc-ap10k_pt-aic-coco_210e-256x256-7a041aa1_20230206')):
    urllib.request.urlretrieve(K+z+'.zip',ad+'.zip');zipfile.ZipFile(ad+'.zip').extractall(ad);f=glob.glob(ad+'/**/*.onnx',recursive=True)[0];m=onnx.load(f);print(ad,f,os.path.getsize(f),[o.version for o in m.opset_import],[(i.name,[d.dim_value or d.dim_param for d in i.type.tensor_type.shape.dim]) for i in m.graph.input],[o.name for o in m.graph.output]);g=ad+'_13.onnx'
    if m.opset_import[0].version<13:m=onnx.version_converter.convert_version(m,13)
    onnx.save(m,g);kucult(g,f'cik/{ad}.onnx');a,b=[O.InferenceSession(p) for p in(f,f'cik/{ad}.onnx')];s=[1,3,256,192 if ad=='insan' else 256];x=np.random.default_rng(0).standard_normal(s).astype('f4');u,v=[S.run(None,{S.get_inputs()[0].name:x}) for S in(a,b)];print(ad,os.path.getsize(f'cik/{ad}.onnx'),[float(np.abs(p-q).max()) for p,q in zip(u,v)],[p.shape for p in u],float(np.abs(u[0]).max()),flush=True)
