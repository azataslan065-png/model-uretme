# Hazır model listesi: yön, gerçek ölçü, oynayan parçalar. python3 tools/hazir_liste.py <işlenmiş klasör>
import json,sys,re
D=sys.argv[1];L=json.load(open('/home/claude/model-uretme/kaynak/tools/hazir/liste.json'));B={b['i']:b for b in json.load(open(D+'/bilgi.json'))['B']}
SIL='Çizgi film helikopteri|Eski üniformalı asker|Kuyruklu piyano|Seramik vazo|Örümcek|Geyik böceği|Akrobasi uçağı|Yürüyen robot'.split('|')
AD={'Askerî kamyon':'Zırhlı araç','Doru at':'Beyaz at','Güneş kalkanı':'Antik bronz kalkan','Mor kapı':'Mor kapı kanadı','Kahverengi köpek':'Labrador'}
Y={90:'Turuncu kas arabası|Yarış arabası|Gümüş spor araba|Kasalı arazi aracı|Eski arazi aracı|Elektrikli scooter|Uzun yol motosikleti|Çift motorlu yolcu uçağı|Askerî helikopter|Yük gemisi|Üç çekmeceli komodin|Yavru köpek|Zürafa|İnek|Yeşil T-Rex|Kambur balina|At nalı yengeci|Mor kapı|Kemerli ahşap kapı|Ferforje bahçe kapısı|Uzay üssü kapısı|Ağır robot|Büyük yelkenli gemi',
-90:'Antika araba|Eski ambulans|Pizza kamyoneti|Kamyon dorsesi|Yeşil büfe|Aynalı şifonyer|Köpek|Oturan kedi|Leopar|Tilki|Gergedan|Yeşilbaş ördek|Tavuk|Kral kelebeği|Buharlı lokomotif|Eski tramvay|Kırmızı tramvay',180:'Klasik motosiklet|Kaplan|Velociraptor|Triceratops'}
YN={a:k for k,v in Y.items() for a in v.split('|')};DX={'Kahverengi köpek':[-90,0,0],'Klasik gitar':[90,0,0],'At nalı yengeci':[-90,90,0],'Zürafa':[0,45,0],'Yeşil T-Rex':[0,52,0]}
if len(sys.argv)>2:
    for a,v in json.load(open(sys.argv[2])).items():YN[a]=v
# gerçek ölçü (m): boy y, uzunluk z, en x
O={'Turuncu kas arabası':'z4.9','Antika araba':'z4.6','Klasik sedan':'z4.1','Kırmızı spor araba':'z4.5','Siyah konsept araba':'z4.6','Arazi aracı':'z4.7','Yarış arabası':'z4','Gümüş spor araba':'z4.8','Alevli kas arabası':'z4.9','Eski ambulans':'z5.3','Kasalı arazi aracı':'z5.5','Eski arazi aracı':'z5.5','Tanker kamyon':'z6','Çizgi film kamyonu':'z5.5','Ekskavatör':'y4.5','Pizza kamyoneti':'z6','Kamyon dorsesi':'z13.6','Askerî kamyon':'z6.5','Sarı motosiklet':'z2.1','Klasik motosiklet':'z2.1','Sarı mopet':'z1.7','Elektrikli scooter':'z1.1','Uzun yol motosikleti':'z2.3','Çift kanatlı eski uçak':'x12','Pervaneli küçük uçak':'x11','Oyuncak uçak':'x.4','Roket uçak':'z9','Çift motorlu yolcu uçağı':'z11','Askerî helikopter':'z13','Viking teknesi':'z8.8','Kürekli sandal':'z3.6','Buharlı yolcu gemisi':'z33','Yelkenli viking gemisi':'z22','Korsan gemisi':'z32','Yük gemisi':'z90','Sahil güvenlik botu':'z8','Römorkör':'z28','Buharlı lokomotif':'z40','Dizel lokomotif':'z16','Eski tramvay':'z8','Kırmızı tramvay':'z15','Maden vagonu':'y1.3','Yük vagonu':'z14','Kraliyet tacı':'y.22','Altın taç':'y.16','Mücevherli taç':'y.12','Defne tacı':'y.18','Çiçekli taç':'x.2','Garaj kepengi':'y3.6','Uzay üssü kapısı':'y3.4','Kale kapısı':'y9','Ferforje bahçe kapısı':'y1.6','Süslü dış kapı':'y2.7','Camlı giriş kapısı':'y2.4','Metal soyunma dolabı':'y1.8','Yeşil büfe':'y2.1','Aynalı gardırop':'y2','Köşe dolabı':'y2.1','Üç çekmeceli komodin':'y.75','Lavabo dolabı':'y1.1','Aynalı şifonyer':'y1.5','Camlı vitrin':'y2.2','Yavru köpek':'y.35','Kahverengi köpek':'z.8','Shiba köpeği':'y.55','Köpek':'y.75','Oturan kedi':'y.45','Eyerli at':'y2.1','Doru at':'y2.1','Kaplan':'y1.05','Leopar':'z2.1','Boz ayı':'y1.5','Tilki':'z1.1','Fil':'y3.1','Gergedan':'y1.7','Zürafa':'y5','İnek':'y1.5','Çizgi film zebrası':'y1.5','Velociraptor':'y1.7','Yeşil T-Rex':'y5','T-Rex':'y4.5','Kükreyen T-Rex':'y5','Triceratops':'y3','Yeşilbaş ördek':'y.45','Tavuk':'y.45','Kuş':'y.5','Kaplan köpek balığı':'z4','Büyük beyaz köpek balığı':'z5','Tatlı su balığı':'z.25','Balina':'z15','Kambur balina':'z14','Uçan kelebek':'x.1','Kral kelebeği':'y.08','Akrep':'z.12','At nalı yengeci':'z.5','Bal arısı':'z.03','Kanatlı ejderha':'x12','Avrupa ejderhası':'y6','Savaş robotu':'y1.9','Ağır robot':'y1.9','Beyaz robot':'y1.8','Ev robotu':'y.5','Sarı robot':'y1.6','Altın borulu gramofon':'y.7','Duvar piyanosu':'x1.5','Klasik gitar':'y1','Davul':'y.45','Keman':'y.6','Eski ahşap ev':'y4.5','Japon evi':'y8','Ortaçağ kulesi':'y14','Taş konak':'y10','Saz çatılı köy evleri':'y5','Japon kalesi':'y28','Kapalı şövalye miğferi':'y.35','Güneş kalkanı':'y.9','Altın kabzalı kılıç':'x1.1','Okçu miğferi':'y.28'}
OZEL={'p-portable_cassette_player':[dict(n=['P_portable_cassette_player_lid'],ad='Kapak açılır',t='kapak',e=[1,0,0],a=62,pv=[.0329,.019,.0137])],'o2f2f149f':[dict(n=['P_Plane.001_Door_0','P_Plane.003_Door_0'],ad='Kapı açılır',t='kapi',e=[0,1,0],a=-100,pv=[-43.5135,24.8962,10.1397])],'o573511d1':[dict(n=['P_SM_RollingDoor_Door_Bollard_0'],ad='Kepenk açılır',t='kay',y=[0,1,0],o=.82)],'o93b22a4e':[],'p-spinning_wheel_01':[]}
def par(b):
    if b['i'] in OZEL:return OZEL[b['i']]
    n=b['n'];R=[];mn,mx=b['b'];C=[(a+c)/2 for a,c in zip(mn,mx)];us=set()
    def ek(q,ad,t,**k):
        if q[0] in us:return
        us.add(q[0]);yan=[]
        hb=[min(v)for v in zip(q[1])],0
        for h in n: # kulp, menteşe: parçanın içinde ya da hemen önünde duruyorsa onunla oynar
            if h[0] in us or not re.search(r'handle|hinge|knob|(?<!c)lock|plate|latch|Window Frame|Sweep|Glass',h[0],re.I) or re.search('door_frame',h[0],re.I):continue
            c=[(a+d)/2 for a,d in zip(h[1],h[2])];pay=[max(.03,(d-a)*.08)for a,d in zip(q[1],q[2])]
            if all(a-p<=v<=d+p for a,d,v,p in zip(q[1],q[2],c,pay)):yan.append(h[0]);us.add(h[0])
        R.append(dict(n=[q[0]]+yan,ad=ad,t=t,**k))
    sayac={}
    def no(a):sayac[a]=sayac.get(a,0)+1;return a if sayac[a]==1 else f'{a} {sayac[a]}'
    top={}
    for q in n:
        s=q[0][2:].lower();k='' if s.endswith('_body') else 'cek' if re.search(r'drawer\d|drawer_\d|drawer$',s) or b['i']=='p-gothiccommode_01' else '' if 'minecart_door' in s else 'kapi' if re.search(r'door|gate_(left|right)',s) and not re.search('frame|handle|sweep|plate|lock|lower|graff|rollers|front',s) else 'kapak' if re.search('lid$|lid_|screen$',s) and 'hinge' not in s else '';q.append(k);top[k]=top.get(k,0)+1
    kn=0
    for q in sorted(n,key=lambda q:(-round(q[2][1],1),q[1][0])):
        s=q[0][2:].lower();c=[(a+d)/2 for a,d in zip(q[1],q[2])];bo=[d-a for a,d in zip(q[1],q[2])];pv=q[3];k=q[5];ph=b['i'].startswith('p-') or min(abs(pv[0]-q[1][0]),abs(pv[0]-q[2][0]))<bo[0]*.08;sf=any(abs(v)>1e-6 for v in pv)
        if k=='kapi':
            sol=(pv[0]<c[0]) if ph and sf else c[0]<=C[0] if top['kapi']>1 else True
            x=pv[0] if ph and sf else (q[1][0] if sol else q[2][0]);z=pv[2] if ph and sf else c[2]
            if bo[2]>bo[0]: # yandan duran kapı kanadı
                ek(q,no('Kapı')+' açılır','kapi',e=[0,1,0],a=95,pv=[c[0],c[1],q[1][2]]);continue
            if sf and abs(pv[0]-c[0])<bo[0]*.1 and pv[1]<c[1]:ek(q,'Kapak açılır','kapak',e=[1,0,0],a=86,pv=pv);continue
            kn+=1;ek(q,('Kapı' if top['kapi']==1 else f'{kn}. kapı')+' açılır','kapi',e=[0,1,0],a=-105 if sol else 105,pv=[x,c[1],z])
        elif k=='cek':
            kn+=1;ek(q,('Çekmece' if top['cek']==1 else f'{kn}. çekmece')+' açılır','kay',y=[0,0,1],o=.62)
        elif k=='kapak':
            if b['i'] in('p-tea_set_01','p-metal_trash_can'):continue
            if not sf or 'barrel' in s:ek(q,'Kapak açılır','kay',y=[0,1,0],o=6 if bo[1]<.1 else 1.4);continue
            acik=bo[1]>bo[2]*1.05;ek(q,'Kapak kapanır' if acik else 'Kapak açılır','kapak',e=[1,0,0],a=88 if acik else -105,pv=pv)
        elif 'wheel_0' in s or s.startswith('mincart_wheel'):ek(q,'Tekerlekler döner','don',e=[1,0,0],a=1,s=2)
        elif s.startswith('minecart_wheel'):ek(q,'Tekerlekler döner','don',e=[1,0,0],a=1,s=2)
        elif re.search('hand',s) and re.search('hour|houd|minute|second',s) and 'handle' not in s:ek(q,'Saat işler','don',e=[0,0,1],a=-1 if 'hou' in s else -12 if 'min' in s else -36,s=24,pv=pv)
        elif 'fan_blades' in s:ek(q,'Pervane döner','don',e=[0,1,0],a=2,s=1.4,pv=pv)
        elif 'bucket_01_handle' in s:ek(q,'Kulp sallanır','salla',e=[1,0,0],a=50,s=2.4,pv=pv)
        elif 'needle' in s:ek(q,'İbre oynar','salla',e=[0,1,0],a=35,s=3)
        elif s.startswith('hood_stock'):
            us.add(q[0]);R.append(dict(n=[h[0] for h in n if 'hood_stock' in h[0]],ad='Kaput açılır',t='kapak',e=[1,0,0],a=-55,pv=[c[0],q[1][1]+bo[1]*.8,q[1][2]])) if not any(r['ad']=='Kaput açılır' for r in R) else 0
    return R
S=[]
for x in L:
    if x['ad'] in SIL:continue
    b=B[x['i']];tr='tren' if re.search('lokomotif|tramvay|vagon',x['ad'].lower()) else 'tank' if x['ad']=='Ekskavatör' else x['t'];tr={'human':'insan'}.get(tr,tr);tr={'Oturan kedi':'esya','Avrupa ejderhası':'esya','Kanatlı ejderha':'kus','Bal arısı':'kus'}.get(x['ad'],tr);e=dict(i=x['i'],ad=AD.get(x['ad'],x['ad']),g='insan' if x['ad'] in('Ev robotu','Sarı robot') else x['g'],t=tr,y=x['y'],l=x['l'],k=x['k'],asil=x['asil'],kb=b['kb'],v=2)
    d=DX.get(x['ad']) or ([0,YN[x['ad']],0] if YN.get(x['ad']) else None)
    if d:e['d']=d
    if x['i'].startswith('p-'):e['h']=round(b['b'][1][1]-b['b'][0][1],4)
    else:
        o=O.get(x['ad'],'y2.05' if x['g']=='kapi' else 'y1.8');e['h']=float(o[1:]);
        if o[0]!='y':e['he']=o[0]
    p=par(b)
    if p:e['p']=p
    S.append(e)
json.dump(S,open(D+'/liste.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(S),'model;',sum('p' in x for x in S),'oynayan');
for x in S:
    if 'p' in x:print(x['ad'],[(p['ad'],len(p['n'])) for p in x['p']])
