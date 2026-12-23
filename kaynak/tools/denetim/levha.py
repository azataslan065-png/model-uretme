import sys,os,glob
from PIL import Image,ImageDraw
L,A,C=sys.argv[1:4];os.makedirs(C+'/levha',exist_ok=True)
for f in sorted(glob.glob(L+'/*.webp')):
    a=os.path.basename(f)[:-5];S=Image.new('RGB',(1800,640),'#30353a')
    i=Image.open(f).convert('RGBA');i.thumbnail((400,600));S.paste(i,(5,30),i)
    for y,x,b in((f'{A}/out/tur/{a}_1.png',410,(290,600)),(f'{A}/out/lab/{a}.jpg',705,(1090,600))):
        if os.path.exists(y):q=Image.open(y).convert('RGB');q.thumbnail(b);S.paste(q,(x,30))
        else:ImageDraw.Draw(S).text((x+20,200),'GORUNTU URETILEMEDI',fill='red')
    ImageDraw.Draw(S).text((8,8),a,fill='white');S.save(f'{C}/levha/{a}.jpg',quality=82)
