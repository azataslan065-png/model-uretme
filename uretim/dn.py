import sys;sys.path.insert(0,'/root/fab')
from insan import *
temiz();dunya(1.);s=Insan('x',1.8,'male',yas=35,kas=.62,kilo=.45,boy=.5)
s.ten()
for a in('eyes_high-poly','eyebrows_eyebrow001','eyelashes_eyelashes01','hair_short04'): s.giy(a,a,False)
D={'ten':dokulu('t_',T+'skin_young_caucasian_male.jpg',rough=.5),'eyes_high-poly':dokulu('e_',T+'eyes_brown.png',rough=.1,alfa='kes')}
for a in('eyebrows_eyebrow001','eyelashes_eyelashes01','hair_short04'):D[a]=dokulu(a+'_',T+a+'.png',rough=.6,alfa='kes',cift=True)
for o in s.parca:
    m=o.data.materials[0].name;o.data.materials[0]=D[m];print(o.name,len(o.data.polygons),ucgen([o]))
studyo();a=[]
for i,(g,h,r) in enumerate((((20,3),(0,0,1.66),.2),((0,4),(0,0,.9),1.0),((90,4),(0,0,.9),1.0))): kamera(g,20,hedef=h,boy=r);ciz(f'tmp/d{i}.jpg',620,620,16);a.append(cv2.imread(f'tmp/d{i}.jpg'))
cv2.imwrite('t1.jpg',np.hstack(a))
