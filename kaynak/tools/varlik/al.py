# CC0 dokular: Poly Haven 1k ve ambientCG 1K cepheler -> webp (renk, normal, pürüz, ışık)
import requests,io,json,os,zipfile,subprocess
from PIL import Image
H={'User-Agent':'model-uretme/1.0 (github.com/azataslan065-png/model-uretme)'};B=os.path.dirname(os.path.abspath(__file__));S=json.load(open(B+'/secim.json'));O='/tmp/v/d';os.makedirs(O,exist_ok=True)
def g(u):
    for i in range(4):
        try:
            r=requests.get(u,headers=H,timeout=120);r.raise_for_status();return r
        except Exception as e: h=e
    raise h
for a in S['doku']:
    try:
        F=g('https://api.polyhaven.com/files/'+a).json()
        for k,ad,q in(('Diffuse','r',84),('nor_gl','n',88),('Rough','p',80)):
            m=Image.open(io.BytesIO(g(F[k]['1k']['jpg']['url']).content));m=m.convert('L' if ad=='p' else 'RGB')
            if ad=='p': m=m.resize((512,512),Image.LANCZOS)
            m.save(f'{O}/{a}_{ad}.webp',quality=q)
    except Exception as e: print('HATA',a,e)
for a in S['cephe']:
    try:
        z=zipfile.ZipFile(io.BytesIO(g(f'https://ambientcg.com/get?file={a}_1K-JPG.zip').content));N=z.namelist();print(a,N)
        for k,ad,q in(('_Color','r',84),('_NormalGL','n',88),('_Roughness','p',80),('_Metalness','m',80),('_Emission','e',82)):
            f=[n for n in N if k in n and n.endswith('.jpg')]
            if f: Image.open(io.BytesIO(z.read(f[0]))).convert('L' if ad in'pm' else 'RGB').save(f'{O}/{a}_{ad}.webp',quality=q)
    except Exception as e: print('HATA',a,e)
subprocess.run(f'pip install -q numba && python {B}/agac.py',shell=True)
os.makedirs('/tmp/is',exist_ok=True)
subprocess.run(f"cp -r {B}/* /tmp/is/ && cd /tmp/is && npm init -y >/dev/null && npm i --no-audit --no-fund @gltf-transform/core@4.5.1 @gltf-transform/extensions@4.5.1 @gltf-transform/functions@4.5.1 meshoptimizer@1.3.0 sharp@0.34.5 && NODE_OPTIONS=--max-old-space-size=12000 node al.mjs",shell=True,check=True)
