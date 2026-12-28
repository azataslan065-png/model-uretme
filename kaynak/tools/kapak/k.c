#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <pthread.h>
typedef struct{float x,y,z;}V;
static V v(float x,float y,float z){V a={x,y,z};return a;}
static V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static V sc(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static float dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static V nr(V a){return sc(a,1/sqrtf(dt(a,a)));}
static V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static float cl(float x){return x<0?0:x>1?1:x;}static float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static float mx(float a,float b,float t){return a+(b-a)*t;}
static unsigned hh(int i,int j){unsigned n=i*374761393u+j*668265263u;n=(n^(n>>13))*1274126177u;return n^(n>>16);}
static float h1(int i,int j){return (hh(i,j)&0xffffff)/16777216.f;}
static float vn(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*a*(a*(a*6-15)+10);b=b*b*b*(b*(b*6-15)+10);return mx(mx(h1(i,j),h1(i+1,j),a),mx(h1(i,j+1),h1(i+1,j+1),a),b);}
static float fb(float x,float y,int o){float s=0,a=.5;for(int i=0;i<o;i++){s+=a*vn(x,y);x=x*2.03f+17.3f;y=y*2.03f+5.1f;a*=.5f;}return s;}
/* yüzey: akan geniş kıvrımlar */
static float hf(float x,float y){float wx=fb(x*.15f+3,y*.15f+7,2)*2-1,wy=fb(x*.15f+40,y*.15f+11,2)*2-1;float p=(x*.60f+y*.80f)*1.55f+wx*5.2f,q=(x*.80f-y*.60f)*.36f+wy*2.0f;float u=(p+1.1f*sinf(q*1.5f+.5f))/3.14159f*.62f;float id=floorf(u),t=u-id;/*üst üste binen tabakalar: yumuşak yükselir, ince bir kenarla biter*/float k=t<.90f?powf(t/.90f,1.75f):.5f+.5f*cosf((t-.90f)/.10f*3.14159f);float ge=.70f+.30f*sinf(q*1.7f+id*1.9f);return .80f*k*ge+.22f*sinf(q*1.3f+id*.8f)*0.f+.10f*sinf(q*2.2f+p*.4f);}
static float kat(float x,float y){float wx=fb(x*.15f+3,y*.15f+7,2)*2-1,wy=fb(x*.15f+40,y*.15f+11,2)*2-1;float p=(x*.60f+y*.80f)*1.55f+wx*5.2f,q=(x*.80f-y*.60f)*.36f+wy*2.0f;float u=(p+1.1f*sinf(q*1.5f+.5f))/3.14159f*.62f;return ((int)floorf(u+100))&1?1.f:.20f;}
#define GX 2400
#define GY 4800
static float *H;static float x0=-7,x1=7,yb0=-3,yb1=25;
static float hs(float x,float y){float a=(x-x0)/(x1-x0)*(GX-1),b=(y-yb0)/(yb1-yb0)*(GY-1);if(a<0)a=0;if(b<0)b=0;if(a>GX-1.01f)a=GX-1.01f;if(b>GY-1.01f)b=GY-1.01f;int i=a,j=b;a-=i;b-=j;float*p=H+(long)j*GX+i;return mx(mx(p[0],p[1],a),mx(p[GX],p[GX+1],a),b);}
static V nn(float x,float y,float e){return nr(v(hs(x-e,y)-hs(x+e,y),hs(x,y-e)-hs(x,y+e),2*e));}
static int W,HH,SP;static float *I;static V C,F,R,U;static float fl;
static float rn(unsigned long long*s){*s=*s*6364136223846793005ULL+1442695040888963407ULL;unsigned x=((*s>>18)^*s)>>27,r=*s>>59;x=(x>>r)|(x<<((32-r)&31));return x/4294967296.f;}
static int vur(V o,V d,float t0,float tm,float*T){float t=t0,pt=t0;for(int i=0;i<260;i++){V p=ad(o,sc(d,t));if(p.z>1.9f&&d.z>0)return 0;float g=p.z-hs(p.x,p.y);if(g<0){float a=pt,b=t;for(int k=0;k<9;k++){float m=(a+b)/2;V q=ad(o,sc(d,m));if(q.z<hs(q.x,q.y))b=m;else a=m;}*T=(a+b)/2;return 1;}pt=t;t+=fmaxf(.006f+t*.0004f,g*.34f);if(t>tm)return 0;}return 0;}
/* üçgen ağ: kenara ekran-uzayı uzaklığı */
static float gs=.30f;
static void ag(float x,float y,float*k,float*d){/*hafif kaydırılmış köşeler*/float a=x/gs,b=y/gs;int i=floorf(a),j=floorf(b);float bk=9,bd=9;for(int J=j-1;J<=j+1;J++)for(int II=i-1;II<=i+1;II++){
#define P(I_,J_,X,Y) float X=(I_)+.62f*(h1(I_,J_)-.5f),Y=(J_)+.62f*(h1((I_)+91,(J_)+37)-.5f)
 P(II,J,ax,ay);P(II+1,J,bx,by);P(II,J+1,cx,cy);P(II+1,J+1,ex,ey);float q=hypotf(a-ax,b-ay);if(q<bd)bd=q;int ck=hh(II*7,J*13)&1;float L[3][4]={{ax,ay,bx,by},{ax,ay,cx,cy},{ck?ax:bx,ck?ay:by,ck?ex:cx,ck?ey:cy}};for(int m=0;m<3;m++){float ux=L[m][2]-L[m][0],uy=L[m][3]-L[m][1],t=cl(((a-L[m][0])*ux+(b-L[m][1])*uy)/(ux*ux+uy*uy)),e=hypotf(a-L[m][0]-ux*t,b-L[m][1]-uy*t);if(e<bk)bk=e;}}*k=bk*gs;*d=bd*gs;}
static float maske(float x,float y){/*katı kilden ağa geçiş: yakın (alt) kısım ağ*/float n=fb(x*.55f+9,y*.55f+2,4)-.47f;return ss(3.6f,1.9f,y+x*.55f+n*4.6f);}
static V renk(V o,V d,unsigned long long*s,float px){float T;V zem=v(.0055f,.0060f,.0068f);if(!vur(o,d,.5f,40,&T))return zem;V p=ad(o,sc(d,T));float m=maske(p.x,p.y);
 float ff=px*T;/*piksel boyu*/V n=nn(p.x,p.y,.012f);float gr=ss(.02f,.004f,ff);/*doku: ince kum + parmak izi benzeri yiv*/{float e=.004f;float w=fb(p.x*.8f,p.y*.8f,3)*9;
#define DK(X,Y) (.0012f*fb((X)*95,(Y)*95,2)+.00062f*sinf(((X)*.55f+(Y)*.35f)*150+w*2.2f)+.0030f*fb((X)*9,(Y)*9,4))
  float c=DK(p.x,p.y);V q=v(-(DK(p.x+e,p.y)-c)/e,-(DK(p.x,p.y+e)-c)/e,0);float kk=(1-m*.75f)*(.35f+.65f*gr);n=nr(ad(n,sc(q,.55f*kk)));}
 V alb=v(.105f,.108f,.113f);alb=sc(alb,.75f+.5f*fb(p.x*2.1f+5,p.y*2.1f,4));alb=sc(alb,1.12f*kat(p.x,p.y));if(m>0)alb=sc(alb,mx(1,.42f,m));
 V c=v(0,0,0),w=sc(d,-1);V pp=ad(p,sc(n,.012f));
 /*turuncu ana ışık: sağ üst arkadan yalar*/struct{V L;V E;float r;}K[2]={{nr(v(-.80f,-.05f,.46f)),{7.6f,1.80f,.50f},.08f},{nr(v(.70f,.72f,.42f)),{.92f,1.02f,1.16f},.30f}};
 for(int k=0;k<2;k++){V l=nr(ad(K[k].L,v((rn(s)-.5f)*2*K[k].r,(rn(s)-.5f)*2*K[k].r,(rn(s)-.5f)*2*K[k].r)));float nl=dt(n,l);if(nl<=0)continue;float t;if(vur(pp,l,.01f,9,&t))continue;V h=nr(ad(l,w));float nh=cl(dt(n,h)),hv=cl(dt(h,w)),a=mx(.40f,.30f,m),a2=a*a*a*a,dd=nh*nh*(a2-1)+1,D=a2/(3.1416f*dd*dd),nv=fmaxf(dt(n,w),.05f),kg=(a+1)*(a+1)/8,G=nl/(nl*(1-kg)+kg)*nv/(nv*(1-kg)+kg),fr=.045f+.955f*powf(1-hv,5),sp=fminf(D*G*fr/(4*nv*nl+1e-4f),.055f);V e=K[k].E;c.x+=(alb.x/3.1416f+sp)*e.x*nl;c.y+=(alb.y/3.1416f+sp)*e.y*nl;c.z+=(alb.z/3.1416f+sp)*e.z*nl;}
 /*bir sekme: turuncu yüzeyden dönen ışık ve gök*/{float a=6.2832f*rn(s),r2=rn(s),r=sqrtf(r2);V t=nr(cr(fabsf(n.z)<.9f?v(0,0,1):v(1,0,0),n)),b=cr(n,t),q=nr(ad(ad(sc(t,r*cosf(a)),sc(b,r*sinf(a))),sc(n,sqrtf(1-r2))));float tt;if(vur(pp,q,.012f,7,&tt)){V z=ad(pp,sc(q,tt)),n2=nn(z.x,z.y,.02f);float nl=dt(n2,K[0].L),t3;if(nl>0&&!vur(ad(z,sc(n2,.015f)),K[0].L,.01f,8,&t3)){c.x+=alb.x*8.2f*nl*.095f;c.y+=alb.y*2.0f*nl*.085f;c.z+=alb.z*.58f*nl*.085f;}}else{float g=.5f+.5f*q.z;c.x+=alb.x*.085f*g;c.y+=alb.y*.092f*g;c.z+=alb.z*.105f*g;}}
 /*ağ çizgileri kendi ışığıyla*/if(m>.001f||1){float k,D;ag(p.x,p.y,&k,&D);float gen=fmaxf(.0021f,ff*.60f),ci=ss(gen*1.7f,gen*.5f,k)*fminf(1,.0021f/ff*1.5f+.30f),no=ss(.0115f,.0065f,D),ha=expf(-k*k/.0016f)*.05f;float g=m*(.35f+.65f*ss(.1f,1.0f,hs(p.x,p.y)+.35f))*(.55f+.75f*fb(p.x*.9f+31,p.y*.9f,2));float bes=ss(0,.35f,m)*(1-ss(.35f,.95f,m));/*geçiş çizgisi parlar*/float A=g*(1+2.4f*bes);A*=.62f*(.22f+.78f*ss(-.9f,1.6f,p.y));c.x+=A*(ci*1.0f+no*2.4f+ha*.9f);c.y+=A*(ci*.215f+no*.62f+ha*.17f);c.z+=A*(ci*.062f+no*.20f+ha*.045f);}
 {float f=1-.93f*ss(4.6f,8.8f,p.y+.25f*p.x+1.6f*(fb(p.x*.4f,p.y*.4f,2)-.5f));f*=.35f+.65f*ss(-1.6f,1.4f,p.y);c=sc(c,f);}float sis=1-expf(-powf(T/19.f,3.2f));c.x=mx(c.x,zem.x,sis);c.y=mx(c.y,zem.y,sis);c.z=mx(c.z,zem.z,sis);return c;}
static int sat_=0;static pthread_mutex_t mt=PTHREAD_MUTEX_INITIALIZER;
static void*is(void*_){for(;;){pthread_mutex_lock(&mt);int y=sat_++;pthread_mutex_unlock(&mt);if(y>=HH)return 0;for(int x=0;x<W;x++){unsigned long long s=(y*7919ULL+x)*2654435761ULL+99;rn(&s);V c=v(0,0,0);for(int q=0;q<SP;q++){float a=(x+rn(&s)-W*.5f)/W*2,b=-(y+rn(&s)-HH*.5f)/W*2;V d=nr(ad(ad(sc(R,a/fl),sc(U,b/fl)),F));/*alan derinliği*/float od=9.6f/dt(d,F);V fp=ad(C,sc(d,od));float r=.030f*sqrtf(rn(&s)),t=6.2832f*rn(&s);V o=ad(C,ad(sc(R,r*cosf(t)),sc(U,r*sinf(t))));V d2=nr(ad(fp,sc(o,-1)));V k=renk(o,d2,&s,2.f/(W*fl));float mxx=fmaxf(k.x,fmaxf(k.y,k.z));if(mxx>9)k=sc(k,9/mxx);c=ad(c,k);}float*p=I+(long)(y*(long)W+x)*3;p[0]=c.x/SP;p[1]=c.y/SP;p[2]=c.z/SP;}}}
int main(int c,char**a){W=atoi(a[1]);HH=atoi(a[2]);SP=atoi(a[3]);H=malloc(sizeof(float)*GX*(long)GY);for(long j=0;j<GY;j++)for(long i=0;i<GX;i++)H[j*GX+i]=hf(x0+(x1-x0)*i/(GX-1),yb0+(yb1-yb0)*j/(GY-1));I=malloc(sizeof(float)*3*(long)W*HH);C=v(0,-1.0f,8.6f);V t=v(0,3.35f,0);F=nr(ad(t,sc(C,-1)));R=nr(cr(F,v(0,0,1)));U=cr(R,F);fl=2.75f;pthread_t th[2];for(int i=0;i<2;i++)pthread_create(th+i,0,is,0);for(int i=0;i<2;i++)pthread_join(th[i],0);FILE*f=fopen(a[4],"wb");fwrite(I,4,3L*W*HH,f);fclose(f);}
