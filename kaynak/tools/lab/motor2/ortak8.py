# adim_4_b.onnx içindeki ağırlıkları, telefonda zaten duran adim_4.onnx.data dosyasına yönlendirir; yalnız farklı olan (konum tablosu) küçük dosyada kalır.
import onnx,hashlib,os,sys
B='b';E='e'  # b: yeni dışa aktarım klasörü, e: eski (yayındaki) dosyalar
def ek(t):d={k.key:k.value for k in t.external_data};return d.get('location'),int(d.get('offset',0)),int(d.get('length',0))
eski=onnx.load(E+'/adim_4.onnx',load_external_data=False);D=open(E+'/adim_4.onnx.data','rb');H={}
for t in eski.graph.initializer:
    if t.external_data:l,o,n=ek(t);D.seek(o);H[hashlib.sha256(D.read(n)).digest()]=(o,n)
m=onnx.load(B+'/adim_4_b.onnx',load_external_data=False);Y=open(B+'/adim_4_b.onnx.data','rb');os.makedirs('k',exist_ok=True);c=open('k/adim_4_b.onnx.data','wb');ort=yeni=0
def yaz(t,l,o,n):
    del t.external_data[:]
    for k,v in(('location',l),('offset',str(o)),('length',str(n))):e=t.external_data.add();e.key=k;e.value=v
for t in m.graph.initializer:
    if not t.external_data:continue
    l,o,n=ek(t);Y.seek(o);b=Y.read(n);h=hashlib.sha256(b).digest()
    if h in H:yaz(t,'adim_4.onnx.data',*H[h]);ort+=n
    else:
        c.write(b'\0'*(-c.tell()%4096));p=c.tell();c.write(b);yaz(t,'adim_4_b.onnx.data',p,n);yeni+=n;print('yeni',t.name,n)
c.close();onnx.save(m,'k/adim_4_b.onnx');print('ortak MB',ort>>20,'yeni MB',yeni>>20)
