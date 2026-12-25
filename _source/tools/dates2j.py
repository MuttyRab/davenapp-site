# The dates film: one long table, three days on it. The camera travels and the phone travels with it, so the days go by behind it.
# In every close look the whole date and the whole phone stand in one picture, side by side, in a wide cut and in a tall one. Every picture is rendered; none is worked out from its neighbours.
# usage: dates.py <desk|port> <leg 0|1|2> <spp> <scale%> <threads> <frames 0..251,>      leg: purim>av, av>chan, chan>purim
import os,sys,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from things import *
fmt=sys.argv[1];leg,spp,scale,th=[int(a) for a in sys.argv[2:6]];only=[int(a) for a in sys.argv[6].split(',')]
DESK=fmt=='desk';RW,RH=(1600,1000) if DESK else (880,1100)
D=292;NP,NT,DAY=61,72,252;YEAR=['purim','av','chan','purim'];DAYS=range(leg-1,leg+3)       # the two days of this leg, and a neighbour on either side
s=reset(spp=spp,w=RW,h=RH,threads=th);s.view_settings.look='AgX - Medium High Contrast';s.cycles.sample_clamp_indirect=4
def pch(X,Y):
    # one speed curve through the marks, never standing still between them and never turning back (Fritsch-Carlson)
    X=np.array(X,float);Y=np.array(Y,float);h=np.diff(X);d=np.diff(Y)/h;m=np.zeros(len(X));m[0]=d[0];m[-1]=d[-1]
    for i in range(1,len(X)-1):w1,w2=2*h[i]+h[i-1],h[i]+2*h[i-1];m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    def f(x):
        i=int(np.clip(np.searchsorted(X,x,side='right')-1,0,len(h)-1));t=(x-X[i])/h[i];t2=t*t;t3=t2*t
        return float(Y[i]*(2*t3-3*t2+1)+h[i]*m[i]*(t3-2*t2+t)+Y[i+1]*(3*t2-2*t3)+h[i]*m[i+1]*(t3-t2))
    return f
path=pch([0,20,56,80,158,184,200,251],[0,7,33,41,50,69,83,132])
def ramp(m,table,noise,scale_):
    # one board, one wall: the colour of each day passes into the next, and the fourth day is the first again, grain and all
    t=m.node_tree;b=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeNewGeometry');q=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['Position'],q.inputs[0]);grain={}
    def look(j):
        o=j//3
        if o not in grain:
            mv=t.nodes.new('ShaderNodeVectorMath');mv.inputs[1].default_value=(-3*o*D*M,0,0);t.links.new(g.outputs['Position'],mv.inputs[0]);n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=noise;n.inputs['Detail'].default_value=12;t.links.new(mv.outputs[0],n.inputs['Vector'])
            c=t.nodes.new('ShaderNodeMapRange');c.inputs['From Min'].default_value=.32;c.inputs['From Max'].default_value=.68;t.links.new(n.outputs[0],c.inputs['Value']);grain[o]=(n.outputs[0],c.outputs[0])
        nf,cf=grain[o];x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';a,e=table[YEAR[j%3]];x.inputs[6].default_value=(*hexl(a),1);x.inputs[7].default_value=(*hexl(e),1);t.links.new(cf,x.inputs['Factor']);return x.outputs[2],nf
    col,nf=look(DAYS[0])
    for j in DAYS[1:]:
        r=t.nodes.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs['From Min'].default_value=(j-1+.30)*D*M;r.inputs['From Max'].default_value=(j-1+.74)*D*M;t.links.new(q.outputs[0],r.inputs['Value'])
        c2,n2=look(j);x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';t.links.new(r.outputs[0],x.inputs['Factor']);t.links.new(col,x.inputs[6]);t.links.new(c2,x.inputs[7]);col=x.outputs[2]
        if n2!=nf:y=t.nodes.new('ShaderNodeMix');t.links.new(r.outputs[0],y.inputs['Factor']);t.links.new(nf,y.inputs[2]);t.links.new(n2,y.inputs[3]);nf=y.outputs[0]
    t.links.new(col,b.inputs['Base Color'])
    u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.35 if scale_>1 else .08;u.inputs['Distance'].default_value=.02 if scale_>1 else .003;t.links.new(nf,u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
WALL={'purim':('#bd9a62','#a07f4a'),'av':('#6e6a64','#57544f'),'chan':('#a98f69','#8f7650')};LEDGE={'purim':('#7a5a34','#5e4326'),'av':('#3b3733','#2e2b28'),'chan':('#6f5638','#55402a')}
A,B=YEAR[leg],YEAR[leg+1];XA,XB=leg*D,(leg+1)*D;WY=205
w=mat('wall',(.5,.4,.3),.92);ramp(w,WALL,1.5,2);l=mat('ledge',(.3,.2,.1),.36);ramp(l,LEDGE,5,1)
bpy.ops.mesh.primitive_plane_add(size=160,location=(0,WY*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w);box('ledge',-6000,6000,-420,WY+5,-90,0,l,3)
def sun(az,el,t,w,h,e,col,bars=(2,3)):
    g,su=gobo(az,el,t,w,h,bars,800);su.data.energy=e;su.data.color=col;WIN.append((g,su))
FL=[];WIN=[]
def flames(tops,e,col,L):
    for x,y,z in tops:light('POINT','c',e,col,(x,y,z+13),size=4.5);FL.append((x,y,z,L))
def small(o,k,x,y,yaw=0):o.scale=(k,k,k);return place(o,x,y,0,yaw)
def megcase():
    # a megillah in its gilt case, with its own name round it
    g=antique('#d2a045',.2);d=antique('#a8772c',.34);k=[]
    P=[(.01,0),(23,0),(24,1.5),(24,4),(21.5,6),(20.5,9),(21.5,12),(23.5,13.5),(23.5,17),(21,19),(20,21),(20,45),(21.2,46),(21.2,48),(20,49),(20,83),(21.2,84),(21.2,86),(20,87),(20,111),(21,113),(23.5,115),(23.5,118.5),(21.5,120),(19.5,123),(16.5,126.5),(12,129.5),(7,131.5),(4.2,133),(3.4,135),(3.4,137.5),(6.4,138.6),(6.8,140),(6.4,141.4),(3.8,142.4),(5.6,144.4),(6.4,147.4),(5.6,150.4),(3.4,152.4),(.01,153)]
    k.append(lathe('case',P,g,128,30));k.append(lathe('band',[(20.02,49.6),(20.35,50),(20.35,82),(20.02,82.4)],mat('enamel',hexl('#0d1f1a'),.16,0,Coat_Weight=.6),128,30))
    for z,n,rr_ in((33,18,1.5),(99,18,1.5)):
        for i in range(n):
            a_=2*math.pi*i/n;bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=rr_*M*1.5,location=(20.2*M*math.cos(a_),20.2*M*math.sin(a_),z*M));o=bpy.context.object;o.scale=(1,1,1.9);o.data.materials.append(g);[setattr(f,'use_smooth',True) for f in o.data.polygons];k.append(o)
    for t_,z,H_ in(('מגילת',68,12),('אסתר',52.2,12)):
        c_=bpy.data.curves.new('t','FONT');c_.body=t_[::-1];c_.font=bpy.data.fonts.load(S+'frank500.ttf',check_existing=True);c_.size=1;c_.align_x='CENTER';c_.resolution_u=12;o=bpy.data.objects.new('t',c_);bpy.context.collection.objects.link(o);bpy.context.view_layer.update();k_=H_/.62;c_.size=k_*M;c_.extrude=.7*M;c_.bevel_depth=.35*M;c_.offset=.12*M;bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
        import bmesh as _b;bm=_b.new();bm.from_mesh(me)
        for step in range(-20,21,2):_b.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(step*M,0,0),plane_no=(1,0,0))
        bm.to_mesh(me);bm.free()
        for v in me.vertices:
            th_=v.co.x/(20.45*M);R_=20.45*M+v.co.z;v.co=(R_*math.sin(th_),-R_*math.cos(th_),v.co.y+z*M)
        me.materials.clear();me.materials.append(antique('#f6d48c',.22));o=bpy.data.objects.new('name',me);bpy.context.collection.objects.link(o);k.append(o)
    return parent(k,'megcase')
def coin(x,y):
    o=lathe('coin',[(.01,0),(7.6,0),(8.1,.4),(8.1,1.5),(7.7,1.9),(7.1,1.9),(6.8,1.55),(.01,1.55)],antique('#b9b2a2',.24),72,30);o.location=(x*M,y*M,0);return o
def station(k,X):
    # everything stands behind the line the phone travels on, and to the left of where it stops
    L=X+(8 if DESK else 22);K=1.32 if DESK else 1
    if k=='purim':
        g=antique('#d09a3e',.23);sun(-40,42,(X+4,150,80),290,330,9,(1,.86,.58),(3,1));small(megcase(),.86 if DESK else .80,X+(14 if DESK else 20),22,(15 if DESK else 21));[coin(X+(-42 if DESK else 12)+dx,(-26 if DESK else -42)+dy) for dx,dy in((0,0),(17,-9),(7,15))]
    if k=='av':
        
        q=.86;t=lathe('stub',[(13*q,0),(13*q,20*q),(12.4*q,22*q),(9*q,21*q),(3*q,19*q),(.01,18.6*q)],waxm(),64,60);x,y=X+(22 if DESK else 26),2;t.location=(x*M,y*M,0);lathe('w',[(.01,0),(.6,0),(.5,6),(.01,6.4)],mat('wick',(.02,.015,.01),.9),10).location=(x*M,y*M,18.4*q*M)
        flames([(x,y,24*q)],7,(1,.58,.28),19);light('AREA','moon',78,(.55,.68,1),(X-130,-420,420),size=160,look=(X-30,0,50)).data.spread=math.radians(40);light('AREA','edge',9,(.70,.80,1),(X-190,60,190),size=16,size_y=200,look=(X-10,-20,60))
    if k=='chan':
        R=bpy.data.objects.new('row',None);bpy.context.collection.objects.link(R);lo=lightsrow(9,R,silver(),waxm(),18.6,True,7);yaw=math.radians(-4);rx,ry,q=X+(8 if DESK else 22),-4,.60 if DESK else .44;R.location=(rx*M,ry*M,0);R.rotation_euler=(0,0,yaw);R.scale=(q,q,q);lo=[(x*q,z*q) for x,z in lo]
        flames([(rx+x*math.cos(yaw),ry+x*math.sin(yaw),z) for x,z in lo],3.4,(1,.55,.23),27*q);o=light('AREA','warm',26,(1,.60,.30),(X-120,-420,260),size=220,look=(X,0,60));o.visible_glossy=False;o.data.spread=math.radians(48)
for j in DAYS:station(YEAR[j%3],j*D)
# a window shuts out its own sun and nothing else
for o in [o for o in bpy.context.scene.objects if o.type=='LIGHT']:
    other=[g for g,su in WIN if su!=o]
    if other:
        k=bpy.data.collections.new('free of '+o.name)
        for g in other:k.objects.link(g)
        o.light_linking.blocker_collection=k
        for q in k.collection_objects:q.light_linking.link_state='EXCLUDE'
PANE={'purim':(4.2,(1,.90,.66)),'av':(1.0,(.62,.72,1)),'chan':(2.6,(1,.74,.46))}
# the window the glass and the gold see travels with the phone, and takes the light of the day it comes to
card=windowcard((XA-520,-700,330),(XA,0,60),420,560,1,(1,1,1),(3,1));cd0=card.location.copy();EM=[n for m in bpy.data.materials if m.name.startswith('pane') for n in m.node_tree.nodes if n.type=='EMISSION']
AIR={'purim':((1,.90,.70),.30,9),'av':((.45,.56,.85),.11,9),'chan':((.55,.5,.75),.035,2.5)}
from bpy_extras.object_utils import world_to_camera_view as w2c
p,sc=iphone(None);a=math.radians(6);P0=Vector((108*M,-62*M,(74.8*math.cos(a)+4*math.sin(a)+.2)*M))
gl=bpy.data.materials['bezel'].node_tree.nodes['Principled BSDF'];gl.inputs['Specular IOR Level'].default_value=.12
rim=light('AREA','rimR',7,(1,.86,.68),(300,-130,150),size=14,size_y=260,look=(110,-60,70));r0=rim.location.copy()
LENS=55;c=cam((60,-452,112),(60,0,112-9),LENS);c.data.sensor_fit='HORIZONTAL';c.data.dof.use_dof=True
sm=lambda t:(lambda t:t*t*t*(t*(6*t-15)+10))(min(1,max(0,t)));mixv=lambda a,b,t:a+(b-a)*t
def pose(m):
    # z: how close the camera stands (0 the whole day, 1 the date and its prayer). e: how far along the table
    n=path(min(DAY-1,max(0,m)))+(m-min(DAY-1,max(0,m)))*.6
    if n<NP-1:z,e=sm(n/(NP-1)),0
    else:z,e=1-sm((n-NP)/48),sm((n-NP-5)/(NT-6))
    X=Vector(((XA+D*e)*M,0,0));p.location=P0+X;p.rotation_euler=(math.pi/2-a,0,math.radians(-13+8*z));rim.location=r0+X;card.location=cd0+Vector((D*e*M,0,0))
    wd=mixv(.190,.245,z) if DESK else mixv(.375,.500,z);dist=71.5/wd*LENS/36;c.location=Vector((108+(mixv(-46,-34,z) if DESK else mixv(-6,8,z)),-62-dist,mixv(112,96,z)))*M+X
    bpy.context.view_layer.update()
    q=c.matrix_world.inverted()@p.location;fx,fy=q.x/-q.z*LENS/36,q.y/-q.z*LENS/36                      # where the phone stands with no shift, in widths of the picture
    tx,ty=(mixv(.775,.800,z)-.5,mixv(.012,.004,z)) if DESK else (mixv(.690,.715,z)-.5,mixv(.02,.005,z))    # and where it should
    c.data.shift_x,c.data.shift_y=fx-tx,fy-ty
    c.data.dof.focus_distance=-q.z+mixv(.10,.22,z);c.data.dof.aperture_fstop=mixv(1.7,1.5,z) if DESK else mixv(1.5,1.3,z)
    return z,e
s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5
SUNS=[(su,su.data.energy) for g,su in WIN]
def dusk(e):
    # the sun of Purim goes as its table goes: nothing gold is left on the wall of Tisha B'Av
    k=(1-sm((e-.35)/.5)) if leg==0 else 0
    for su,en in SUNS:su.data.energy=en*k
def chain(o):
    r=[]
    while o:r.append(o);o=o.parent
    return r
if __name__=='__main__':
    XP=0 if leg==0 else 3*D
    for n in only:
        q=[pose(n+k) for k in(-1,0,1)]
        for k,f in((-1,1),(0,2),(1,3)):
            pose(n+k)
            for o,d in((c,('location',)),(p,('location','rotation_euler')),(rim,('location',)),(card,('location',)),(c.data,('shift_x','shift_y')),(c.data.dof,('focus_distance','aperture_fstop'))):
                for w_ in d:o.keyframe_insert(w_,frame=f)
        s.frame_set(2);z,e=q[1];dusk(e);v=abs(q[2][1]-q[0][1])/2*D*(mixv(.190,.245,z) if DESK else mixv(.375,.500,z))/71.5*RW;m=sm((e-.2)/.6)
        (ca,sa,ra),(cb,sb,rb)=AIR[A],AIR[B];world(tuple(x*(1-m)+y*m for x,y in zip(ca,cb)),sa*(1-m)+sb*m);rim.data.energy=ra*(1-m)*.8+rb*m*.8
        (pa,ka),(pb,kb)=PANE[A],PANE[B]
        for q_ in EM:q_.inputs[0].default_value=(*[(x*pa*(1-m)+y*pb*m)/(pa*(1-m)+pb*m) for x,y in zip(ka,kb)],1);q_.inputs[1].default_value=pa*(1-m)+pb*m
        s.render.resolution_percentage=scale;bpy.context.view_layer.update();F=[]
        for x,y,z_,L_ in FL:
            g_=[w2c(s,c,Vector((x*M,y*M,(z_+h)*M))) for h in(1,L_)]
            F.append([g_[0].x,1-g_[0].y,g_[1].y-g_[0].y])
        name=f'{fmt}-{leg*DAY+n:03d}'
        if os.environ.get('BORDER'):
            x0,x1,y0,y1=[float(v) for v in os.environ['BORDER'].split(',')];r=s.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,y0,y1
        out=os.environ['OUT']+name
        if os.path.exists(out+'.png') and os.path.exists(out+'.json'):continue
        json.dump(dict(json.load(open(os.environ['OLD']+name+'.json')) if os.environ.get('OLD') else {},c=corners(sc),fl=F,v=v,e=e,z=z),open(out+'.json','w'));print('DATES',name,flush=True)
