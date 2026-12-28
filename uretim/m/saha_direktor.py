import sys;sys.path.insert(0,'/root/fab')
from kisi import *
s=Kisi('saha_direktor',1.80,'male',yas=56,kas=.50,kilo=.60,boy=.55,ek={'head/head-fat-incr':.25,'nose/nose-hump-incr':.35,'chin/chin-width-incr':.3,'forehead/forehead-temple-decr':.2})
im=cv2.imread(T+'outfit_male_elegantsuit01.jpg');kp_=np.array([(318,336),(352,343),(360,400),(352,442),(324,472),(302,547),(277,618),(217,694),(160,758),(146,754),(172,655),(186,570),(211,510),(241,440),(237,390),(260,353)])/2+[661,0];cv2.fillPoly(im,[np.int32(kp_)],(70,60,200));cv2.imwrite(CIK+'dir.png',im)
LAC=np.array([.016,.026,.066])
def rk(c,P):
    l=c.mean(1);x,z=np.abs(P[:,0]),P[:,2];bz=l>.28;ko=(~bz)&(l<.28);k=np.clip(l/.026,.35,2.4)[:,None];o=np.where(bz[:,None],np.clip(c*1.05,0,.82),LAC*k)
    kr=(c[:,0]>c[:,1]*3)&(c[:,0]>.12);o=np.where(kr[:,None],np.array([.030,.008,.012]),o)
    return o
def yz(P,N,q): z=P[:,2];w=(np.sin(P[:,0]*2600)*np.sin(z*2600))*.00006;q['h']=q['h']+w;return q
M('takim','doku',dosya=CIK+'dir.png',boya=rk,pur=.80,kir=.06,kab=.0010,fn=yz)
o=s.giy('outfit_male_elegantsuit01','takim');s.alt_.append(o);l=o.copy();l.data=o.data.copy();bpy.context.collection.objects.link(l);azalt(l,11400);s.lo.append(l);s.hi.append(o)
M('ayk','deri',(.014,.012,.012),pur=.26,fn=s.ayk_boya('bag',g=(.012,.011,.011),tb=(.02,.02,.02),bagr=(.012,.012,.012),tabh=.012),kir=.12);s.ayakkabi('klasik','ayk',2000,alt='shoes03');s.gizle|=(np.abs(s.V0[:13380,1])<s.bilek+.05)
M('lastik','deri',(.03,.02,.014),pur=.5);M('metal','metal',(.6,.6,.62),pur=.25);M('cam_s','ekran',(.5,.5,.48),pur=.1);s.saat()
s.bitir_kisi('skin_old_caucasian_male.jpg+skin_middleage_caucasian_male.jpg',25000,sac='short04',sacrenk=(.24,.24,.245),kas='eyebrow010',kasrenk=(.10,.095,.09),sakal=sakalci(s,.95,(92,90,90),.5),tenhedef=8600,tenrenk=(.93,.95,.97),ekyakin=[((20,5),(0,0,1.25),.36),((35,12),(0,-.03,.10),.22)])
