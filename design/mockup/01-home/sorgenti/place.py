import math,random
def ov(a,b,m=0):
    return not (a[0]+a[2]+m<=b[0] or b[0]+b[2]+m<=a[0] or a[1]+a[3]+m<=b[1] or b[1]+b[3]+m<=a[1])
def ring(W,H,cx,cy,rx,ry,n,sw,sh,obst,seed,jit=14,fj=(.9,1.06),m=12,start=200,lab=36):
    rnd=random.Random(seed)
    for _ in range(200000):
        pts=[]
        for i in range(n):
            a2=math.radians(start+i*360/n+rnd.uniform(-jit,jit)); f=rnd.uniform(*fj)
            pts.append((round(cx+rx*f*math.cos(a2)-sw/2),round(cy+ry*f*math.sin(a2)-sh/2),sw,sh))
        R=[(p[0],p[1],sw,sh+lab) for p in pts]
        if not all(r[0]>=0 and r[1]>=0 and r[0]+sw<=W and r[1]+sh+lab<=H for r in R): continue
        if any(ov(r,o,8) for r in R for o in obst): continue
        if any(ov(a,b,m) for i,a in enumerate(R) for b in R[i+1:]): continue
        return pts
    raise Exception('no layout')
