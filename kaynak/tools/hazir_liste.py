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
SIL+='Turuncu ağaç|Küçük mutfak tezgâhı|Gazlı fırın|Kıvrımlı kanepe|Yeşil sırt çantası|Dalda baykuş|Kemancı yengeç|Retro monitör|Palmiyeler|Külah dondurma|Çubuk dondurma|Mandalina dilimleri|Metal variller|Arbalet|Açık buzdolabı|Beyaz minibüs'.split('|')
AD.update({'Dondurma arabası':'Dondurmacı köşesi','Kırmızı kuyruklu piyano':'Siyah kuyruklu piyano','Karpuz dilimi':'Karpuzlu jöle'})
for d_,l_ in {90:'Ofis koltuğu|Turuncu ofis koltuğu|Tek kişilik yatak|Ahşap karyola|Çiçekli emaye çaydanlık|Klasik erkek ayakkabısı|Kırmızı topuklu ayakkabı|Eski bisiklet|Terk edilmiş otobüs|Yükleyici kepçe|Mobil vinç|Askerî ambulans|Oyuncak tank|Deri bar taburesi|Yuvarlak metal gözlük|Kırmızı şeytan maskesi|Kahverengi tavşan|Ev faresi|Dev kara kaplumbağası|Beyaz kartal|Altın balık|Çekirge|Nefertiti büstü|Ahşap hoparlör|Golf arabası',-90:'Yeşil şehir otobüsü|Yeşil berjer|Langırt masası|Hastane yatağı|Mor kar botu|İş botu|El radyosu|Ankesörlü telefon|Taş fırın|Perdeli beyaz pencere|Dantel perdeli pencere|Sarı şehir bisikleti|Beyaz minibüs|Uzay gemisi|Çamaşır makinesi|Eski buzdolabı|Turkuaz buzdolabı|Süslü antika büfe|Antika sekreter dolap|Camlı vitrin büfe|Viktorya şezlong|Kahverengi deri berjer|Mavi kapitone kanepe|Deri el çantası|Napolyon şapkası|Su kaplumbağası|Fok|Süslü deve|Özgürlük Heykeli|Film makinesi|İçecek otomatı|Reklam panosu|Çin tapınağı|Küçük Japon tapınağı|Arp|Elektro gitar|Basketbol potası|Anka kuşu|Otobüs durağı',180:'Veba doktoru maskesi|Tavus kuşu|Eski çelik kasa|Pullu zırhlı savaşçı|Viking zırhı'}.items():
    for a_ in l_.split('|'):YN[a_]=d_
DX.update({'Porselen maske':[90,0,0]})
for q_ in open(__file__.replace('hazir_liste.py','hazir_olcu.txt')).read().strip().split('|'):a_,v_=q_.rsplit(':',1);O[a_.strip()]=v_.strip()
TR={'Siyah yılan':'esya','Geko':'esya','Kurbağa':'esya','Kahverengi tavşan':'esya','Dikenli kertenkele':'esya','Kobra heykeli':'tas','Zombi savaşçı':'esya','Kar baykuşu':'esya','Peçeli baykuş':'esya','Kule vinç':'yapi','Okul otobüsü':'yapi','Tarla traktörü':'yapi','Dondurma arabası':'yapi','Uzay gemisi':'ucak','Yıldız gemisi':'ucak','Turuncu uzay avcısı':'ucak'}
OZEL={'p-portable_cassette_player':[dict(n=['P_portable_cassette_player_lid'],ad='Kapak açılır',t='kapak',e=[1,0,0],a=62,pv=[.0329,.019,.0137])],'o2f2f149f':[dict(n=['P_Plane.001_Door_0','P_Plane.003_Door_0'],ad='Kapı açılır',t='kapi',e=[0,1,0],a=-100,pv=[-43.5135,24.8962,10.1397])],'o573511d1':[dict(n=['P_SM_RollingDoor_Door_Bollard_0'],ad='Kepenk açılır',t='sar',o=.07,pv='UST')],'o93b22a4e':[],'p-spinning_wheel_01':[],'o781e531c':[]}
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
            if not sf or 'barrel' in s:ek(q,'Kapak kaldırılır','kay',y=[0,1,0],o=6 if bo[1]<.1 else 1.4);continue
            acik=bo[1]>bo[2]*1.05;ek(q,'Kapak kapanır' if acik else 'Kapak açılır','kapak',e=[1,0,0],a=88 if acik else -105,pv=pv)
        elif 'wheel_0' in s or s.startswith('mincart_wheel'):ek(q,'Tekerlekler döner','don',e=[1,0,0],a=1,s=2)
        elif s.startswith('minecart_wheel'):ek(q,'Tekerlekler döner','don',e=[1,0,0],a=1,s=2)
        elif re.search('hand',s) and re.search('hour|houd|minute|second',s) and 'handle' not in s:ek(q,'Saat işler','don',e=[0,0,1],a=-1 if 'hou' in s else -12 if 'min' in s else -36,s=24,pv=pv)
        elif 'fan_blades' in s:ek(q,'Pervane döner','don',e=[0,1,0],a=2,s=1.4,pv=pv)
        elif 'bucket_01_handle' in s:ek(q,'Kulp sallanır','salla',e=[1,0,0],a=50,s=2.4,pv=pv)
        elif 'needle' in s:ek(q,'İbre oynar','salla',e=[0,1,0],a=35,s=3)
        elif s.startswith('hood_stock'):
            us.add(q[0]);R.append(dict(n=[h[0] for h in n if 'hood_stock' in h[0]],ad='Kaput açılır',t='kapak',e=[1,0,0],a=-55,pv=[c[0],q[1][1]+bo[1]*.8,q[1][2]])) if not any(r['ad']=='Kaput açılır' for r in R) else 0
    if len(n)>1:
        Q=[r for r in R if re.match(r'\d+\. (kapı|çekmece)',r['ad'])]
        if len(Q)>1:
            bx={h[0]:h for h in n};m=[[(bx[r['n'][0]][1][i]+bx[r['n'][0]][2][i])/2 for i in(0,1)]for r in Q];w=mx[0]-mn[0];h_=mx[1]-mn[1]
            def kume(v,e):
                u=[]
                for x in sorted(v):
                    if not u or x-u[-1][-1]>e:u.append([x])
                    else:u[-1].append(x)
                return[sum(g)/len(g) for g in u]
            X=kume([a[0]for a in m],w*.08);Y_=kume([a[1]for a in m],h_*.06);kn_={1:[''],2:['sol','sağ'],3:['sol','orta','sağ'],4:['en sol','sol orta','sağ orta','en sağ']};st_={1:[''],2:['alt','üst'],3:['alt','orta','üst']}
            for r,a in zip(Q,m):
                xi=min(range(len(X)),key=lambda i:abs(X[i]-a[0]));yi=min(range(len(Y_)),key=lambda i:abs(Y_[i]-a[1]));p=(kn_.get(len(X)) or [f'{i+1}.' for i in range(len(X))])[xi];y=(st_.get(len(Y_)) or [f'{len(Y_)-i}. sıra' for i in range(len(Y_))])[yi];t='kapı' if 'kapı' in r['ad'] else 'çekmece';ad=' '.join(q for q in(y,p,t,'açılır') if q);r['ad']=ad[0].upper().replace('I','I')+ad[1:]
            g={}
            for r in Q:
                g[r['ad']]=g.get(r['ad'],0)+1
                if g[r['ad']]>1:r['ad']=r['ad'].replace(' açılır',f" {g[r['ad']]} açılır")
    return R
K_={'Süslü dış kapı':('#3a3a3a',[('Kapı açılır','kapi','sol',.28,.005,.725,.86,1,2,0)]),
'Uzay üssü kapısı':('#23262b',[('Sol kanat kayar','surgu','sol',.285,.075,.5,.77,.4,2,0),('Sağ kanat kayar','surgu','sag',.5,.075,.715,.77,.4,2,0)]),
'Metal soyunma dolabı':('#3c4245',[('Sağ üst kapı açılır','kapi','sag',.54,.70,.955,.97,.05,1,0),('Sol orta kapı açılır','kapi','sol',.06,.395,.465,.68,.05,1,1),('Sağ orta kapı açılır','kapi','sag',.54,.395,.955,.68,.05,1,1),('Sol alt kapı açılır','kapi','sol',.06,.075,.465,.385,.05,1,1),('Sağ alt kapı açılır','kapi','sag',.54,.075,.955,.385,.05,1,1)]),
'Aynalı gardırop':('#5a3626',[('Büyük kapı açılır','kapi','sag',.365,.2,.955,.965,.08,1,1),('Küçük kapı açılır','kapi','sol',.045,.21,.325,.58,.08,1,1),('Sol çekmece açılır','cekmece','',.05,.09,.325,.185,.75,0,0),('Sağ çekmece açılır','cekmece','',.37,.09,.95,.185,.75,0,0)]),
'Yeşil büfe':('#24382f',[('Üst sol kapı açılır','kapi','sol',.05,.63,.335,.95,.06,1,1),('Üst sağ kapı açılır','kapi','sag',.665,.63,.95,.95,.06,1,1),('Alt sol kapı açılır','kapi','sol',.05,.07,.335,.37,.06,1,1),('Alt sağ kapı açılır','kapi','sag',.665,.07,.95,.37,.06,1,1)]),
'Lavabo dolabı':('#8a6a4c',[('Sol kapı açılır','kapi','sol',.03,.12,.315,.81,.08,1,1),('Orta kapı açılır','kapi','sag',.32,.12,.6,.81,.08,1,1),('Üst çekmece açılır','cekmece','',.625,.575,.98,.8,.7,0,0),('Orta çekmece açılır','cekmece','',.625,.345,.98,.56,.7,0,0),('Alt çekmece açılır','cekmece','',.625,.12,.98,.33,.7,0,0)]),
'Aynalı antika gardırop':('#6b4630',[('Sol kapı açılır','kapi','sol',.085,.23,.495,.79,.13,1,1),('Sağ kapı açılır','kapi','sag',.5,.23,.925,.79,.13,1,1),('Sol çekmece açılır','cekmece','',.085,.055,.49,.21,.75,0,0),('Sağ çekmece açılır','cekmece','',.51,.055,.925,.21,.75,0,0)]),
'Antika sekreter dolap':('#4a2418',[('Üst sol kapı açılır','kapi','sol',.1,.585,.497,.965,.06,1,2),('Üst sağ kapı açılır','kapi','sag',.5,.585,.9,.965,.06,1,2),('Çekmece açılır','cekmece','',.1,.32,.9,.395,.7,0,0),('Alt sol kapı açılır','kapi','sol',.1,.055,.497,.305,.05,1,1),('Alt sağ kapı açılır','kapi','sag',.5,.055,.9,.305,.05,1,1)]),
'Camlı vitrin büfe':('#7a4c30',[('Üst sol kapı açılır','kapi','sol',.02,.365,.29,.965,.13,1,3),('Üst sağ kapı açılır','kapi','sag',.71,.365,.98,.965,.13,1,3),('Alt sol kapı açılır','kapi','sol',.02,.03,.29,.34,.12,1,1),('Alt sağ kapı açılır','kapi','sag',.71,.03,.98,.34,.12,1,1),('Üst çekmece açılır','cekmece','',.31,.245,.69,.345,.7,0,0),('Orta çekmece açılır','cekmece','',.31,.135,.69,.235,.7,0,0),('Alt çekmece açılır','cekmece','',.31,.025,.69,.125,.7,0,0)]),
'Ahşap televizyon dolabı':('#b98a55',[(f'{i+1}. kapı açılır','kapi','sol' if i%2==0 else 'sag',.25*i+.004,.285,.25*i+.246,.985,.05,1,1) for i in range(4)]),
'Televizyon ünitesi':('#d9d4cc',[('Sol çekmece açılır','cekmece','',.006,.04,.283,.5,.7,0,0),('Orta çekmece açılır','cekmece','',.287,.04,.568,.5,.7,0,0),('Sağ çekmece açılır','cekmece','',.574,.04,.994,.82,.7,0,0)]),
'Gri buzdolabı':('#e9eef0',[('Üst kapı açılır','kapi','sag',.0,.69,1,1,.13,1,1),('Alt kapı açılır','kapi','sag',.0,.02,1,.683,.13,1,3)]),
'Turkuaz buzdolabı':('#e9eef0',[('Üst kapı açılır','kapi','sag',.03,.567,.97,.852,.12,1,1),('Alt kapı açılır','kapi','sag',.03,.02,.97,.56,.12,1,3)]),
'Eski buzdolabı':('#dfe3e2',[('Kapı açılır','kapi','sag',.0,.06,1,1,.2,1,3)]),
'Antika çelik kasa':('#33373a',[('Kapı açılır','kapi','sag',.12,.25,.86,.945,.16,1,1)]),
'Eski çelik kasa':('#3c3f38',[('Kapı açılır','kapi','sag',.1,.09,.87,.91,.34,1,1)]),
'Mikrodalga fırın':('#a9a7a0',[('Kapak açılır','kapi','sol',.055,.09,.725,.96,.07,1,0)]),
'Çamaşır makinesi':('#8d9498',[('Kapak açılır','kapi','sol',.235,.32,.79,.83,.12,1,0)]),
'Çekmeceli çalışma masası':('#6e4d33',[(f'{a} {b} çekmece açılır','cekmece','',x0,y0,x0+.225,y1,.7,0,0) for a,x0 in(('Sol',.045),('Sağ',.735)) for b,y0,y1 in(('üst',.69,.895),('orta',.47,.675),('alt',.26,.455))]+[('Orta çekmece açılır','cekmece','',.335,.75,.665,.97,.6,0,0)]),
'Çekmeceli ofis masası':('#cfcfcf',[('Üst çekmece açılır','cekmece','',.725,.605,.975,.815,.75,0,0),('Orta çekmece açılır','cekmece','',.725,.355,.975,.595,.75,0,0),('Alt çekmece açılır','cekmece','',.725,.105,.975,.345,.75,0,0)]),
'Ortaçağ sandığı':('#4d3524',[('Kapak açılır','sandik','',0,.63,1,1,1,0,0)]),'Ahşap hazine sandığı':('#7a5636',[('Kapak açılır','sandik','',0,.595,1,1,1,0,0)]),'Oymalı sandık':('#5d4a30',[('Kapak açılır','sandik','',0,.7,1,1,1,1,0)])}
TUM={'Sığınak kapısı':'sol','Ferforje bahçe kapısı':'sol','Mor kapı kanadı':'sag','Kemerli ahşap kapı':'sol'}
# sergi zemini gibi modele ait olmayan yüzeyler (malzeme adının başı)
AT={'Ekskavatör':['lambert1'],'Ev robotu':['M_Suelo'],'Buharlı lokomotif':['boden']}
# önü ters ya da yan duran modeller (levhada tek tek bakıldı): düşeyde ek dönüş
YON={'Turuncu kas arabası': 180, 'Klasik sedan': 180, 'Sarı motosiklet': 180, 'Pervaneli küçük uçak': 180, 'BMX bisiklet': 180, 'Eski bisiklet': 180, 'Forklift': -90, 'Uçan kelebek': -90, 'Kral kelebeği': -90, 'Kanatlı ejderha': -90, 'Uçan kartal': -90, 'Beyaz kartal': 90, 'Su kaplumbağası': 180, 'Çekirge': 180}
YON['Gümüş spor araba']=-13
# iskelet artık önü +z bilir; uçanlarda eski ek dönüş geri alındı
for a,b in{'Beyaz kartal':90,'Kanatlı ejderha':90,'Uçan kartal':90,'Uçan kelebek':90,'Kral kelebeği':-90,'Kırmızı papağan':-45}.items():YON[a]=YON.get(a,0)+b
# tekerleği kendiliğinden bulunamayanlar: [önden uzaklık, yarıçap] boyun oranı
AY={'Beyaz robot':{'kol':[]},'Goblin':{'kol': [['l', [0.67, 0.65, 0.5], [0.75, 0.54, 0.49]], ['r', [0.134, 0.69, 0.36], [0.1, 0.55, 0.32]]]},'Kaplan': [[0.62, 0, 0.56], [0.35, 0, 0.66], [0.62, 0, 0.49], [0.35, 0.08, 0.365]], 'Leopar': [[0.6, 0, 0.85], [0.2, 0.37, 0.98], [0.68, 0.49, 0.28], [0.45, 0.35, 0.3]], 'Cehennem kurdu': [[0.6, 0.04, 0.88], [0.2, 0.65, 0.97], [0.7, 0.2, 0.02], [0.4, 0.08, 0.11]], 'Kırmızı papağan': 0.66, 'Tavus kuşu': 0.72, 'Kuş': 0.6, 'Yeşil T-Rex': [[0.6, 0, 0.72], [0.35, 0.06, 0.32]], 'Anka kuşu': 'u', 'Kızıl anka': 'u', 'Bal arısı': 'b', 'Uçan kelebek': 'b', 'Kral kelebeği': 'b', 'Beyaz kartal': 'b', 'Kanatlı ejderha': 'u', 'Uçan kartal': 'u'}
TK={'Sarı mopet': [[0.072, 0.06], [0.697, 0.125]], 'Elektrikli scooter': [[0.108, 0.108], [0.885, 0.108]], 'Sarı şehir bisikleti': [[0.199, 0.198], [0.791, 0.198]],'Alevli kas arabası': [[0.197, 0.07], [0.785, 0.07]], 'Çizgi film kamyonu': [[0.18, 0.049], [0.663, 0.049], [0.805, 0.049]], 'Sarı taksi': [[0.172, 0.075], [0.781, 0.075]]}
S=[]
for x in L:
    if x['ad'] in SIL:continue
    b=B[x['i']];tr='tren' if re.search('lokomotif|tramvay|vagon',x['ad'].lower()) else 'tank' if x['ad']=='Ekskavatör' else x['t'];tr={'human':'insan'}.get(tr,tr);tr={'Oturan kedi':'esya','Avrupa ejderhası':'esya','Kanatlı ejderha':'kus','Bal arısı':'kus',**TR}.get(x['ad'],tr);e=dict(i=x['i'],ad=AD.get(x['ad'],x['ad']),g='insan' if x['ad'] in('Ev robotu','Sarı robot') else x['g'],t=tr,y=x['y'],l=x['l'],k=x['k'],asil=x['asil'],kb=b['kb'],v=2)
    d=DX.get(x['ad']) or ([0,YN[x['ad']],0] if YN.get(x['ad']) else None)
    if YON.get(e['ad']):d=d or [0,0,0];d=[d[0],(d[1]+YON[e['ad']]+180)%360-180,d[2]];e['yd']=1
    if d:e['d']=d
    if x['i'].startswith('p-'):e['h']=round(b['b'][1][1]-b['b'][0][1],4)
    else:
        o=O.get(x['ad'],'y2.05' if x['g']=='kapi' else 'y1.8');e['h']=float(o[1:]);
        if o[0]!='y':e['he']=o[0]
    p=par(b)
    if x['ad'] in K_:e['ic'],e['kes']=K_[x['ad']];p=[]
    if e['ad'] in TUM:e['tum']=TUM[e['ad']];p=[]
    for r in p:
        if r.get('pv')=='UST':
            h=next(h for h in b['n'] if h[0]==r['n'][0]);r['pv']=[(h[1][0]+h[2][0])/2,h[2][1],(h[1][2]+h[2][2])/2]
    if e['ad'] in TK:e['tk']=TK[e['ad']]
    if e['ad'] in AY:e['ay']=AY[e['ad']]
    if e['ad'] in AT:e['at']=AT[e['ad']]
    if e['ad']=='Buharlı lokomotif':e['h']=24.0
    if p:e['p']=p
    S.append(e)
json.dump(S,open(D+'/liste.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(S),'model;',sum('p' in x or 'kes' in x or 'tum' in x for x in S),'oynayan');
for x in S:
    if 'p' in x:print(x['ad'],[(p['ad'],len(p['n'])) for p in x['p']])
