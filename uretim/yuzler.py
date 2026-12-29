# Her kişiye kendi yüzü: MakeHuman baş biçimleri. '*' = sol+sağ, 'E/' = ifade
def ac(d):
    o={}
    for k,w in d.items():
        k=k.replace('E/','expression/units/caucasian/')
        if '*' in k:
            for t in(('left','right') if 'units' in k else('l','r')): o[k.replace('*',t)]=w
        else: o[k]=w
    return o
h,n,c,m,y,e,f=('head/head-','nose/nose-','chin/chin-','mouth/mouth-','cheek/*-cheek-','eyes/*-eye-','forehead/forehead-')
GUL={'E/mouth-corner-puller':.30,'E/mouth-elevation':.10}
def Y(ek=None,g=0.,**k):
    d={a:b*g for a,b in GUL.items()} if g else {}
    d.update(ek or {})
    d.setdefault('eyes/*-eye-height2-incr',.35);d.setdefault('E/eyebrows-*-up',.10);d.pop('eyes/*-eye-height2-decr',0);return ac(d)
YUZ={
'saha_hakem':Y({h+'rectangular':.7,n+'hump-incr':.55,n+'scale-vert-incr':.35,n+'width1-decr':.4,c+'height-incr':.45,y+'bones-incr':.5,e+'trans-in':.25,m+'scale-horiz-decr':.2,'eyebrows/eyebrows-angle-up':.4},.3),
'saha_yardimci':Y({h+'square':.6,n+'curve-concave':.6,n+'scale-horiz-incr':.4,n+'point-up':.4,c+'width-incr':.7,c+'cleft-incr':.5,e+'trans-out':.35,m+'lowerlip-volume-incr':.4,'eyebrows/eyebrows-trans-down':.4},.5),
'saha_direktor':Y({h+'fat-incr':.55,'neck/neck-double-incr':.75,n+'volume-incr':.45,n+'point-width-incr':.5,n+'hump-incr':.4,y+'volume-incr':.35,y+'trans-down':.4,e+'bag-incr':.7,e+'eyefold-angle-down':.5,m+'laugh-lines-in':.7,f+'temple-decr':.3,'ears/*-ear-scale-incr':.4,h+'age-incr':.3,'eyebrows/eyebrows-trans-down':.35}),
'saha_kameraman':Y({h+'round':.8,h+'fat-incr':.35,n+'scale-vert-decr':.45,n+'point-width-incr':.6,n+'flaring-incr':.4,y+'volume-incr':.6,c+'prominent-decr':.4,e+'height2-decr':.3,e+'trans-out':.2,m+'scale-horiz-incr':.3},.7),
'saha_guvenlik':Y({h+'square':.8,c+'width-incr':.8,c+'bones-incr':.5,n+'width2-incr':.6,n+'compression-compress':.45,e+'scale-decr':.35,f+'nubian-incr':.35,'neck/neck-scale-horiz-incr':.4,'eyebrows/eyebrows-angle-down':.5,'eyebrows/eyebrows-trans-down':.5,m+'angles-down':.3}),
'saha_fotografci':Y({h+'oval':.6,n+'greek-incr':.4,n+'scale-depth-incr':.4,c+'prominent-incr':.3,y+'inner-decr':.4,e+'height2-decr':.2,m+'upperlip-height-incr':.3},.3),
'saha_toplayici':Y({h+'oval':.4,h+'age-decr':.5,n+'scale-vert-decr':.4,n+'point-up':.5,e+'scale-incr':.35,'ears/*-ear-wing-incr':.6,c+'width-decr':.4,m+'lowerlip-volume-incr':.3},.6),
'saha_saglikci':Y({h+'oval':.6,n+'point-up':.4,n+'width1-decr':.3,y+'bones-incr':.5,e+'corner2-up':.4,m+'upperlip-volume-incr':.3,m+'scale-horiz-incr':.2,c+'width-decr':.25},.8),
'polis_erkek':Y({h+'rectangular':.5,c+'width-incr':.7,c+'cleft-incr':.6,n+'greek-incr':.5,n+'width2-decr':.3,y+'bones-incr':.6,e+'height2-decr':.2,'eyebrows/eyebrows-trans-down':.3,m+'scale-horiz-incr':.25}),
'polis_kadin':Y({h+'square':.35,c+'width-incr':.35,n+'greek-incr':.4,n+'scale-vert-incr':.2,y+'bones-incr':.65,e+'trans-in':.2,m+'lowerlip-volume-incr':.35,'eyebrows/eyebrows-angle-up':.35},.3),
'saglikci':Y({h+'invertedtriangular':.5,n+'curve-convex':.6,n+'width1-decr':.4,c+'width-decr':.3,e+'scale-incr':.2,e+'corner2-down':.35,m+'scale-horiz-incr':.25,'ears/*-ear-wing-incr':.3},.8),
'doktor':Y({h+'oval':.5,n+'hump-incr':.3,n+'scale-vert-incr':.25,y+'bones-incr':.5,y+'volume-decr':.25,e+'height2-decr':.15,m+'laugh-lines-in':.4,m+'upperlip-volume-decr':.2,c+'height-incr':.25},.6),
'itfaiyeci':Y({h+'rectangular':.7,c+'height-incr':.5,c+'cleft-incr':.4,n+'width2-incr':.35,n+'hump-incr':.25,n+'compression-uncompress':.3,e+'trans-out':.25,f+'nubian-incr':.25,m+'scale-horiz-incr':.4},.4),
'yasli_adam':Y({h+'rectangular':.3,n+'hump-incr':.25,n+'point-down':.25,n+'scale-vert-incr':.2,y+'volume-decr':.55,e+'bag-incr':.8,e+'eyefold-angle-down':.6,'ears/*-ear-scale-incr':.7,'ears/*-ear-lobe-incr':.5,c+'prominent-incr':.3,m+'upperlip-volume-decr':.15},.5),
'yasli_kadin':Y({h+'round':.5,n+'volume-incr':.35,n+'point-width-incr':.35,y+'volume-incr':.3,e+'bag-incr':.6,e+'eyefold-angle-down':.5,c+'prominent-incr':.3,m+'upperlip-volume-decr':.4,'neck/neck-double-incr':.4},.7),
'is_adami':Y({h+'oval':.6,n+'greek-incr':.7,n+'scale-depth-incr':.2,c+'prominent-incr':.45,y+'bones-incr':.6,y+'inner-decr':.4,e+'trans-in':.2,m+'scale-vert-decr':.2,'eyebrows/eyebrows-angle-up':.2},.2),
'is_kadini':Y({h+'diamond':.5,n+'scale-horiz-decr':.3,n+'point-up':.25,y+'bones-incr':.7,e+'corner2-up':.6,e+'scale-incr':.2,m+'upperlip-volume-incr':.4,m+'lowerlip-volume-incr':.4,c+'prominent-incr':.25},.4),
'isci':Y({h+'square':.6,n+'flaring-incr':.6,n+'width3-incr':.5,n+'base-down':.4,c+'width-incr':.4,y+'bones-incr':.4,e+'scale-decr':.25,e+'bag-incr':.4,f+'scale-vert-decr':.4,m+'laugh-lines-in':.5}),
'esnaf':Y({h+'round':.7,h+'fat-incr':.45,'neck/neck-double-incr':.6,n+'volume-incr':.6,n+'point-width-incr':.5,y+'volume-incr':.6,e+'eyefold-angle-down':.4,m+'laugh-lines-in':.4},.9),
'turist':Y({h+'oval':.5,n+'point-up':.6,n+'width2-decr':.4,n+'scale-vert-decr':.2,c+'prominent-incr':.3,c+'height-incr':.3,e+'trans-out':.2,f+'scale-vert-incr':.4,y+'volume-decr':.2},.8),
'kurye':Y({h+'triangular':.3,n+'curve-convex':.4,n+'point-width-decr':.3,c+'width-decr':.3,e+'corner2-up':.3,'eyebrows/eyebrows-trans-up':.3,m+'cupidsbow-incr':.4},.4),
'plaj_erkek':Y({h+'square':.4,c+'width-incr':.45,c+'cleft-incr':.5,n+'width1-decr':.3,n+'scale-vert-decr':.15,y+'bones-incr':.7,e+'height2-decr':.15,m+'lowerlip-volume-incr':.35},.7),
}
T=[{h+'round':.6,n+'point-up':.5},{h+'rectangular':.6,n+'hump-incr':.6},{h+'oval':.6,y+'bones-incr':.6},{h+'square':.7,c+'width-incr':.6,n+'width2-incr':.5},{h+'fat-incr':.6,n+'volume-incr':.5},{h+'diamond':.5,e+'corner2-up':.5},{h+'invertedtriangular':.5,n+'curve-convex':.5},{h+'round':.4,n+'scale-vert-decr':.5,e+'scale-incr':.3},{h+'rectangular':.4,c+'height-incr':.5,n+'greek-incr':.5}]
for i,d in enumerate(T): YUZ[f'taraftar{i}']=YUZ[f'taraftar{i+1}'] if 0 else Y(d,.8)
YUZ['taraftar9']=Y(T[3],.6)
