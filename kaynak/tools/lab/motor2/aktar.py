# TripoSplat ağlarını telefonda çalışacak ONNX parçalarına böler. Dikkat başı tek tek hesaplanır (bellek), koşul parçası sayısı değişkendir.
# parçalar: goz (DINOv3), renk (VAE kodlayıcı), kosul (t'den bağımsız ön işleme), adim (bir akış adımı), agac (sekizli ağaç), nokta (gauss çözücü)
import sys,os,math,torch,torch.nn as nn,torch.nn.functional as F
sys.path.insert(0,'ts')
import model as M,triposplat as T
def dikkat(q,k,v,yan=None,olc=None):  # q,k,v: [1,L,H,D]
    H,D=q.shape[2],q.shape[3];o=[]
    q=q[0].permute(1,0,2);k=k[0].permute(1,2,0);v=v[0].permute(1,0,2)
    for h in range(int(H)):
        a=torch.matmul(q[h]*(1/math.sqrt(int(D))),k[h])
        if yan is not None:a=a+yan
        o.append(torch.matmul(torch.softmax(a,-1),v[h]))
    return torch.stack(o,1).unsqueeze(0)  # [1,L,H,D]
def rms(n,x):return x/torch.sqrt((x*x).sum(-1,keepdim=True)+1e-12)*(n.gamma*n.scale)
def don(x,c,s):
    a,b=x[...,0::2],x[...,1::2];return torch.stack([a*c-b*s,a*s+b*c],-1).flatten(-2)
def aci(r,h):
    h=F.layer_norm(h,r.norm.normalized_shape,r.norm.weight,r.norm.bias,r.norm.eps);o=r.final_map(F.silu(r.gate_map(h))*r.content_map(h));o=o.reshape(1,-1,r.num_heads,3)
    a=torch.cat([o[...,0:1]*r.freqs_0,o[...,1:2]*r.freqs_1,o[...,2:3]*r.freqs_2],-1)*math.pi;return torch.cos(a),torch.sin(a)
def dik_blok(at,x,cs,yan):
    H=at.num_heads;y=at.qkv(x).reshape(1,-1,3,H,at.head_dim);q,k,v=y[:,:,0],y[:,:,1],y[:,:,2]
    if cs is not None:q=don(q,*cs);k=don(k,*cs)
    if at.qk_rms_norm:q=rms(at.q_norm,q);k=rms(at.k_norm,k)
    return at.out(dikkat(q,k,v,yan).reshape(1,-1,at.channels))
def ln(n,x):return F.layer_norm(x,n.normalized_shape,n.weight,n.bias,n.eps)
def blok(b,x,mod,cs,yan):
    if b.modulation:
        m=mod+b.shift_table if getattr(b,'shift_table',None) is not None else mod
        a,c,g,d,e,f=[z.unsqueeze(1) for z in m.chunk(6,1)]
        x=x+dik_blok(b.attn,ln(b.norm1,x)*(1+c)+a,cs,yan)*g
        return x+b.mlp(ln(b.norm2,x)*(1+e)+d)*f
    x=x+dik_blok(b.attn,ln(b.norm1,x),cs,yan);return x+b.mlp(ln(b.norm2,x))
class Kosul(nn.Module):
    def __init__(s,m):super().__init__();s.m=m
    def forward(s,f1,f2,yan):
        m=s.m;h=m.cond_embedder(f1)+m.cond_embedder2(f2)
        for i,b in enumerate(m.context_refiner):h=blok(b,h,None,aci(m.context_repo_layers[i],h),yan)
        return h
class Adim(nn.Module):
    def __init__(s,m,n):super().__init__();s.m=m;s.register_buffer('pe',m.pos_embedder(m.pos_pe[...,:n,:]).float());s.n=n
    def forward(s,z,cam,t,kos,yan):
        m=s.m;h=m.input_layer(z);a=t[:,None]*torch.exp(-math.log(10000)*torch.arange(0,128,dtype=torch.float32)/128)[None]
        te=m.t_embedder.mlp(torch.cat([torch.cos(a),torch.sin(a)],-1));mod=m.adaLN_modulation(te) if m.share_mod else te;h=h+s.pe
        for i,b in enumerate(m.noise_refiner):h=blok(b,h,mod,aci(m.noise_repo_layers[i],h),None)
        h=torch.cat([h,kos,m.cam_refiner(cam)],1)
        for i,b in enumerate(m.blocks):h=blok(b,h,mod,aci(m.repo_layers[i],h),yan)
        x=F.layer_norm(h[:,:s.n],(1024,));c=F.layer_norm(h[:,-1:],(1024,))
        if m.use_shift_table:sh,sc=(m.shift_table+te.unsqueeze(1)).chunk(2,1);x=x*(1+sc)+sh;c=c*(1+sc)+sh
        return m.out_layer(x),m.cam_out_layer(c)
class Goz(nn.Module):
    def __init__(s,d,B):
        super().__init__();s.d=d;c,q=d.rope(B//16,B//16,torch.device('cpu'),torch.float32);s.register_buffer('c',c[0,0]);s.register_buffer('q',q[0,0])
    def forward(s,x):
        d=s.d;x=d.patch_embed(x);x=torch.cat([d.cls_token,d.register_tokens,x],1);n=1+d.num_register_tokens
        def rot(y):a,b=y.chunk(2,-1);return torch.cat([-b,a],-1)
        for b in d.blocks:
            at=b.attn;y=b.norm1(x);H=at.num_heads;q,k,v=[f(y).reshape(1,-1,H,at.head_dim) for f in(at.q_proj,at.k_proj,at.v_proj)]
            c,z=s.c[None,:,None],s.q[None,:,None];R=lambda w:torch.cat([w[:,:n],w[:,n:]*c+rot(w[:,n:])*z],1)
            x=x+b.ls1*at.o_proj(dikkat(R(q),R(k),v).reshape(1,-1,H*at.head_dim));x=x+b.ls2*b.mlp(b.norm2(x))
        x=d.norm(x);return F.layer_norm(x,(1280,))
class Renk(nn.Module):
    def __init__(s,v):super().__init__();s.v=v
    def forward(s,x):
        v=s.v;m,_=v.quant_conv(v.encoder(x*2-1)).chunk(2,1);k=m.shape[2]//2;m=m.reshape(1,32,k,2,k,2).permute(0,1,3,5,2,4).reshape(1,128,k,k)
        y=((m-v.bn.running_mean.view(1,-1,1,1))/torch.sqrt(v.bn.running_var.view(1,-1,1,1)+v.bn.eps)).flatten(2).transpose(1,2);return torch.cat([torch.zeros(1,5,128),y],1)
def capraz(at,x,c):
    H=at.num_heads
    if at._type=='self':y=at.to_qkv(x).reshape(1,-1,3,H,at.head_dim);q,k,v=y[:,:,0],y[:,:,1],y[:,:,2]
    else:q=at.to_q(x).reshape(1,-1,H,at.head_dim);y=at.to_kv(c).reshape(1,-1,2,H,at.head_dim);k,v=y[:,:,0],y[:,:,1]
    if at.qk_rms_norm:q=rms(at.q_rms_norm,q);k=rms(at.k_rms_norm,k)
    return at.to_out(dikkat(q,k,v).reshape(1,-1,at.channels))
class Agac(nn.Module):
    def __init__(s,o):super().__init__();s.o=o
    def forward(s,p,l,z):
        o=s.o;h=o.in_proj(p)+o.pos_embedder(p[0])[None];h=o.input_layer(h);e=o.l_embedder
        a=e.level_embedding(l,e.frequency_embedding_size,e.max_period);g=e.mlp(a);g=o.adaLN_modulation(g) if o.share_mod else g
        for b in o.blocks:
            a,c,k,d,f,j=[y.unsqueeze(1) for y in(g if b.share_mod else b.adaLN_modulation(g)).chunk(6,1)]
            h=h+capraz(b.cross_attn,ln(b.norm1,h)*(1+c)+a,z)*k;h=h+b.mlp(ln(b.norm2,h)*(1+f)+d)*j
        return o.out_proj(F.layer_norm(h,(1024,)))
class Nokta(nn.Module):
    def __init__(s,g):super().__init__();s.g=g
    def forward(s,p,z):
        g=s.g;h=g.in_proj(p)+g.pos_embedder(p[0])[None];h=g.input_layer(h)
        for b in g.blocks:h=h+capraz(b.self_attn,ln(b.norm1,h),None);h=h+capraz(b.cross_attn,ln(b.norm2,h),z);h=h+b.mlp(ln(b.norm3,h))
        return g.out_proj(F.layer_norm(h,(1024,)))
def yaz(m,g,ad,gi,ci,dy,yol):
    with torch.no_grad():torch.onnx.export(m.eval(),g,f'{yol}/{ad}.onnx',input_names=gi,output_names=ci,dynamic_axes=dy,opset_version=17,dynamo=False,do_constant_folding=True)
def kucult(yol,ad,bit):
    import onnx
    from onnxruntime.quantization.matmul_nbits_quantizer import MatMulNBitsQuantizer,DefaultWeightOnlyQuantConfig
    m=onnx.load(f'{yol}/{ad}.onnx');q=MatMulNBitsQuantizer(m,algo_config=DefaultWeightOnlyQuantConfig(block_size=32,is_symmetric=True,accuracy_level=4,bits=bit));q.process();c=f'{yol}/{ad}_{bit}.onnx'
    for f in(c,c+'.data'):
        if os.path.exists(f):os.remove(f)
    onnx.save(q.model.model,c,save_as_external_data=True,location=f'{ad}_{bit}.onnx.data');print(ad,bit,os.path.getsize(c)>>20,os.path.getsize(c+'.data')>>20,flush=True)
