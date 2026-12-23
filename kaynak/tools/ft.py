import struct,io,os,numpy as np
from PIL import Image,ImageDraw
import pillow_heif,tifffile
pillow_heif.register_heif_opener()
D='/tmp/ft/'
i=Image.new('RGB',(900,600),(240,240,240));d=ImageDraw.Draw(i);d.ellipse((150,100,550,500),fill=(200,30,30));d.rectangle((0,0,120,120),fill=(20,60,200))
for a,k in dict(jpg={},png={},webp={},bmp={},gif={},tiff={},tga={},pcx={},ppm={},jp2={},ico={},heic={},avif={},dds={},sgi={}).items():
    try:i.save(D+'a.'+a,**k)
    except Exception as e:print(a,e)
try:
    import pillow_jxl;i.save(D+'a.jxl')
except Exception as e:print('jxl',e)
i.convert('CMYK').save(D+'cmyk.jpg');i.convert('CMYK').save(D+'cmyk.tif')
tifffile.imwrite(D+'16bit.tif',(np.asarray(i).astype('u2')*257),photometric='rgb')
i.save(D+'yanlis_uzanti.png',format='HEIF');i.save(D+'uzantisiz',format='JPEG')
r=i.rotate(90,expand=True);ex=Image.Exif();ex[274]=6;r.save(D+'dondurulmus.jpg',exif=ex);r.save(D+'dondurulmus.heic',exif=ex.tobytes())
big=i.resize((12000,9000));big.save(D+'108mp.jpg',quality=80);i.resize((4000,3000)).save(D+'12mp.heic')
# sahte RAW: TIFF başlığı + yön 8/6 + gömülü JPG
b=io.BytesIO();r.save(b,'JPEG');j=b.getvalue()
def raw(o):
    e=[(271,2,4,b'TST\0'),(274,3,1,struct.pack('<HH',o,0))]
    s=b'II*\0'+struct.pack('<I',8)+struct.pack('<H',2)
    for t,y,n,v in e:s+=struct.pack('<HHI',t,y,n)+v
    return s+b'\0'*40+j+b'\0'*500
open(D+'ham.nef','wb').write(raw(6));open(D+'ham.arw','wb').write(raw(6))
open(D+'cizim.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 600"><rect width="900" height="600" fill="#f0f0f0"/><circle cx="350" cy="300" r="200" fill="#c81e1e"/><rect width="120" height="120" fill="#143cc8"/></svg>')
open(D+'bozuk.jpg','wb').write(b'\xff\xd8\xff'+os.urandom(400));open(D+'bos.jpg','wb').close();open(D+'video.mp4','wb').write(b'\0\0\0\x18ftypmp42'+b'\0'*99);open(D+'metin.txt','w').write('merhaba');open(D+'yarim.jpg','wb').write(open(D+'a.jpg','rb').read()[:9000])
