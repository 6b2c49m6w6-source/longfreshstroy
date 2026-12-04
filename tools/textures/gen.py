import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
OUT=sys.argv[1]
rng=np.random.default_rng(7)
def fbm(n,beta=2.0,seed=0,lo=1):
    r=np.random.default_rng(seed);w=r.standard_normal((n,n))
    fx=np.fft.fftfreq(n)[:,None];fy=np.fft.fftfreq(n)[None,:];f=np.sqrt(fx**2+fy**2)*n;f[0,0]=1
    amp=1/np.power(f,beta/2);amp[f<lo]=0
    a=np.real(np.fft.ifft2(np.fft.fft2(w)*amp));a=(a-a.mean())/a.std();return a
def normal_from_h(h,strength):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*strength;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*strength
    n=np.stack([-dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)  # OpenGL convention (+Y up)
    return ((n*.5+.5)*255).astype(np.uint8)
def save(a,name,mode=None,q=88,sizes=(1024,512)):
    im=Image.fromarray(a,mode) if mode else Image.fromarray(a)
    for s in sizes:
        t=im if im.width==s else im.resize((s,s),Image.LANCZOS)
        t.save(f'{OUT}/{name}-{s}.webp',quality=q,method=6)
S=1024
# ---------- мрамор стен: 2x2 плиты на текстуру (плита 1.2 м), полированные, с прожилками
T=512;alb=np.zeros((S,S,3));hgt=np.zeros((S,S));rgh=np.zeros((S,S))
bases=[(228,214,188),(233,220,195),(224,209,181),(231,218,192)]
for i in range(4):
    oy,ox=(i>>1)*T,(i%2)*T
    y,x=np.mgrid[0:T,0:T]/T
    tb=fbm(T,3.6,100+i);tb2=fbm(T,2.9,200+i);cl=fbm(T,3.2,300+i)
    ang=rng.uniform(0,np.pi);d=x*np.cos(ang)+y*np.sin(ang)
    v1=np.abs(np.sin((d*1.7+tb*.5+tb2*.06)*np.pi))     # крупные прожилки
    v2=np.abs(np.sin((d*3.1+fbm(T,3.3,400+i)*.9+tb2*.05)*np.pi+1.3))
    vein=np.power(1-v1,26)*.85+np.power(1-v2,60)*.55+np.power(1-v1,4)*.10+np.power(1-v2,8)*.06
    vein=np.clip(vein*(0.55+0.45*np.clip(fbm(T,2.8,500+i)*.6+.6,0,1.2)),0,1)
    b=np.array(bases[i],float)*(1+cl[...,None]*.025)+fbm(T,1.0,600+i)[...,None]*2.2
    vc=np.array([128,100,70],float)
    a=b*(1-vein[...,None]*.62)+vc*vein[...,None]*.62
    # мелкие кристаллы/искры
    sp=rng.random((T,T));a+=((sp>.9985)*14)[...,None]
    alb[oy:oy+T,ox:ox+T]=a;hgt[oy:oy+T,ox:ox+T]=-vein*.15+cl*.03;rgh[oy:oy+T,ox:ox+T]=.17+vein*.12+np.clip(cl,0,3)*.02
# швы
for p in (0,T,S):
    for q in range(-3,3):
        k=(p+q)%S;alb[:,k]=alb[:,k]*.0+np.array([184,165,131]);alb[k,:]=np.array([184,165,131]);hgt[:,k]=-1.6+abs(q+.5)*.35;hgt[k,:]=-1.6+abs(q+.5)*.35;rgh[:,k]=.85;rgh[k,:]=.85
save(np.clip(alb,0,255).astype(np.uint8),'marble')
save(normal_from_h(hgt,3.0),'marble-n',q=90)
save((np.clip(rgh,0,1)*255).astype(np.uint8),'marble-r',mode='L',q=85)
# ---------- терраццо пола (тайл 3 м): тёмная матрица, крошка камня, следы полировки
alb=np.zeros((S,S,3))+np.array([58,57,58],float);c=fbm(S,2.4,900);alb+=c[...,None]*5+fbm(S,0.6,901)[...,None]*4
im=Image.fromarray(np.clip(alb,0,255).astype(np.uint8));dr=ImageDraw.Draw(im);hm=Image.new('L',(S,S),0);dh=ImageDraw.Draw(hm)
pal=[(172,168,162),(146,142,137),(104,102,100),(28,28,29),(128,114,96),(158,146,124),(82,80,78)];pw=[.12,.16,.2,.18,.08,.06,.2]
for _ in range(9000):
    cx,cy=rng.random(2)*S;r=rng.choice([1.5,2,3,4,5,7,9],p=[.3,.26,.2,.12,.07,.04,.01])*rng.uniform(.7,1.3)
    col=pal[rng.choice(len(pal),p=pw)];dv=rng.normal(0,7);col=tuple(int(np.clip(v+dv,0,255)) for v in col)
    k=rng.integers(5,9);ang=np.sort(rng.random(k))*2*np.pi;rad=r*rng.uniform(.6,1.0,k)
    for ox in (-S,0,S):
        for oy in (-S,0,S):
            if -20<cx+ox<S+20 and -20<cy+oy<S+20:
                pts=[(cx+ox+rr*np.cos(t),cy+oy+rr*np.sin(t)) for rr,t in zip(rad,ang)];dr.polygon(pts,fill=col);dh.polygon(pts,fill=40)
alb=np.asarray(im).astype(float)
sw=fbm(S,2.8,950);alb*=(1+sw[...,None]*.02)
hh=np.asarray(hm.filter(ImageFilter.GaussianBlur(.8))).astype(float)/255+fbm(S,1.2,960)*.01
pits=rng.random((S,S))>.997;hh-=pits*.25
save(np.clip(alb,0,255).astype(np.uint8),'terrazzo')
save(normal_from_h(hh,4.0),'terrazzo-n',q=90)
rg=.2+np.clip(fbm(S,3.0,970),-2,2)*.05+np.clip(fbm(S,1.5,971),-2,2)*.02+pits*.4
save((np.clip(rg,0,1)*255).astype(np.uint8),'terrazzo-r',mode='L',q=85)
# ---------- хлопковая бумага паспарту (тайл 0.5 м, 512)
n=512;h=fbm(n,1.3,1000)*.5+fbm(n,2.6,1001)*.8
fib=Image.new('L',(n,n),0);df=ImageDraw.Draw(fib)
for _ in range(1800):
    x0,y0=rng.random(2)*n;a=rng.random()*np.pi;l=rng.uniform(4,22);x1,y1=x0+np.cos(a)*l,y0+np.sin(a)*l
    for ox in (-n,0,n):
        for oy in (-n,0,n):df.line([(x0+ox,y0+oy),(x1+ox,y1+oy)],fill=int(rng.uniform(20,60)),width=1)
fh=np.asarray(fib.filter(ImageFilter.GaussianBlur(.6))).astype(float)/255;h=h+fh*2
a=np.array([243,236,223],float)+h[...,None]*3.5-fh[...,None]*10
save(np.clip(a,0,255).astype(np.uint8),'paper',sizes=(512,256))
save(normal_from_h(h,.9),'paper-n',q=90,sizes=(512,256))
