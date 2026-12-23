# Sınama seti: sabit fotoğraflar (bilinen zor örnekler dahil) + her çalışmada değişen taze fotoğraflar
import json,os,sys,random
W='https://thumb.wikimedia.org/wikipedia/commons/thumb/'
S=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/sabit.json'))
T={'araba':'intitle:sedan car parked','bisiklet':'intitle:mountain bike studio','kopek':'intitle:Labrador standing','kedi':'intitle:cat standing side','at':'intitle:horse standing side','dinozor':'intitle:Allosaurus model','ayakkabi':'intitle:sneaker shoe','caydanlik':'intitle:teapot','gitar':'intitle:acoustic guitar','koltuk':'intitle:armchair','ayi':'intitle:brown bear standing','kaplumbaga':'intitle:tortoise walking','tank':'intitle:Leopard tank museum','ucak':'intitle:Cessna 172 parked','kamera':'intitle:Canon camera body','ordek':'intitle:mallard standing','robot':'intitle:toy robot','motosiklet':'intitle:Yamaha motorcycle parked','lamba':'intitle:table lamp','inek':'intitle:Holstein cow standing'}
n=int(sys.argv[1]);r=random.Random(n);k=r.sample(sorted(T),4)
json.dump({'coz':1,'foto':S,'taze':[{'ad':'taze_'+a,'q':'filetype:bitmap '+T[a],'atla':r.randrange(4)}for a in k]},open(sys.argv[2],'w'));print('taze:',k)
