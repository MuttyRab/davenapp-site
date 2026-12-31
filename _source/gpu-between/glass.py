# where the screen lies in the picture, exactly, from the numbers of the camera alone (no render needed). The .json of a moment holds them.
import numpy as np
# the screen in zones, each a light of its own (left, right, top, foot; shares of its breadth and height): the lower, the finer, for its foot is what the table mirrors
_R,_C=(.64,.7,.76,.82,.88,.94,1),(0,.12,.37,.63,.88,1);ZONES=((0,1,0,.4),(0,1,.4,.64))+tuple((a,b,c,d) for c,d in zip(_R,_R[1:]) for a,b in zip(_C,_C[1:]))
def means(page):
    h,w=page.shape[:2];return [page[round(h*c):round(h*d),round(w*a):round(w*b)].mean((0,1)) for a,b,c,d in ZONES]     # page in linear light
def crop(j,w,h,more=14):
    x=[a*w for a,_ in j['c']];y=[b*h for _,b in j['c']];k=lambda v,m:int(min(m,max(0,v)));a=(k(min(x)-more,w-1),k(min(y)-more,h-1),k(max(x)+more+1,w),k(max(y)+more+1,h));return a if a[2]>a[0] and a[3]>a[1] else(0,0,1,1)
def plane(j):
    a,b,c,d=[np.array(p,float) for p in j['screen']];return a,b-a,d-a                        # its corner, its breadth, its height (world)
def look(j,w,h,x,y,lx=0.,ly=0.):
    """u, v on the screen for the picture points x, y (pixels), through the point lx, ly of the lens (a disc of radius 1)"""
    C=np.array(j['camera'],float);k=j['sensor']/j['lens'];m=max(w,h);X=((x-w/2)/m+j['shift'][0])*k;Y=((h/2-y)/m+j['shift'][1])*k;F=j['focus'];r=j['lens']*1e-3/(2*j['fstop'])
    ox,oy=lx*r,ly*r;dx,dy=X*F-ox,Y*F-oy;o=[C[i,0]*ox+C[i,1]*oy+C[i,3] for i in range(3)];d=[C[i,0]*dx+C[i,1]*dy-C[i,2]*F for i in range(3)]
    a,e,f=plane(j);n=np.cross(e,f);t=sum(n[i]*(a[i]-o[i]) for i in range(3))/sum(n[i]*d[i] for i in range(3));p=[o[i]+t*d[i]-a[i] for i in range(3)];return sum(p[i]*e[i] for i in range(3))/(e@e),sum(p[i]*f[i] for i in range(3))/(f@f)
def place(j,w,h):
    Y,X=np.mgrid[0:h,0:w].astype(float);return look(j,w,h,X+.5,Y+.5)
def disc(a,b):
    r=np.sqrt(a);t=2*np.pi*b;return r*np.cos(t),r*np.sin(t)
def rays(n,reach=1.5):
    """n places in a pixel's own window and on the lens, with their weights: Cycles' Blackman-Harris, which Blender sets twice as wide as its filter_width says (1.5 pixels each way)"""
    bh=lambda t:.35875+.48829*np.cos(np.pi*t/reach)+.14128*np.cos(2*np.pi*t/reach)+.01168*np.cos(3*np.pi*t/reach)
    for i in range(1,n+1):
        q=[(i*g)%1 for g in(.8566748838545029,.733891856627126,.6287067210378087,.5385972572236101)];dx,dy=(q[0]*2-1)*reach,(q[1]*2-1)*reach;yield dx,dy,*disc(q[2],q[3]),bh(dx)*bh(dy)
def shown(u,v,W=66.6,H=144.8):
    """is this place of the screen a shining one: its rounded corners and the island (kit.py: iphone)"""
    f=lambda x,y,w,h,r:np.maximum(np.abs(x)-w/2+r,0)**2.35+np.maximum(np.abs(y)-h/2+r,0)**2.35<=r**2.35   # the corners of kit.py: rr
    x,y=(u-.5)*W,(.5-v)*H;return f(x,y,W,H,9.9)&~f(x,y-(H/2-5.2),20.6,6.0,2.99)
def cover(j,w,h,n=640):
    """how much of every pixel is screen, if nothing stands before it"""
    x0,y0,x1,y1=crop(j,w,h);Y,X=np.mgrid[y0:y1,x0:x1].astype(float);a=0;W=0
    for dx,dy,lx,ly,g in rays(n):
        u,v=look(j,w,h,X+.5+dx,Y+.5+dy,lx,ly);a=a+g*shown(u,v);W+=g
    return (a/W).astype(np.float32)
