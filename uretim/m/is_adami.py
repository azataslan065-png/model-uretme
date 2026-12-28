import sys;sys.path[:0]=['/root/fab','/root/fab/m']
s=open('/root/fab/m/saha_direktor.py').read()
s=s.replace("Kisi('saha_direktor',1.80,'male',yas=56,kas=.50,kilo=.60,boy=.55,ek={'head/head-fat-incr':.25,'nose/nose-hump-incr':.35,'chin/chin-width-incr':.3,'forehead/forehead-temple-decr':.2})","Kisi('is_adami',1.82,'male',yas=40,kas=.55,kilo=.48,boy=.6,ek={'head/head-oval':.4,'nose/nose-greek-incr':.4})").replace("LAC=np.array([.016,.026,.066])","LAC=np.array([.034,.035,.039])").replace("np.array([.030,.008,.012]),o)","np.array([.018,.040,.110]),o)").replace("azalt(l,11400)","azalt(l,9300)").replace("'ayk',2000","'ayk',1500")
a=s.index("s.bitir_kisi(");s=s[:a]+"s.bitir_kisi('skin_middleage_caucasian_male.jpg',20000,'yalikent',sac='culturalibre_hair_02',sacrenk=(.030,.022,.016),sachedef=2000,sakal=sakalci(s,.16,(70,62,64),0),tenhedef=6000,ekyakin=[((20,5),(0,0,1.25),.36),((160,8),(0,0,1.1),.5)])\n"
exec(compile(s,'is_adami','exec'))
