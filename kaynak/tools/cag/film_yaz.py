# sesli final film senaryosu: kamera güneş alan yanı ve açık görüş hattını kendi seçer
import json
SEC="""const ENG=(X,Z,r,ad)=>{let n=0;for(const t of OYUN.S.B.T)if(ad.includes(t.ad)){const c=t.hucre;for(let i=Math.floor((X-r)/c);i<=Math.floor((X+r)/c);i++)for(let j=Math.floor((Z-r)/c);j<=Math.floor((Z+r)/c);j++)for(const h of OYUN.S.B.hucre(t,i,j))if(Math.hypot(h.x-X,h.z-Z)<r)n++}return n},AGC=["fide","agacegr","sikas","kozalak","serit","baiera","kuru","atkuyrugu"];const AC=(c,u,h,ter)=>{const A=A_,s=OYUN.S.hv.gor,gs=Math.atan2(s.x,s.z);let en=null,ep=-1e9;for(let i=0;i<48;i++){const a=i*Math.PI/24,x=c.x+Math.sin(a)*u,z=c.z+Math.cos(a)*u,y=Math.max(A.y(x,z),A.suY(x,z));let p=Math.abs(Math.sin(a-c.yon))*2.2+Math.cos(a-gs)*(ter?-1.2:1.5)+Math.max(0,Math.cos(a-c.yon))*.5;p-=Math.abs(y-c.y)/c.H*.7;for(const f of[.12,.3,.5,.7,1]){const X=c.x+Math.sin(a)*u*f,Z=c.z+Math.cos(a)*u*f;p-=ENG(X,Z,Math.max(.8,c.H*.5),AGC)*(f>.2?1.6:.7);if(A.y(X,Z)>c.y+c.H*(.25+.45*(1-f))+h*f)p-=4}p-=ENG(x,z,2.6,AGC)*3+ENG(x,z,1.1,['egrelti','fern02'])*1.5;if(p>ep){ep=p;en=a}}return en};"""
def hay(t,u=3.3,h=.5,fov=38,n=0,sn=2.4,on=2.5,ek='',b=.85,kay=.12,ter=0,olay=None):
    o=dict(kod=SEC+f"const z=Zb('{t}')[{n}],c=z.c,H=c.H;{ek}const D_=H*{u}+.9;let a0=null;window.KAM=(m,t)=>{{if(a0==null||t===0)a0=AC(c,D_,H*{h},{ter});m.fov={fov};m.updateProjectionMatrix();const a=a0+(t-{sn/2})*{kay}/{sn};const y=yer(c.x+Math.sin(a)*D_,c.z+Math.cos(a)*D_,Math.max(.14,H*{h}));m.position.copy(y);m.lookAt(c.x,c.y+H*{b},c.z)}}",on=on,sn=sn)
    if olay:o['olay']=olay
    return o
def su(t,d,fov=46,n=0,a=1.25,y=-.1,sn=2.4): return dict(kod=f"const c=Zb('{t}')[{n}].c;window.KAM=(m,t)=>{{m.fov={fov};m.updateProjectionMatrix();const a=c.yon+{a}-t*.10;m.position.set(c.x+Math.sin(a)*{d},c.y+{y},c.z+Math.cos(a)*{d});m.lookAt(c.x,c.y+{y}*.3,c.z)}}",on=2,sn=sn)
dur=lambda e:f"z.dusun=()=>{{}};c.hv=0;c.eylem('{e}');"
KIY="const k=kiyi();window.KAM=(c,t)=>{c.fov=50;c.updateProjectionMatrix();c.position.copy(yer(k.x-Math.sin(k.a)*3+Math.cos(k.a)*t*.5,k.z-Math.cos(k.a)*3-Math.sin(k.a)*t*.5,1.6));c.lookAt(k.x+Math.sin(k.a)*16,k.w+.8,k.z+Math.cos(k.a)*16)}"
kiy=lambda sn=2.2:dict(kod=KIY,on=1,sn=sn)
KP=json.load(open('/root/tri/w/kapak2.json'))[0]['cek'][0]['kod'].replace("g.c.koy(q[0],q[1],y+1.25)","g.c.koy(q[0],q[1],y-1.9)")
B=[dict(b=4,cek=[hay('dilophosaurus',3.2,.45,40,ek=dur('tehdit'),on=.7,sn=2.2),hay('sarahsaurus',3.2,.5,42),hay('scutellosaurus',3.4,.45)]),
 dict(b=5,cek=[kiy(),hay('shunosaurus',3.0,.45,46),hay('huayangosaurus',3.0,.5,42),hay('yangzig',3.2,.5,42)]),
 dict(b=6,cek=[su('ihtiyozor',3.4),su('ammonit',.75,y=.04,sn=1.8),hay('archaeopteryx',3.0,.6,36,sn=2.0),su('rhamphorhynchus',1.9,y=.1,sn=1.8)]),
 dict(b=7,cek=[hay('diplodocus',3.6,.5,52),dict(kod=KP,on=.9,sn=2.6),hay('brachiosaurus',5.0,.45,60,b=1.35)]),
 dict(b=8,cek=[kiy(2.0),hay('camarasaurus',4.2,.45,54,sn=2.8,b=1.1),hay('torvosaurus',3.2,.5,42,sn=2.0)])]
if __name__=='__main__':
    json.dump(B,open('/root/tri/w/final.json','w'))
    K=json.loads(json.dumps(B))
    for q in K:
        for c in q['cek']: c['sn']=.13
    json.dump(K,open('/root/tri/w/final_k.json','w'));print(sum(c['sn'] for q in B for c in q['cek']),'sn')
