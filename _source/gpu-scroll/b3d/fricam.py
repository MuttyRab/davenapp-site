# One Friday in one room, from morning until the candles burn, for a reader who scrolls: the sun goes round, and the camera goes past the candlesticks to the phone.
# One picture in linear light for each step (OpenEXR, half float); the film curve, the flames and the app's screen are put on afterwards.
# usage: fricam.py <desk|port> <spp> <scale%> <threads> <frames 0-120,>
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from room import *
import json
from bpy_extras.object_utils import world_to_camera_view as w2c
fmt,spp,scale,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);only=[int(a) for a in sys.argv[5].split(',')];D=fmt=='desk';NF=121
s=reset(spp=spp,w=1600 if D else 900,h=900 if D else 1350,threads=th);s.render.resolution_percentage=scale;s.view_settings.view_transform='Raw';s.cycles.diffuse_bounces=2;s.cycles.max_bounces=5
SUN=[(0,(1.22,.92,.66)),(.18,(1.22,1.02,.82)),(.42,(1.16,1.05,.92)),(.62,(1.16,.94,.68)),(.78,(1.15,.66,.34)),(.86,(.70,.32,.14)),(.92,(.10,.038,.016)),(.95,(0,0,0)),(1,(0,0,0))]
SKY=[(0,(.40,.40,.44)),(.42,(.50,.49,.49)),(.7,(.38,.36,.37)),(.80,(.24,.23,.27)),(.88,(.13,.15,.24)),(.95,(.055,.075,.145)),(1,(.040,.055,.115))]
CAN=[(0,(0,0,0)),(.845,(0,0,0)),(.875,(1.1,.60,.25)),(.93,(2.2,1.20,.50)),(1,(2.5,1.36,.56))]
key=lambda K,t:[float(np.interp(t,[k[0] for k in K],[k[1][j] for k in K])) for j in range(3)]
def tint(l,c,e):m=max(max(c),1e-6);l.color=[v/m for v in c];l.energy=e*m
if D:
    ph=(64,-52);sticks=((-20,62,.80),(150,72,.80));p,sc,tops=scene('ivory',ph,-13,sticks)
    A,Z,L=(30,-700,122,.682),(132,-662,108,.610),62;aim=90;tgt=lambda u:(74+44*u,40,92);gw,gh=(lambda u:205-45*u),290
else:
    ph=(0,-52);sticks=((-50,66,.80),(52,76,.80));p,sc,tops=scene('ivory',ph,-9,sticks)
    A,Z,L=(0,-760,120,.5),(72,-690,110,.5),98;aim=100;tgt=lambda u:(0+16*u,40,84);gw,gh=(lambda u:170),240
c=cam((30,-700,122),(30,0,90),L);K=1 if D else 1.5
sky=light('AREA','sky',22,(1,1,1),(-420,-520,420),size=320,look=(60,0,80));world((1,1,1),.16);bg=s.world.node_tree.nodes['Background']
fl=[]
for x,y,z in tops:
    f=flamemesh(z+1.5,23,4.0,9);f.location.x=x*M;f.location.y=y*M;f.visible_camera=False;T=f.data.materials[0].node_tree;q=next(n for n in T.nodes if n.type=='EMISSION')
    mu=T.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;T.links.new(q.inputs[0].links[0].from_socket,mu.inputs[6]);T.links.new(mu.outputs[2],q.inputs[0])
    fl.append((f,q,q.inputs[1].default_value,mu.inputs[7],light('POINT','c',1.0,(1,1,1),(x,y,z+13),size=4.5)))
sm=lambda u:u*u*(3-2*u)
for n in only:
    t=n/(NF-1);e=.35*t+.65*sm(t);x,y,z,at=[a+(b-a)*e for a,b in zip(A,Z)];c.location=(x*M,y*M,z*M);c.rotation_euler=Vector((0,-y,aim-z)).to_track_quat('-Z','Y').to_euler();c.data.shift_x=c.data.shift_y=0;bpy.context.view_layer.update()
    v=w2c(s,c,Vector((ph[0]*M,ph[1]*M,75*M)));c.data.shift_x=(v.x-at)/K
    base=w2c(s,c,Vector((ph[0]*M,ph[1]*M,0)));low=(.040-.012*e) if D else .083;c.data.shift_y=(base.y-low)*(9/16 if D else 1)
    k=key(SKY,t);tint(sky.data,k,22);m=max(k);bg.inputs[0].default_value=(*[v/m for v in k],1);bg.inputs[1].default_value=.16*m
    k=key(CAN,t);on=k[0]>0
    for f,q,q0,hue,l in fl:
        f.hide_render=not on;l.hide_render=not on
        if on:
            tint(l.data,k,1.0);m=max(k)
            q.inputs[1].default_value=q0*m;hue.default_value=(*[v/m for v in k],1)
    k=key(SUN,t);ex=[]
    if max(k)>0:
        u=min(1,t/.86);g,su=gobo(-58+106*u,15+20*math.sin(math.pi*min(1,u*1.02))-9*u,tgt(u),gw(u),gh,(1,1));tint(su.data,k,10);ex=[g,su]
    bpy.context.view_layer.update();F=[]
    for x,y,z in tops:a,b=w2c(s,c,Vector((x*M,y*M,(z+1)*M))),w2c(s,c,Vector((x*M,y*M,(z+26)*M)));F.append([a.x,1-a.y,b.y-a.y])
    o=OUT(S+f'fri/{fmt}-{n:03d}.json',S);json.dump({'c':corners(sc),'f':F,'t':t},open(o,'w'))
    s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='DWAA'
    render(S+f'fri/{fmt}-{n:03d}.exr',True);print('FRI',n,flush=True)
    for q in ex:bpy.data.objects.remove(q,do_unlink=True)
