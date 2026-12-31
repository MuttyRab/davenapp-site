# FROM THE WATCH TO THE SIDDUR: one house, one shot. The Watch stands on its stone sill (../gpu-watch/film.py), the seforim on their table (../gpu-between/between.py), and the table stands under the sill, before the same wall.
# The camera draws back from the Watch, sinks past the edge of the sill and comes to stand before the books. The first picture is the last one of the Watch's film, the last picture the shelf film's picture 10, where the siddur is about to be taken down.
# usage: sink.py <desk|port> <spp> <scale%> <threads> <frames of N-1> [N]      LOOK=1: a plain picture; without it the layers (../RENDERING.md), out of which every picture is put together (put.py)
import sys,os,json,math;H=os.path.dirname(os.path.abspath(__file__))
form,SPP,SCALE,TH,ONLY=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),[int(a) for a in sys.argv[5].split(',')];NN=int(sys.argv[6]) if len(sys.argv)>6 else 49
sys.path[:0]=[H+'/../gpu-days/b3d',H+'/../gpu-between'];ONLY_=ONLY
def src_(p):return open(p).read().replace('__file__',repr(p))
# --- the Watch, as the last picture of its film leaves it
P=H+'/../gpu-watch/film.py';sys.argv=[P,str(SPP),str(SCALE),str(TH),'61','60','film',form];K=src_(P).split("\nPRINT=os.environ")[0]
# its sill had no end; here it has an edge, a front and an underside. The top, as far as the film sees it, is the same to the grain
EDGE,THICK=-85.,46.
a_=K.index('def fl(a,b):');b_=K.index("grid('sill'")
K=K[:a_]+'''R_=6.
def fl(a,b):
    x=(a-.5)*1800;top=215-EDGE-R_;q=R_*math.pi/2;face_=THICK-2*R_;s_=b*(top+q+face_+q+290);t1=np.clip((s_-top)/q,0,1)*math.pi/2;t2=np.clip((s_-top-q-face_)/q,0,1)*math.pi/2
    y=215-np.minimum(s_,top)-R_*np.sin(t1)+R_*(1-np.cos(t2))+np.clip(s_-top-q-face_-q,0,None);z=-R_*(1-np.cos(t1))-np.clip(s_-top-q,0,face_)-R_*np.sin(t2);v_=(215-s_)/420+.4;u=x/420+.13;h=bil(wall,u,v_)*.22-.25;an=t1+t2;ny,nz=-np.sin(an),np.cos(an)
    return np.stack([x,y+h*ny,z+h*nz],-1),np.stack([u,1-v_],-1)
'''+K[b_:].replace("grid('sill',1100,340,fl,lm)","grid('sill',1100,430,fl,lm)")
exec(compile(K,P,'exec'));D_=D;WP,WSC,WC=p,sc,c
u=1.;yaw=58-92*sm(u*.92+.04);WP.rotation_euler=(math.radians(80),0,math.radians(yaw));WC.location=P0+Vector((A(10,6)*(u-.5)*2,A(40,34)*u,-8*u))*M
day=sm((u-.02)/.42);sun.data.energy=.2+5.0*day;W0=((.62,.74,.95),.10+.16*day);sk.data.energy=10+26*day;az=math.radians(-74+40*u);el=math.radians(25+17*u);d_=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)));sun.rotation_euler=d_.to_track_quat('Z','Y').to_euler()
bpy.context.view_layer.update();s=bpy.context.scene
cam_=lambda o:dict(loc=o.matrix_world.translation.copy(),rot=o.matrix_world.to_quaternion(),lens=o.data.lens,sx=o.data.shift_x,sy=o.data.shift_y,foc=o.data.dof.focus_distance,fst=o.data.dof.aperture_fstop)
B0=cam_(WC);mine=list(s.objects);CS=list(cs);ZS_=Zs
# --- the seforim, as picture 10 of their film shows them
from seforim import *
P=H+'/../gpu-between/between.py';K=src_(P);K=K[K.index("w=mat('wall'"):K.index('from layers import setup')];D=D_;A=lambda d,p:d if D_ else p;F=form;exec(compile(K,P,'exec'));N=NN
u=20/220;c.location=(cx(u)*M,cy(u)*M,cz(u)*M);c.rotation_euler=(R0.x+math.radians(tilt(u)),R0.y,0);c.data.shift_x=sx(u);c.data.shift_y=sy(u);c.data.dof.focus_distance=(foc(u)-cy(u))*M;c.data.dof.aperture_fstop=stop(u)
d=Vector((trav(u)*M,0,0));g.location=g0+d;rim.location=r0+d;soft.location=s0+d
for k,(q,bx,by) in enumerate(R):f=out[k](u);q.location=((bx+0)*M,(by-f)*M,0)
a.location.y=(10-26*smooth([(0,0),(.2,1),(.34,1)])(u))*M
e=inn(u);p.location=((PX+A(230,190)*e)*M,(PY-A(120,60)*e)*M,PZ*M);edge.data.energy=10*(1-e)
key.location=((kx(u)-150)*M,-420*M,430*M);v=Vector((kx(u)*M,0,120*M))-key.location;key.rotation_euler=v.to_track_quat('-Z','Y').to_euler();key.data.energy=ke(u)
W1=((.75,.62,.48),.17);books=[o for o in s.objects if o not in mine]
OX,OY,OZ=-42,-70,(-424 if D_ else -500);room=bpy.data.objects.new('table',None);s.collection.objects.link(room);room.location=(OX*M,OY*M,OZ*M)
for o in books:
    if not o.parent:o.parent=room
bpy.context.view_layer.update();B1=cam_(c)
# a second window's light on the wall between the two: it lies above what the shelf's film sees
g2,su2=gobo(-50,29,(40,120,(400 if D_ else 470)),430,250,(1,2),900,arch=False);su2.data.color=(1,.77,.50);su2.data.energy=10
for o in(g2,su2):o.parent=room
# --- every lamp lights its own scene, and only that one's things throw its shadows
def coll(n,L):
    k=bpy.data.collections.new(n)
    for o in L:
        if o.type in('MESH','CURVE','FONT'):k.objects.link(o)
    return k
KW=coll('of the watch',mine);wallp=[o for o in books if o.type=='MESH' and o.data.materials and o.data.materials[0]==w];KB=coll('of the table',[o for o in books]);KS=coll('lit by the way',wallp);KG=coll('the second window',[g2])
lamps0=[o for o in mine if o.type=='LIGHT'];lamps1=[o for o in books if o.type=='LIGHT']
for L_,k,b_ in((lamps0,KW,KW),(lamps1,KB,KB),([su2],KS,KG)):
    for o in L_:o.light_linking.receiver_collection=k;o.light_linking.blocker_collection=b_
E={o:o.data.energy for o in lamps0+lamps1+[su2]};gd=(Vector((math.sin(math.radians(-50))*math.cos(math.radians(29)),-math.cos(math.radians(-50))*math.cos(math.radians(29)),math.sin(math.radians(29)))));G0=g.location.copy();G2=g2.location.copy()
# --- the camera
FW,FH=(1600,900) if D_ else (1080,1940);TOP=(0,0) if D_ else (800,140)      # on a phone the picture is as high as the window: at first the Watch stands low in it, under its words; at the end the siddur stands high, over its own
BH=900 if D_ else 1000;s.render.resolution_x,s.render.resolution_y=FW,FH;big=max(FW,FH);C=bpy.data.cameras.new('way');CO=bpy.data.objects.new('way',C);s.collection.objects.link(CO);s.camera=CO;C.sensor_width=36*big/FW;C.clip_end=1000;C.clip_start=.001;C.dof.use_dof=True;CO.rotation_mode='QUATERNION'
ease=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)));quint=lambda t:(lambda t:t*t*t*(t*(6*t-15)+10))(min(1,max(0,t)));L=lambda a,b,t:a+(b-a)*t
ms=lambda u:quint((u-.06)/.94)*.35+ease((u-.06)/.94)*.65;WIDE_=.62 if D_ else .10            # half way it stands further back than at either end: there the Watch above and the siddur below are in one picture
def stand(u):
    k=ease(u/.62);m=ms(u);b=ease(u/.46)*(1-ease((u-.46)/.54))
    d0,d1=-B0['loc'].y,-B1['loc'].y;y=-d0*(d1/d0)**k*(1+WIDE_*b);CO.location=(L(B0['loc'].x,B1['loc'].x,k),y,L(B0['loc'].z,B1['loc'].z,m));CO.rotation_quaternion=B0['rot'].slerp(B1['rot'],m)
    C.lens=math.exp(L(math.log(B0['lens']),math.log(B1['lens']),k));C.shift_x=L(B0['sx'],B1['sx'],k)*FW/big;C.shift_y=(L(B0['sy'],B1['sy'],k)*FW+L(TOP[0],TOP[1],m)+BH/2-FH/2)/big
    # what is sharp: the Watch, then the edge of its sill, then the siddur
    C.dof.focus_distance=math.exp(L(math.log(B0['foc']),math.log(B1['foc']),k))*(1+WIDE_*b);C.dof.aperture_fstop=L(L(B0['fst'],5.6,ease(u/.4)),B1['fst'],ease((u-.5)/.5))
    o0=1-ease((u-.60)/.3);o1=ease((u-.02)/.42)
    for o in lamps0:o.data.energy=E[o]*o0
    for o in lamps1:o.data.energy=E[o]*o1
    su2.data.energy=E[su2]*ease((u-.02)/.3)*(1-ease((u-.72)/.26));far=(1-ease(u/.6))*28
    g.location=G0+gd*far;g2.location=G2+gd*far
    t=ease((u-.2)/.6);world(tuple(L(x,y_,t) for x,y_ in zip(W0[0],W1[0])),L(W0[1],W1[1],t));bpy.context.view_layer.update()
def corners_():
    from bpy_extras.object_utils import world_to_camera_view as wcv
    return [(lambda k:[k.x,1-k.y])(wcv(s,CO,WSC.matrix_world@Vector((x,y,ZS_)))) for x,y in CS]
def places(n):
    # n moments, so that what is seen moves by about as much from each to the next, and a little less at both ends
    from bpy_extras.object_utils import world_to_camera_view as wcv
    T=np.linspace(0,1,161);Q=[WP.matrix_world.translation+Vector((x,0,z))*M for x,z in((-20,0),(20,20),(0,-20))]+[Vector((x,EDGE,z))*M for x,z in((-60,0),(60,-50))]+[Vector((x+OX,220,z+OZ))*M for x,z in((0,520),(80,380))]+[Vector((x+OX,20+OY,z+OZ))*M for x,z in((110,230),(110,20),(-40,120))];S_=[]
    for u in T:stand(u);S_.append([(q.x,q.y,1. if q.z>0 and -.1<q.x<1.1 and -.1<q.y<1.1 else 0.) for q in[wcv(s,CO,v) for v in Q]])
    S_=np.array(S_);d=np.diff(S_[:,:,:2],axis=0);d[...,1]*=FH/FW;w_=S_[1:,:,2]*S_[:-1,:,2]+1e-6;v=(((d**2).sum(-1)**.5)*w_).sum(1)/w_.sum(1);mid=(T[1:]+T[:-1])/2;v=v+.12*v.mean();v*=1+1.1*(1-np.array([ease(min(a,1-a)/.22) for a in mid]));k=np.concatenate([[0],np.cumsum(v)]);return [float(q) for q in np.interp(np.linspace(0,k[-1],n),k,T)]
if __name__=='__main__':
    U=places(N);print('MOMENTS',form,[round(q,3) for q in U]);plain=bool(os.environ.get('LOOK'))
    if not plain:
        import glass;glass.ZONES=((0,1,0,1),);import layers as LY;look,layers=LY.setup(s,WSC,OUT,S);s.cycles.samples=max(1,SPP//3);s.cycles.adaptive_threshold=.04
    for n in ONLY_:
        u=U[n];stand(u);name=f'sink/{form}-{n:03d}';x0,y0=min(x for x,_ in CS),min(y for _,y in CS);x1,y1=max(x for x,_ in CS),max(y for _,y in CS);scr=[WSC.matrix_world@Vector((x,y,ZS_)) for x,y in((x0,y1),(x1,y1),(x1,y0),(x0,y0))]
        j={'c':corners_(),'u':u,'of':N,'base':[0,TOP[0]+(TOP[1]-TOP[0])*ms(u),FW,BH],'screen':[list(q) for q in scr],'camera':[list(r) for r in CO.matrix_world],'lens':C.lens,'sensor':C.sensor_width,'shift':[C.shift_x,C.shift_y],'focus':C.dof.focus_distance,'fstop':C.dof.aperture_fstop,'size':[FW*SCALE//100,FH*SCALE//100],'spp':SPP,'blender':bpy.app.version_string,'view':[s.view_settings.view_transform,s.view_settings.look,s.view_settings.exposure,s.view_settings.gamma]}
        if plain:render(S+name+'.png')
        else:layers(S+name,j)
        json.dump(j,open(OUT(S+name+'.json.part',S),'w'));os.replace(OUT(S+name+'.json.part',S),OUT(S+name+'.json',S));print('SINK',form,n,round(u,3),flush=True)
