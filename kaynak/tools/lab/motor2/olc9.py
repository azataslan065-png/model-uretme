# Yeni ve yayındaki çizgeleri aynı girdiyle, her birini ayrı süreçte karşılaştırır.
import os,subprocess as S,numpy as np,sys
from PIL import Image
r=np.random.default_rng(3);os.makedirs('t',exist_ok=True);R=lambda *a:r.standard_normal(a).astype('f4')
def kos(a,g,c,i='99'):S.run([sys.executable,'-u',__file__.replace('olc9','olc'),a,f't/{g}.npz',f't/{c}.npz',i],check=True,env=dict(os.environ,MALLOC_MMAP_THRESHOLD_='262144',MALLOC_ARENA_MAX='1'));return [v for v in np.load(f't/{c}.npz').values()]
def fark(ad,a,b):print('   FARK',ad,' '.join(f'{abs(x-y).max():.5f}/{abs(y).max():.2f}' for x,y in zip(a,b)),flush=True)
x=np.asarray(Image.open('f.webp').convert('RGB').resize((1024,1024))).astype('f4').transpose(2,0,1)[None]/255
np.savez('t/g',x=(x-np.array([.485,.456,.406],'f4')[:,None,None])/np.array([.229,.224,.225],'f4')[:,None,None]);np.savez('t/r',x=x)
a=kos('eski/goz_4.onnx','g','a');g='g'
for i in range(4):b=kos(f'eski/goz{i+1}.onnx',g,f'p{i}');np.savez(f't/q{i}',x=b[0]);g=f'q{i}'
fark('goz',b,a);f1=a[0]
a=kos('eski/renk_8.onnx','r','a')
for i in('0','1'):b=kos('eski/renk.onnx','r','b',i);fark('renk',b,a)
n=1600;f2=a[0];np.savez('t/k',f1=f1[:,:n],f2=f2[:,:n],yan=R(1,n)*0);a=kos('eski/kosul_8.onnx','k','a');b=kos('eski/kosul.onnx','k','b');fark('kosul',b,a);k=a[0]
for N,u in((4096,''),(8192,'_b')):
    z=R(1,N,16);np.savez('t/d',z=z,cam=R(1,1,5),t=np.array([900.],'f4'),kos=k,yan=np.zeros((1,N+n+1),'f4'));a=kos(f'eski/adim_4{u}.onnx','d','a');b=kos(f'eski/adim{u}.onnx','d','b');fark('adim'+u,b,a)
    p=r.random((1,4096,3)).astype('f4');np.savez('t/n',p=p,z=z,l=np.array([8],'i8'))
    for q in('agac','nokta'):a=kos(f'eski/{q}_8{u}.onnx','n','a');b=kos(f'eski/{q}{u}.onnx','n','b');fark(q+u,b,a)
