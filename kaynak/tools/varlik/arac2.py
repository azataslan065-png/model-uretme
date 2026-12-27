# Seçilen serbest lisanslı (CC BY) arabaları ham haliyle getirir
import urllib.request
for a,p in [('20f9af9b', 'glbs/000-102/20f9af9b8a404d5cb022ac6fe87f21f5.glb'), ('564fc370', 'glbs/000-077/564fc37061494294889ef420bdade877.glb'), ('000b76f2', 'glbs/000-000/000b76f2b03e44e8ab44e1a1614be0f4.glb'), ('2f00a5cb', 'glbs/000-154/2f00a5cb6263445cbee828fabd7e0632.glb')]:
    d=urllib.request.urlopen(urllib.request.Request('https://huggingface.co/datasets/allenai/objaverse/resolve/main/'+p,headers={'User-Agent':'ModelUretme/1.0'}),timeout=300).read();print(a,len(d))
    if len(d)<95e6: open('/tmp/v/'+a+'.glb','wb').write(d)
