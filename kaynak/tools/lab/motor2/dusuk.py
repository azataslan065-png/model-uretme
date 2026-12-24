# Aynı ağların az bellek isteyen çizgeleri. Sonuç aynıdır; dikkat satır satır, renk ağı yatay şeritler hâlinde hesaplanır, göz ağı dört parçaya bölünür.
import math,torch,torch.nn as nn,torch.nn.functional as F
import aktar as A
DILIM=2048
def sira(x,on,e=0):
    # x'in işi 'on' bitmeden başlamasın: ORT bağımsız dalları aynı anda açık tutar, bellek katlanır. Değer değişmez (başlangıç = 0)
    if on is None:return x
    b=(on.reshape(-1)[0]*0).to(torch.int64);return x[b:] if e==0 else x[:,:,b:]
def dikkat(q,k,v,yan=None,olc=None,en=None):  # q,k,v: [1,L,H,D]; en: L'nin üst sınırı
    H,D=int(q.shape[2]),int(q.shape[3]);q=q[0].permute(1,0,2);k=k[0].permute(1,2,0);v=v[0].permute(1,0,2);B=dikkat.dilim;p=math.ceil((en or dikkat.en)/B);o=[];son=None
    for i in range(p):  # önce satır dilimi, sonra baş: aynı anda yalnız bir dilimin tablosu durur
        c=[]
        for h in range(H):
            a=torch.matmul(sira(q[h][i*B:(i+1)*B],son)*(1/math.sqrt(D)),k[h])
            if yan is not None:a=a+yan
            son=torch.matmul(torch.softmax(a,-1),v[h]);c.append(son);son=son.sum()
        o.append(torch.stack(c,1))
    return torch.cat(o,0).unsqueeze(0)
dikkat.dilim=DILIM;dikkat.en=4101
def kur(en,dilim=DILIM):dikkat.en=en;dikkat.dilim=dilim;A.dikkat=dikkat
class GozP(nn.Module):  # bas..son arası bloklar; ilk parça fotoğrafı, son parça kapanışı da yapar
    def __init__(s,d,B,bas,son,n):super().__init__();s.d=d;s.b=bas;s.e=son;s.ilk=bas==0;s.kap=son==n;c,q=d.rope(B//16,B//16,torch.device('cpu'),torch.float32);s.register_buffer('c',c[0,0]);s.register_buffer('q',q[0,0])
    def forward(s,x):
        d=s.d;n=1+d.num_register_tokens
        if s.ilk:x=d.patch_embed(x);x=torch.cat([d.cls_token,d.register_tokens,x],1)
        def rot(y):a,b=y.chunk(2,-1);return torch.cat([-b,a],-1)
        c,z=s.c[None,:,None],s.q[None,:,None];R=lambda w:torch.cat([w[:,:n],w[:,n:]*c+rot(w[:,n:])*z],1)
        for b in list(d.blocks)[s.b:s.e]:
            at=b.attn;y=b.norm1(x);H=at.num_heads;q,k,v=[f(y).reshape(1,-1,H,at.head_dim) for f in(at.q_proj,at.k_proj,at.v_proj)]
            x=x+b.ls1*at.o_proj(dikkat(R(q),R(k),v).reshape(1,-1,H*at.head_dim));x=x+b.ls2*b.mlp(b.norm2(x))
        return F.layer_norm(d.norm(x),(1280,)) if s.kap else x
S=16
def on(x):return x.to(torch.float16)
def al(x):return x.to(torch.float32)
def ayar(n,son,Y):  # Y(i,son) → i. şerit (32 bit); ortak ortalama ve sapma tek geçişte toplanır, şerit saklanmaz
    g=n.num_groups;o=w=None;C=0
    for i in range(S):
        y=Y(i,son);C=int(y.shape[1])//g;y=y.reshape(1,g,-1);p=y.mean(-1,keepdim=True);q=(y*y).mean(-1,keepdim=True)
        o,w=(p,q) if o is None else (o+p,w+q);son=o+w
    o=o/S;k=1/torch.sqrt(w/S-o*o+n.eps);o=o.expand(1,g,C).reshape(1,-1,1,1);k=k.expand(1,g,C).reshape(1,-1,1,1);a=n.weight.view(1,-1,1,1)*k;return a,n.bias.view(1,-1,1,1)-o*a
def ser(c,U,i,son,f=lambda x:x):  # i. şeridin evrişimi; U: şeritler, yalnız komşu satırlar eklenir
    x=torch.cat([sira(t,son,2) for t in(U[i-1][:,:,-1:] if i else None,U[i],U[i+1][:,:,:1] if i+1<S else None) if t is not None],2)
    return F.conv2d(F.pad(f(al(x)),(0,0,0 if i else 1,0 if i+1<S else 1)),c.weight,c.bias,padding=(0,1))
def evr(c,L,son,f=lambda x:x):
    r=[]
    for i in range(S):y=on(ser(c,L,i,son,f));r.append(y);son=al(y[:,:1,:1,:1])
    return r
def res(b,L):  # ara katman iki kez hesaplanır (önce ayarı, sonra kendisi): bellekte yalnız girdi, çıktı ve üç şerit durur
    son=al(L[-1][:,:1,:1,:1]);a,c=ayar(b.norm1,son,lambda i,s:al(sira(L[i],s,2)));f=lambda x:F.silu(x*a+c)
    son=a[:,:1];a2,c2=ayar(b.norm2,son,lambda i,s:ser(b.conv1,L,i,s,f));f2=lambda x:F.silu(x*a2+c2);H={};r=[];son=a2[:,:1]
    for i in range(S):
        for j in(i,i+1):
            if j<S and j not in H:H[j]=ser(b.conv1,L,j,son,f);son=H[j][:,:1,:1,:1]
        x=al(sira(L[i],son,2));y=on(ser(b.conv2,H,i,son,f2)+(b.conv_shortcut(x) if b.conv_shortcut is not None else x));r.append(y);son=al(y[:,:1,:1,:1]);H.pop(i-1,None)
    return r
def asagi(d,L):
    r=[];son=al(L[-1][:,:1,:1,:1])
    for i in range(S):x=sira(L[i],son,2);x=al(torch.cat([x,sira(L[i+1][:,:,:1],son,2)],2)) if i+1<S else F.pad(al(x),(0,0,0,1));y=on(d.conv(F.pad(x,(0,1,0,0))));r.append(y);son=al(y[:,:1,:1,:1])
    return r
class RenkD(nn.Module):
    def __init__(s,v):super().__init__();s.v=v
    def forward(s,x):
        v=s.v;e=v.encoder;x=x*2-1;h=int(x.shape[2])//S;L=evr(e.conv_in,[x[:,:,i*h:(i+1)*h] for i in range(S)],x[:,:1,:1,:1])
        for r,d in((e.down_0_resnets,e.down_0_sampler),(e.down_1_resnets,e.down_1_sampler),(e.down_2_resnets,e.down_2_sampler)):
            for b in r:L=res(b,L)
            L=asagi(d,L)
        for b in e.down_3_resnets:L=res(b,L)
        L=res(e.mid_resnets[0],L);t=e.mid_attn;x=al(torch.cat(L,2));C=int(x.shape[1]);n=int(x.shape[2]*x.shape[3])
        y=t.group_norm(x).reshape(1,C,n).transpose(1,2);q,k,w=t.to_q(y)[0],t.to_k(y)[0].T,t.to_v(y)[0];B=n//32;o=[];son=None
        for i in range(32):o.append(torch.matmul(torch.softmax(torch.matmul(sira(q[i*B:(i+1)*B],son)*(1/math.sqrt(C)),k),-1),w));son=o[-1][:1,:1]
        o=torch.cat(o,0);x=x+t.to_out[0](o[None]).transpose(1,2).reshape(x.shape);g=int(x.shape[2])//S;L=[on(x[:,:,i*g:(i+1)*g]) for i in range(S)]
        L=res(e.mid_resnets[1],L);a,c=ayar(e.conv_norm_out,al(L[-1][:,:1,:1,:1]),lambda i,s:al(sira(L[i],s,2)));x=al(torch.cat(evr(e.conv_out,L,a[:,:1],lambda x:F.silu(x*a+c)),2))
        m,_=v.quant_conv(x).chunk(2,1);k=int(m.shape[2])//2;m=m.reshape(1,32,k,2,k,2).permute(0,1,3,5,2,4).reshape(1,128,k,k)
        y=((m-v.bn.running_mean.view(1,-1,1,1))/torch.sqrt(v.bn.running_var.view(1,-1,1,1)+v.bn.eps)).flatten(2).transpose(1,2);return torch.cat([torch.zeros(1,5,128),y],1)
