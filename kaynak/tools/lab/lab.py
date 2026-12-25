# Fotoğraf motorunu GitHub makinesinde özgür lisanslı Wikimedia fotoğraflarıyla çalıştırıp ara sonucu günlüğe yazar (geliştirme aracı)
import io,os,base64,json,urllib.request,urllib.parse,urllib.error,time
import numpy as np,onnxruntime as ort
from PIL import Image
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from onar import onar
UA={'User-Agent':'ModelUretme-lab/1.0 (github.com/azataslan065-png/model-uretme)'}
def al(u):
    for d in range(7):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=180).read()
        except urllib.error.HTTPError as e:
            if e.code not in(429,503) or d==6:raise
            time.sleep(min(90,15*2**d))
def yaz(ad,b):
    if os.environ.get('LAB_DIR'):open(os.environ['LAB_DIR']+'/'+ad,'wb').write(b);print('yazıldı',ad,len(b));return
    s=base64.b64encode(b).decode()
    for i in range(0,len(s),30000):print(f'LAB {ad} {i//30000} {s[i:i+30000]}',flush=True)
K='https://huggingface.co/cgb/triposr-onnx-webgpu/resolve/main/'
is_=json.load(open(os.environ.get('LAB_IS') or os.path.dirname(os.path.abspath(__file__))+'/is.json'))
kesS=ort.InferenceSession('test/ort/u2netp.onnx')
def kes(im):
    im=im.convert('RGBA');im.thumbnail((1000,1000));a=np.asarray(im)
    x=np.asarray(im.convert('RGB').resize((320,320),Image.LANCZOS)).astype('f4');x/=max(1,x.max());x=(x-[.485,.456,.406])/[.229,.224,.225]
    m=kesS.run(None,{kesS.get_inputs()[0].name:x.transpose(2,0,1)[None].astype('f4')})[0][0,0];m=(m-m.min())/(np.ptp(m)+1e-9);m=np.clip((m-.25)/.5,0,1)
    im.putalpha(Image.fromarray((m*255).astype('u1')).resize(im.size,Image.BICUBIC));return onar(im)
def ara(q,n):
    p=urllib.parse.urlencode(dict(format='json',action='query',generator='search',gsrnamespace=6,gsrsearch=q,gsrlimit=n,prop='imageinfo',iiprop='url|size|mime',iiurlwidth=960))
    for d in range(6):
        r=json.loads(al('https://commons.wikimedia.org/w/api.php?'+p))
        if 'error' not in r:break
        time.sleep(6)
    return sorted(r.get('query',{}).get('pages',{}).values(),key=lambda x:x['index'])
for q in is_.get('ara',[]):
    try:
        for p in ara(q['q'],q.get('n',8)):
            i=p['imageinfo'][0]
            if i['mime']!='image/jpeg':continue
            print('ARA',q['ad'],p['index'],'|',p['title'],'|',i['thumburl'])
            im=Image.open(io.BytesIO(al(i['thumburl']))).convert('RGB');im.thumbnail((q.get('s',260),)*2);b=io.BytesIO();im.save(b,'JPEG',quality=70);yaz('ara_'+q['ad']+'_'+str(p['index'])+'.jpg',b.getvalue());time.sleep(1)
    except Exception as e:print('ARAHATA',q,e)
# denetim: her seferinde başka, önceden denenmemiş fotoğraf (sıra çalışma numarasından gelir)
for q in is_.get('taze',[]):
    time.sleep(is_.get('ara_sn',0))
    try:
        for p in ara(q['q'],12)[q.get('atla',0):]:
            i=p['imageinfo'][0]
            if i['mime']!='image/jpeg':continue
            time.sleep(1);a=np.asarray(kes(Image.open(io.BytesIO(al(i['thumburl'])))))[...,3]>100
            if not .1<a.mean()<.8 or a[0].mean()>.3 or a[-1].mean()>.5:continue
            is_.setdefault('foto',{})[q['ad']]=i['thumburl'];print('TAZE',q['ad'],p['title'],i['thumburl']);break
    except Exception as e:print('TAZEHATA',q,e)
if is_.get('foto'):
    for f in['triplane_q8.onnx','triplane_q8.onnx.data','decoder.onnx']:open('/tmp/'+f,'wb').write(al(K+f))
    if is_.get('coz'):yaz('decoder.onnx',open('/tmp/decoder.onnx','rb').read())
    S=ort.InferenceSession('/tmp/triplane_q8.onnx')
    for ad,u in is_['foto'].items():
        time.sleep(2);hb=al(u);hi=Image.open(io.BytesIO(hb)).convert('RGB');hi.thumbnail((1000,1000));b0=io.BytesIO();hi.save(b0,'JPEG',quality=90);yaz(ad+'_ham.jpg',b0.getvalue());im=kes(Image.open(io.BytesIO(hb)));b=io.BytesIO();im.save(b,'WEBP',quality=88);yaz(ad+'.webp',b.getvalue())
        a=np.asarray(im);ys,xs=np.where(a[...,3]>100);im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));k=512*.85/max(im.size);im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS)
        c=Image.new('RGBA',(512,512));c.paste(im,((512-im.width)//2,(512-im.height)//2));q=np.asarray(c).astype('f4')/255;A=q[...,3:];t=(q[...,:3]*A+.5*(1-A)).transpose(2,0,1)[None].astype('f4')
        t0=time.time();r=S.run(['triplane'],{'image':t})[0];print('SURE',ad,time.time()-t0,r.shape);yaz(ad+'.tp',r.astype('f2').tobytes())
