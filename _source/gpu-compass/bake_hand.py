# bake_hand.py: the arrow's mesh made once, with true normals, so every machine renders the same arrow. Writes hand.npz
import sys,re,math,hashlib,numpy as np
S='/tmp/claude-0/s/286183541315/scratchpad/cmp/'
src=open(S+'scene-one-skin.py').read()
i=src.index("hub=lathe('hub'");head=src[:i]
sys.argv=['scene.py','port','1','10',sys.argv[1] if len(sys.argv)>1 else '3','/tmp/none','0']
exec(compile(head,S+'scene.py','exec'),globals())
k=.89*PT;LIMB=[((0,62*k),(0,-78*k)),((0,62*k),(-56*k,6*k)),((0,62*k),(56*k,6*k))]
def near(p,a,b):
    a=np.array(a);b=np.array(b);u=(b-a);n=np.linalg.norm(u);u=u/n;w=np.clip((p-a)@u,0,n);return a+u*w
import os;HUB=os.environ.get('HUB','even');OUT=os.environ.get('OUT',S+'hand.npz');out={};K=math.radians(4.5);TOP=np.array([0,62*k])
for name,o in(('hand',h1),('inlay',h2)):
    me=o.data;co=np.array([v.co[:] for v in me.vertices])/M;me.calc_loop_triangles();T=np.array([t.vertices[:] for t in me.loop_triangles]);
    if len(sys.argv)>1:print(name,'verts',len(co),'faces',len(me.polygons),'tris',len(T),'union',hashlib.md5(np.round(co,5).tobytes()+T.tobytes()).hexdigest()[:10])
    N=[];keep=[];worst=0;far=[]
    zm=(co[:,2].min()+co[:,2].max())/2
    for t in T:
        p=co[t];g=np.cross(p[1]-p[0],p[2]-p[0]);a=np.linalg.norm(g)
        if a<1e-15:print("no area at all",t);continue
        g/=a;h=math.hypot(g[0],g[1])
        if h<.02:
            if (g[2]>0)!=(p[:,2].mean()>zm):g=-g;t=t[::-1]
            keep.append(t);N.append([g]*3);continue
        c=p.mean(0)[:2];best=None
        for A,B in LIMB:
            q=near(c,A,B);d=c-q;l=np.linalg.norm(d)
            if l<1e-6:continue
            d/=l
            for sg in(1,-1):
                e=np.linalg.norm(d*h-sg*g[:2])
                if best is None or e<best[0]:best=(e,A,B,d,sg)
        e,A,B,dc,sg=best;row=[]
        if sg<0:g=-g;t=t[::-1];p=p[::-1]
        if e>.1:far.append((round(a/2,6),round(e,2),np.round(c,2).tolist(),np.round(g,2).tolist()))
        for v in p:
            q=near(v[:2],A,B);d=v[:2]-q;l=np.linalg.norm(d);d=d/l if l>.05 else dc
            if d@dc<.9:d=dc
            # the metal is a little crowned along every limb, as if polished by hand, so light runs along it; round the ends the curve goes on without a break
            u=np.array(B)-np.array(A);n_=np.linalg.norm(u);u/=n_;t_=2*np.clip((v[:2]-np.array(A))@u,0,n_)/n_-1;side=np.array([-u[1],u[0]]);side=side if d@side>=0 else -side
            f=math.asin(np.clip(d@u,-1,1));f=K*t_ if abs(f)<.01 else math.copysign(K+abs(f)*(1-2*K/math.pi),f);d=side*math.cos(f)+u*math.sin(f)
            if np.linalg.norm(q-TOP)<1e-6 and d@dc>.5:
                # the end all three limbs share: one rule for it, whichever limb a triangle came from. It runs on from the sides of the two slanting limbs without a step
                r0=v[:2]-q;r0=r0/np.linalg.norm(r0) if np.linalg.norm(r0)>.05 else dc
                if HUB=='even':
                    ph=math.atan2(r0[0],r0[1])
                    if abs(ph)<=math.pi/4+.02:ph*=.9;d=np.array([math.sin(ph),math.cos(ph)])
                else:
                    A_,B_=map(np.array,LIMB[int(HUB)]);u=(B_-A_)/np.linalg.norm(B_-A_);s_=np.array([-u[1],u[0]]);s_=s_ if r0@s_>=0 else -s_;f=math.asin(np.clip(r0@u,-1,1))
                    if f<=.01:f=-K if abs(f)<.01 else -(K+abs(f)*(1-2*K/math.pi));d=s_*math.cos(f)+u*math.sin(f)
            row.append([d[0]*h,d[1]*h,g[2]])
        keep.append(t);N.append(row)
    N=np.array(N,'f4');N/=np.linalg.norm(N,axis=2,keepdims=True);out[name+'_v']=co.astype('f4');out[name+'_t']=np.array(keep,'i4');out[name+'_n']=N;print(name,'kept',len(keep),'of',len(T),'farthest normal from its limb',len(far),sorted(far,reverse=True)[:8])
np.savez_compressed(OUT,**out)
