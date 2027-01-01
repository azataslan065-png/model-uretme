from can import *
def kemik_dizi(S,ek,bas_uc,cene,ceneuc):
    """ek: [(ad, üst, dizin başı, dizin ucu)]"""
    return [(a,u,orta(S,i),orta(S,j)) for a,u,i,j in ek]+[('Cene','Bas',A(*cene),A(*ceneuc))]
def iki(p):
    """iki ayaklı arkozor: kalça yüksekliği H=1 birimde tasarlanır, sonra ölçeklenir"""
    def g():
        H=p['H'];tb,bo,bb,kt,bk,kk=p.get('tb',1),p.get('bo',1),p.get('bb',1),p.get('kuy',1),p.get('bac',1),p.get('kol',1);gk=p.get('gk',1);eg=p.get('eg',0.);bl=p.get('boyl',1.)
        S=[(2.30*kt,.93,.007,.008,.008),(1.85*kt,.90,.020,.024,.024),(1.35*kt,.895,.040,.047,.050),(.92*kt,.915,.060*gk,.072,.085),(.50*kt,.95,.085*gk,.11,.15*tb),(.20,.985,.118*gk,.155,.20*tb),(-.06,1.0,.135*gk,.165,.215*tb),(-.36,.995+eg*.3,.152*gk,.16*tb,.25*tb),(-.68,.985+eg*.68,.142*gk,.155*tb,.265*tb),(-.90,1.01+eg*.95,.108*gk,.135,.20*tb)]
        y,z=-.90,1.01+eg*.95;nb=[(-.13,.10,.082,.10,.125),(-.10,.15,.066,.078,.088),(-.07,.17,.058,.066,.070),(-.075,.13,.058,.060,.066)]
        for dy,dz,w,hu,hd in nb: y+=dy*bo*p.get('by',1);z+=dz*bo*bl;S.append((y,z,w*p.get('bok',1),hu*p.get('bok',1),hd*p.get('bok',1)))
        y0,z0=S[-1][:2];b=p['bas'];Bs=[(y0+.03,z0+.005,.055*b[1]*1.02,.055*b[2],.055*b[2]),(y0-.07*b[0],z0+.018,.066*b[1],.068*b[2],.058*b[2]),(y0-.17*b[0],z0+.012,.064*b[1],.068*b[2],.050*b[2]),(y0-.29*b[0],z0-.006,.047*b[1],.056*b[2]*b[3],.040*b[2]),(y0-.41*b[0],z0-.024,.036*b[1],.044*b[2]*b[3],.030*b[2]),(y0-.50*b[0],z0-.036,.021*b[1],.027*b[2]*b[3],.020*b[2])]
        cz=lambda yy:np.interp(-np.asarray(yy)/H,[-(y0-.02),-(y0-.17*b[0]),-(y0-.50*b[0])],[z0-.052*b[2],z0-.044*b[2],z0-.055*b[2]-.002])*H
        Cs=[(y0-.03*b[0],z0-.066*b[2],.050*b[1],.036*b[2],.030*b[2]),(y0-.17*b[0],z0-.066*b[2],.050*b[1],.034*b[2],.030*b[2]),(y0-.34*b[0],z0-.068*b[2],.034*b[1],.025*b[2],.022*b[2]),(y0-.485*b[0],z0-.070*b[2],.018*b[1],.017*b[2],.013*b[2])]
        sc=lambda L:[tuple(np.array(q)*H) for q in L];S,Bs,Cs=sc(S),sc(Bs),sc(Cs);Y=Can();Y.spi(S,[(0,'K6'),(1,'K5'),(2,'K4'),(3,'K3'),(4,'K2'),(4.9,'K1'),(5.6,'Kalca'),(6.7,'Bel'),(8.1,'Gogus'),(9.2,'Boyun1'),(10.7,'Boyun2'),(12.3,'Boyun3')],.02*H);Y.spi(Bs,[(0,'Bas')],.022*H);Y.spi(Cs,[(0,'Cene')],.006*H)
        by=p.get('bak',1.);hip=A(.098*gk,.0,.93);diz=A(.135*gk,-.245,.60);top=A(.118*gk,.115,.265);tar=A(.113*gk,-.005,.048);N=dict(hip=hip*H,diz=diz*H,top=top*H,tar=tar*H);k=Y.kon;tr=[];hh=H
        k((hip+A(-.02,.03,-.03))*H,(hip*.35+diz*.65+A(0,.02,.0))*H,.135*bk*H,.088*bk*H,'SolUyluk',.045*H,True);k((hip*.35+diz*.65)*H,diz*H,.088*bk*H,.056*bk*H,'SolUyluk',.03*H,True);m=diz*.72+top*.28+A(0,.03,0);k((diz+A(0,.008,-.01))*H,m*H,.060*bk*H,.066*bk*H,'SolBaldir',.025*H,True);k(m*H,top*H,.060*bk*H,.027*by*H,'SolBaldir',.03*H,True);k(top*H,tar*H,.030*by*H,.029*by*H,'SolTarak',.014*H,True)
        parmaklar(Y,tr,tar*H-A(0,0,.008*H),(tar+A(0,-p.get('par',.21),-.026))*H,(0,24,-21),.0215*by*H,'SolAyak',.010*H,.050*H,(1.,.80,.84));parmaklar(Y,tr,(tar+A(-.02,.03,.03))*H,(tar+A(-.05,-.05,.012))*H,(25,),.011*by*H,'SolTarak',.006*H,.022*H)
        om=A(.105*gk,-.84,.86+eg*.8);di=om+A(.022,.10,-.19)*kk;bi=di+A(-.008,-.125,-.095)*kk;N.update(om=om*H,di=di*H,bi=bi*H);kr=p.get('kolr',1);k((om+A(-.02,.03,.03))*H,di*H,.052*kr*H,.030*kr*H,'SolPazu',.03*H,True);k(di*H,bi*H,.031*kr*H,.018*kr*H,'SolOnkol',.016*H,True);el=bi+A(-.01,-.082,-.072)*kk;k(bi*H,(bi*.5+el*.5)*H,.019*kr*H,.018*kr*H,'SolEl',.008*H,True)
        for dx,t in((.014,.9),(-.001,1.),(-.014,.72)):
            a=bi*.45+el*.55+A(dx,0,0);b_=a+(el-bi)*.85*t*kk+A(dx*.8,0,0);c_=b_+A(0,.012,-.040)*p.get('penc',1);k(a*H,b_*H,.0125*kr*H,.0095*kr*H,'SolEl',.004*H,True);k(b_*H,c_*H,.0080*kr*H,.0012*H,'SolEl',.002*H,True);tr.append((c_*H*.6+b_*H*.4,.024*H*p.get('penc',1)))
        # ağız yarığı, göz çukuru, burun
        for t in np.linspace(0,1,9): yy=(y0-(.07+.43*t)*b[0])*H;Y.L.append(('eli',A(0,yy,cz(yy)),A(.075*b[1],.034*b[0],.0030*p.get('ya',1.))*H,None,None,'Bas',.002*H,'-',None))
        ge=A(.053*b[1],y0-.155*b[0],z0+.030*b[2])*H;gr=p.get('goz',.0165)*H;Y.eli(ge+A(-.004*H,0,0),(gr*1.20,gr*1.45,gr*1.30),'Bas',.010*H,ayna=True);Y.eli(ge+A(.010*H,-.002*H,-.001*H),(gr*.95,gr*1.02,gr*.80),'Bas',.004*H,ayna=True,op='-');Y.eli(A(.022*b[1],y0-.475*b[0],z0-.018*b[2])*H,A(.006,.010,.006)*H,'Bas',.003*H,ayna=True,op='-')
        e=Y.eli;yz=lambda q:A(*q)*H
        e(yz((.049*b[1],y0-.150*b[0],z0+.055*b[2])),yz((.015*b[1],.050*b[0],.012*b[2])),'Bas',.012*H,ayna=True);e(yz((.047*b[1],y0-.045*b[0],z0-.018*b[2])),yz((.028*b[1],.055*b[0],.046*b[2])),'Bas',.02*H,ayna=True);e(yz((.072*b[1],y0-.262*b[0],z0+.006*b[2])),yz((.018*b[1],.055*b[0],.026*b[2])),'Bas',.018*H,ayna=True,op='-');k(yz((.017*b[1],y0-.20*b[0],z0+.050*b[2])),yz((.014*b[1],y0-.30*b[0],z0-.010+.050*b[2]*b[3])),.011*b[2]*H,.010*b[2]*H,'Bas',.010*H,True);k(yz((.014*b[1],y0-.30*b[0],z0-.010+.050*b[2]*b[3])),yz((.008*b[1],y0-.42*b[0],z0-.028+.038*b[2]*b[3])),.010*b[2]*H,.006*b[2]*H,'Bas',.010*H,True)
        e(yz((.098*gk,-.78,.93+eg*.75)),yz((.050,.13,.10)),'Gogus',.05*H,ayna=True);k(yz((.050*gk,.10,.90)),yz((.030*gk,.66,.885)),.095*gk*H,.050*gk*H,'K1',.05*H,True);e(yz((0,-.93,.90+eg*.9)),yz((.075*gk,.08,.10)),'Gogus',.04*H)
        if 'yogur' in p: p['yogur'](Y,H,y0,z0,b,N)
        K=[('Kalca',None,orta(S,6),orta(S,7)),('Bel','Kalca',orta(S,6.7),orta(S,8)),('Gogus','Bel',orta(S,8.1),orta(S,9.2)),('Boyun1','Gogus',orta(S,9.2),orta(S,10.7)),('Boyun2','Boyun1',orta(S,10.7),orta(S,12.3)),('Boyun3','Boyun2',orta(S,12.3),orta(S,13)),('Bas','Boyun3',orta(S,13),A(0,Bs[-1][0],Bs[-1][1])),('Cene','Bas',A(0,(y0-.03*b[0])*H,(z0-.050*b[2])*H),A(0,Cs[-1][0],Cs[-1][1]))]
        o='Kalca'
        for n_,i,j in(('K1',5.5,4.5),('K2',4.5,3.5),('K3',3.5,2.5),('K4',2.5,1.5),('K5',1.5,.8),('K6',.8,0)): K.append((n_,o,orta(S,i),orta(S,j)));o=n_
        for t,mm in(('Sol',A(1,1,1)),('Sag',A(-1,1,1))): K+=[(t+'Uyluk','Kalca',N['hip']*mm,N['diz']*mm),(t+'Baldir',t+'Uyluk',N['diz']*mm,N['top']*mm),(t+'Tarak',t+'Baldir',N['top']*mm,N['tar']*mm),(t+'Ayak',t+'Tarak',N['tar']*mm,(N['tar']+A(0,-.2*H,0))*mm),(t+'Pazu','Gogus',N['om']*mm,N['di']*mm),(t+'Onkol',t+'Pazu',N['di']*mm,N['bi']*mm),(t+'El',t+'Onkol',N['bi']*mm,(N['bi']+A(0,-.05*H,-.05*H))*mm)]
        zu=lambda yy:(np.interp(-np.asarray(yy)/H,[-2.3*kt,-.5*kt,0,.9,-(y0)],[.90,.80,.72,.74+eg*.9,z0-.10])*H,np.interp(-np.asarray(yy)/H,[-2.3*kt,-.5*kt,0,.9,-(y0)],[.95,1.06,1.16,1.14+eg*.95,z0+.07])*H)
        r=dict(p['boya']);r.update(S=H,zo=zu,tir=tr,pul=p.get('pul',.012)*H)
        ek0=r.get('ek');ynk=[ge]
        def ek(P,N_,c,q,l,l2):
            x,yy,z=P.T;ag=(np.abs(z-cz(yy))<.0055*H*p.get('ya',1))&(yy<(y0-.05*b[0])*H)&(np.abs(x)<.075*b[1]*H)&(np.abs(N_[:,2])>.5);q['c']=np.where(ag[:,None],A(.10,.030,.028),q['c']);e=np.linalg.norm(np.c_[np.abs(x),yy,z]-ge,axis=1);q['c']=kar(q['c'],A(.02,.016,.013),yum(1.55,1.1,e/gr)*.9);return ek0(P,N_,q['c'],q,l,l2) if ek0 else q
        r['ek']=ek;dn=p.get('disn',22);ds=p.get('dis',.022)*H
        dl=[((.040*b[1]*H,(y0-.15*b[0])*H,cz((y0-.15*b[0])*H)+ds*.25),(.016*b[1]*H,(y0-.485*b[0])*H,cz((y0-.485*b[0])*H)+ds*.25),dn,ds,'Bas',-1),((.036*b[1]*H,(y0-.16*b[0])*H,cz((y0-.16*b[0])*H)-ds*.2),(.013*b[1]*H,(y0-.47*b[0])*H,cz((y0-.47*b[0])*H)-ds*.2),dn,ds*.8,'Cene',1)]
        out=dict(K=K,Y=Y,lo=(-.24*H*max(gk,1),Bs[-1][0]-.06*H,-.01*H),hi=(.24*H*max(gk,1),2.36*kt*H,max(z0+.16,1.26)*H),h=p.get('h',.0062)*H,renk=boya(r),goz=(tuple(ge),gr,(.93,-.30,.12),p.get('iris',(.45,.20,.03)),1),dis=dl,agiz=((y0-.03*b[0])*H,cz,.078*b[1]*H),yakin=((.02*H,(y0-.22*b[0])*H,(z0-.01)*H),.46*H*b[0]),tau=.020*H)
        if 'puruz' in p: out['puruz']=p['puruz']
        return out
    return g
ser=lambda f,a,b,ke:(lambda P,N,l,l2,u:(yum(a,b,np.sin(P[:,1]*f+(l-.5)*5+np.abs(P[:,0])*f*.5)*.5+.5)*yum(.38,.62,u)*ke))
ben=lambda s,a,b,ke,u0=.3:(lambda P,N,l,l2,u:yum(a,b,gur(P,s,3,15))*yum(u0,u0+.25,u)*ke)
TUR={}
TUR['eoraptor']=(iki(dict(H=.40,bas=(.98,.95,.95,.92),bo=.95,tb=.88,kuy=1.02,bac=.88,kol=.95,goz=.0200,dis=.011,disn=20,par=.20,pul=.016,iris=(.50,.26,.04),boya=dict(sirt=(.135,.085,.045),yan=(.26,.17,.085),karin=(.50,.41,.28),desen=[lambda P,N,l,l2,u:(ser(62,.48,.74,.72)(P,N,l,l2,u),(.055,.036,.022)),lambda P,N,l,l2,u:(yum(.60,.72,u)*yum(.80,.93,u)*0,(.1,.1,.1))]))),5200,1024)
TUR['herrerasaurus']=(iki(dict(H=1.12,bas=(1.12,1.10,1.18,1.05),bo=.90,tb=1.02,kuy=.92,bac=1.02,kol=1.0,penc=1.4,goz=.0125,dis=.034,disn=17,par=.22,pul=.0085,iris=(.55,.20,.02),boya=dict(sirt=(.10,.075,.050),yan=(.22,.165,.10),karin=(.42,.36,.27),desen=[lambda P,N,l,l2,u:(ser(15,.50,.78,.85)(P,N,l,l2,u),(.038,.028,.022)),lambda P,N,l,l2,u:(ben(26,.60,.68,.7)(P,N,l,l2,u),(.045,.034,.026))]))),8600,2048)
TUR['coelophysis']=(iki(dict(H=.66,bas=(1.22,.78,.80,.90),bo=1.28,tb=.84,kuy=1.10,bac=.86,bak=.9,kol=.95,bok=.82,goz=.0150,dis=.014,disn=26,par=.22,pul=.0115,iris=(.62,.42,.06),boya=dict(sirt=(.090,.070,.048),yan=(.24,.155,.080),karin=(.52,.43,.31),desen=[lambda P,N,l,l2,u:(yum(.56,.66,u)*yum(.86,.74,u)*.85,(.40,.27,.12)),lambda P,N,l,l2,u:(ser(30,.55,.80,.7)(P,N,l,l2,u),(.045,.034,.026))]))),7200,2048)
def pla_y(Y,H,y0,z0,b,N): pass
TUR['plateosaurus']=(iki(dict(H=1.55,bas=(.74,.72,.86,1.0),bo=1.62,by=1.05,boyl=.92,tb=1.28,gk=1.42,kuy=.98,bac=1.38,bak=1.55,kol=1.12,kolr=1.7,penc=1.5,bok=1.05,eg=.10,goz=.0088,dis=.007,disn=24,ya=.8,par=.19,pul=.0062,iris=(.34,.19,.06),boya=dict(sirt=(.115,.088,.062),yan=(.20,.155,.105),karin=(.36,.30,.22),kiv=1.7,desen=[lambda P,N,l,l2,u:(ben(5.5,.50,.66,.55,.2)(P,N,l,l2,u),(.075,.058,.045)),lambda P,N,l,l2,u:(yum(.80,1.0,u)*.5,(.060,.046,.036))]))),11000,2048)
def post_y(Y,H,y0,z0,b,N):
    for i,t in enumerate(np.linspace(-.85,1.5,30)): zz=np.interp(-t,[-1.5,-.5,0,.9],[.94,1.055,1.16,1.14]);Y.eli(A(.022,t,zz)*H,A(.019,.034,.014)*H,'Kalca' if -.1<t<.3 else 'Gogus' if t<-.6 else 'Bel' if t<-.1 else 'K1' if t<.62 else 'K2' if t<1.05 else 'K3',.008*H,ayna=True)
TUR['postosuchus']=(iki(dict(H=1.15,bas=(1.25,1.28,1.62,1.02),bo=.80,tb=1.12,gk=1.10,kuy=.86,bac=1.05,bak=1.25,kol=.72,kolr=1.05,bok=1.22,goz=.0115,dis=.050,disn=12,par=.19,pul=.0110,iris=(.60,.34,.05),yogur=post_y,boya=dict(sirt=(.070,.062,.044),yan=(.155,.130,.085),karin=(.36,.32,.23),kb=1.35,desen=[lambda P,N,l,l2,u:(ben(7,.50,.62,.75)(P,N,l,l2,u),(.042,.040,.030)),lambda P,N,l,l2,u:(ben(22,.64,.70,.55)(P,N,l,l2,u),(.26,.20,.11))]))),9400,2048)
if __name__=='__main__':
    for a in sys.argv[1:]: g,u,d=TUR[a];yap(a,g,u,d)
