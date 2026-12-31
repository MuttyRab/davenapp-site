# the year on one long table. The camera travels and the phone travels with it, so the days go by behind it.
# usage: days4.py <leg 0|1|2> <spp> <scale%> <threads> <N> <frames,>    leg: purim>av, av>chan, chan>purim
import sys,json;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from things import *
leg,spp,scale,th,N=[int(a) for a in sys.argv[1:6]];only=[int(a) for a in sys.argv[6].split(',')]
D=780;YEAR=['purim','av','chan','purim']
s=reset(spp=spp,w=1280,h=1160,threads=th);s.view_settings.look='AgX - Medium High Contrast';s.cycles.sample_clamp_indirect=4
def ramp(m,cols,noise,scale_,stops):
    # one board, one wall: the colour of each day passes into the next
    t=m.node_tree;b=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeNewGeometry');q=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['Position'],q.inputs[0]);r=t.nodes.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs['From Min'].default_value=stops[0]*M;r.inputs['From Max'].default_value=stops[1]*M;t.links.new(q.outputs[0],r.inputs['Value'])
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=noise;n.inputs['Detail'].default_value=12;t.links.new(g.outputs['Position'],n.inputs['Vector']);nf=n.outputs[0]
    if leg==2:
        # the last wall is the first wall again, so the year can go round
        mv=t.nodes.new('ShaderNodeVectorMath');mv.inputs[1].default_value=(-3*D*M,0,0);t.links.new(g.outputs['Position'],mv.inputs[0]);n2=t.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=noise;n2.inputs['Detail'].default_value=12;t.links.new(mv.outputs[0],n2.inputs['Vector']);mm=t.nodes.new('ShaderNodeMix');t.links.new(r.outputs[0],mm.inputs['Factor']);t.links.new(n.outputs[0],mm.inputs[2]);t.links.new(n2.outputs[0],mm.inputs[3]);nf=mm.outputs[0]
    c=t.nodes.new('ShaderNodeMapRange');c.inputs['From Min'].default_value=.32;c.inputs['From Max'].default_value=.68;t.links.new(nf,c.inputs['Value'])
    out=[]
    for a,e in cols:
        x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*hexl(a),1);x.inputs[7].default_value=(*hexl(e),1);t.links.new(c.outputs[0],x.inputs['Factor']);out.append(x.outputs[2])
    x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';t.links.new(r.outputs[0],x.inputs['Factor']);t.links.new(out[0],x.inputs[6]);t.links.new(out[1],x.inputs[7]);t.links.new(x.outputs[2],b.inputs['Base Color'])
    u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.35 if scale_>1 else .08;u.inputs['Distance'].default_value=.02 if scale_>1 else .003;t.links.new(nf,u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
WALL={'purim':('#bd9a62','#a07f4a'),'av':('#6e6a64','#57544f'),'chan':('#a98f69','#8f7650')};LEDGE={'purim':('#7a5a34','#5e4326'),'av':('#3b3733','#2e2b28'),'chan':('#6f5638','#55402a')}
A,B=YEAR[leg],YEAR[leg+1];XA,XB=leg*D,(leg+1)*D;WY=205
w=mat('wall',(.5,.4,.3),.92);ramp(w,(WALL[A],WALL[B]),1.5,2,(XA+D*.30,XA+D*.74));l=mat('ledge',(.3,.2,.1),.36);ramp(l,(LEDGE[A],LEDGE[B]),5,1,(XA+D*.30,XA+D*.74))
bpy.ops.mesh.primitive_plane_add(size=160,location=(0,WY*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w);box('ledge',-6000,6000,-420,WY+5,-90,0,l,3)
def sun(az,el,t,w,h,e,col,bars=(2,3)):
    g,su=gobo(az,el,t,w,h,bars,800);su.data.energy=e;su.data.color=col
FL=[]
def flames(tops,e,col):
    for x,y,z in tops:light('POINT','c',e,col,(x,y,z+13),size=4.5);FL.append((x,y,z))
def station(k,X):
    # everything stands behind the line the phone travels on
    wc=lambda st,col:windowcard((X-520,-700,330),(X,0,60),420,560,st,col)
    if k=='purim':
        g=antique('#d09a3e',.23);place(letters(14,100,g,22,196),X-30,22,0,6);sun(-40,42,(X+4,150,80),290,330,9,(1,.86,.58));wc(4.2,(1,.90,.66));place(megillah(),X+40,112,0,20)
    if k=='av':
        g=antique('#93836a',.32);place(letters(9,100,g,22,196),X-34,24,0,7)
        t=lathe('stub',[(13,0),(13,20),(12.4,22),(9,21),(3,19),(.01,18.6)],waxm(),64,60);x,y=X+38,-14;t.location=(x*M,y*M,0);lathe('w',[(.01,0),(.6,0),(.5,6),(.01,6.4)],mat('wick',(.02,.015,.01),.9),10).location=(x*M,y*M,18.4*M)
        flames([(x,y,24)],7,(1,.58,.28));wc(1.0,(.62,.72,1));light('AREA','moon',115,(.55,.68,1),(X-420,-260,420),size=160,look=(X-30,0,50)).data.spread=math.radians(70);light('AREA','edge',9,(.70,.80,1),(X-190,60,190),size=16,size_y=200,look=(X-10,-20,60))
    if k=='chan':
        R=bpy.data.objects.new('row',None);bpy.context.collection.objects.link(R);lo=lightsrow(9,R,silver(),waxm(),23,True,7);yaw=math.radians(-4);rx,ry,q=X-42,34,.93;R.location=(rx*M,ry*M,0);R.rotation_euler=(0,0,yaw);R.scale=(q,q,q);lo=[(x*q,z*q) for x,z in lo]
        flames([(rx+x*math.cos(yaw),ry+x*math.sin(yaw),z) for x,z in lo],3.4,(1,.55,.23));wc(.8,(1,.62,.30));o=light('AREA','warm',26,(1,.60,.30),(X-160,-420,260),size=220,look=(X,0,60));o.visible_glossy=False;o.data.spread=math.radians(80)
station(A,XA);station(B,XB)
AIR={'purim':((1,.90,.70),.30,9),'av':((.45,.56,.85),.11,9),'chan':((.55,.5,.75),.035,2.5)}
# the camera, the phone in front of it, and the one light that follows the phone
p,sc=iphone(None);a=math.radians(8);p.rotation_euler=(math.pi/2-a,0,math.radians(-12));P0=Vector((112*M,-62*M,(74.8*math.cos(a)+4*math.sin(a)+.2)*M))
rim=light('AREA','rimR',9,(1,.86,.68),(300,-130,150),size=14,size_y=260,look=(110,-60,70));r0=rim.location.copy()
c=cam((26,-740,112),(26,0,82),61,sx=-.13,sy=.0);c.data.shift_y=.165;c0=c.location.copy()
from bpy_extras.object_utils import world_to_camera_view as w2c
def pose(u):
    e=u*u*u*(u*(6*u-15)+10);d=Vector(((XA+D*e)*M,0,0));c.location=c0+d;p.location=P0+d;rim.location=r0+d;return e
s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5
for i in only:
    e=[pose(min(1,max(0,(i+k)/(N-1)))) for k in(-1,0,1)]
    for k,f in((-1,1),(0,2),(1,3)):
        pose(min(1,max(0,(i+k)/(N-1))))
        for o in(c,p,rim):o.keyframe_insert('location',frame=f)
    for o in(c,p,rim):
        try:cs=o.animation_data.action.fcurves
        except AttributeError:cs=[f for l_ in o.animation_data.action.layers for t_ in l_.strips for b_ in t_.channelbags for f in b_.fcurves]
        for f in cs:
            for q in f.keyframe_points:q.interpolation='LINEAR'
    s.frame_set(2);v=abs(e[2]-e[0])/2*D/437*1280;m=min(1,max(0,(e[1]-.25)/.5));m=m*m*(3-2*m)
    (ca,sa,ra),(cb,sb,rb)=AIR[A],AIR[B];world(tuple(x*(1-m)+y*m for x,y in zip(ca,cb)),sa*(1-m)+sb*m);rim.data.energy=ra*(1-m)+rb*m
    s.render.resolution_percentage=round(scale*(1 if v<6 else .82 if v<18 else .66));bpy.context.view_layer.update()
    F=[]
    for x,y,z in FL:
        q=[w2c(s,c,Vector((x*M,y*M,(z+h)*M))) for h in(1,24)]
        F.append([q[0].x,1-q[0].y,q[1].y-q[0].y])
    json.dump({'c':corners(sc),'fl':F,'v':v,'e':e[1]},open(S+f'days4/{leg}-{i:03d}.json','w'));render(S+f'days4/{leg}-{i:03d}.png');print('DAYS',leg,i,'v%.1f'%v,flush=True)
