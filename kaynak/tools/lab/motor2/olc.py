# Bir ağı ayrı süreçte çalıştırır: süre, en yüksek toplam ve anonim bellek. olc.py ağ.onnx girdi.npz çıktı.npz [iyi=99|1|0]
import sys,time,threading,numpy as np,onnxruntime as O
def oku(k):
    for l in open('/proc/self/status'):
        if l.startswith(k):return int(l.split()[1])>>10
b=oku('RssAnon');T=[0];d=[0]
def iz():
    while not d[0]:T[0]=max(T[0],oku('RssAnon'));time.sleep(.01)
threading.Thread(target=iz,daemon=True).start();g=dict(np.load(sys.argv[2]));o=O.SessionOptions();o.enable_cpu_mem_arena=False;o.enable_mem_pattern=False;L=O.GraphOptimizationLevel
o.graph_optimization_level={'99':L.ORT_ENABLE_ALL,'1':L.ORT_ENABLE_BASIC,'0':L.ORT_DISABLE_ALL}[(sys.argv+['99'])[4]];t=time.time();s=O.InferenceSession(sys.argv[1],o);t1=time.time();y=T[0];T[0]=0;a=[i.name for i in s.get_inputs()];r=s.run(None,{k:g[k] for k in a});d[0]=1
print(f"{sys.argv[1]:28s} iyi={(sys.argv+['99'])[4]:2s} aç {t1-t:5.1f} sn {y-b:5d} MB | iş {time.time()-t1:6.1f} sn {T[0]-b:5d} MB | HWM {oku('VmHWM')} MB",flush=True);np.savez(sys.argv[3],*r)
