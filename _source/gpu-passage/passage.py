# FROM THE MENORAH TO THE WORDS IN GOLD: one table, one shot. The green cover lies on the table of the holidays (../gpu-days/b3d/dates.py), before the menorah. The camera draws back and rises, the phone goes with it and is laid
# on the leather, the candles go out of the picture and the light over the words comes up. The first picture is a picture of the holidays film, the last one the first of the Kedusha film (../gpu-scroll/b3d/kedcam.py), camera, light and all.
# usage: passage.py <desk|port> <spp> <scale%> <threads> <frames of N-1> [N]      LOOK=1: a plain picture only; without it the layers (../RENDERING.md), out of which every picture is put together (put.py)
import sys,os,json,math;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H+'/../gpu-days/b3d',H+'/../gpu-between']
form,SPP,SCALE,TH,ONLY=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),[int(a) for a in sys.argv[5].split(',')];N=int(sys.argv[6]) if len(sys.argv)>6 else 49
sys.argv=['dates.py',form,'2',str(SPP),str(SCALE),str(TH),'0'];P=H+'/../gpu-days/b3d/dates.py';exec(compile(open(P).read().split("if __name__=='__main__':")[0].replace('__file__',repr(P)),P,'exec'))
D_=form=='desk';START=156;s.render.use_motion_blur=False;s.render.resolution_percentage=SCALE
ease=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)));quint=lambda t:(lambda t:t*t*t*(t*(6*t-15)+10))(min(1,max(0,t)));L=lambda a,b,t:a+(b-a)*t
# --- where it begins: the holidays, their third day, exactly as its film leaves it
pose(START);world(AIR['chan'][0],AIR['chan'][1]);rim.data.energy=AIR['chan'][2]*.8
for q in EM:q.inputs[0].default_value=(*PANE['chan'][1],1);q.inputs[1].default_value=PANE['chan'][0]
bpy.context.view_layer.update();old=[o for o in bpy.context.scene.objects if o.type=='LIGHT'];E0={o:o.data.energy for o in old};B0=dict(loc=c.location.copy(),rot=c.rotation_euler.to_quaternion(),lens=c.data.lens,sx=c.data.shift_x,sy=c.data.shift_y,foc=c.data.dof.focus_distance,fst=c.data.dof.aperture_fstop,sensor=36.,p=p.location.copy(),pr=p.rotation_euler.copy())
# the next day's things, and the last one's, stay where the film has them, but the wider look of this shot must not find them
for o in bpy.context.scene.objects:
    root=o
    while root.parent:root=root.parent
    if o.type=='MESH' and root.name.split('.')[0] in('megcase','coin','stub','w'):o.hide_render=True
# --- the cover: a slab bound in green leather, from here to beyond the camera; the words lie in it round O
OX,OY,OZ=B0['p'].x/M-(100 if D_ else 0),(-492 if D_ else -600),4.6;EDGE=345 if D_ else 485
W,HH=(420,250) if D_ else (220,260);im=bpy.data.images.load(H+f'/../gpu-scroll/stone/ked2-{form}-a.png');im.colorspace_settings.name='Non-Color'
K=open(H+'/../gpu-scroll/b3d/kedcam.py').read();a_=K.index("st=mat('leather'");b_=K.index('# the same leather goes on')
Dk=D;Hk=S;D=D_;_H=H;H=HH;_s=s;exec(K[a_:b_],globals());H=_H;D=Dk;s=_s                       # the leather itself, word for word as the Kedusha film has it
cover=[g];a_,b_=W/2-.4,HH/2-.4;R_=3000;V=[(x*M,y*M,.02*M) for x,y in((-a_,-b_),(a_,-b_),(a_,b_),(-a_,b_),(-R_,-R_),(R_,-R_),(R_,EDGE-3),(-R_,EDGE-3))];cover.append(obj('round',V,[(4,5,1,0),(5,6,2,1),(6,7,3,2),(7,4,0,3)],st))
r_=3;prof=[(EDGE-3+r_*math.sin(t),.02-r_+r_*math.cos(t)) for t in[i*math.pi/2/8 for i in range(9)]]+[(EDGE,-OZ+.05)];V=[(x*M,y*M,z*M) for y,z in prof for x in(-1200,1200)];cover.append(obj('edge',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)],st))
gold=antique('#d09a3e',.3)
for y0,w_ in((EDGE-16,1.3),(EDGE-20.4,.5)):cover.append(obj('fillet',[(x*M,y*M,.05*M) for x,y in((-1200,y0),(1200,y0),(1200,y0+w_),(-1200,y0+w_))],[(0,1,2,3)],gold))
O=bpy.data.objects.new('cover',None);s.collection.objects.link(O);O.location=(OX*M,OY*M,OZ*M)
for o in cover:o.parent=O
# --- the light over the words, as the Kedusha film begins
D,KEY,FI=D_,.42,.6;at=O.location.copy();wx,wy=(-52,8) if D_ else (0,52);PX,PY=(100.,-22.) if D_ else (0,-66.)
new=[light('AREA','fill',FI*(54 if D_ else 40),(1,.80,.52),(W*.12,HH*1.0,260),size=220,look=(0,0,0)),light('AREA','key',KEY*(60 if D_ else 40),(1,.80,.52),(0,0,0),size=60),light('AREA','rim',5 if D_ else 4,(1,.86,.66),(PX+150,-30,70),size=16,size_y=200,look=(PX+30,0,6))]
new[1].data.spread=math.radians(80);new[1].location=Vector((wx+(34 if D_ else 26)+20,wy+84,112))*M;new[1].rotation_euler=Vector((-20,-88,-112)).to_track_quat('-Z','Y').to_euler()
for o in new:o.location+=at
E1={o:o.data.energy for o in new}
# the glass of the Kedusha film has no lamp in it: none of the new lights is seen in the screen
no=bpy.data.collections.new('all but the screen');[no.objects.link(o) for o in bpy.context.scene.objects if o==sc or o.name.split('.')[0] in('isl','glass') and o.parent==p]
for o in new:o.light_linking.receiver_collection=no
for q in no.collection_objects:q.light_linking.link_state='EXCLUDE'
# on the way a low light goes with the phone, from the candles' side, so that the grain of the cover is seen before the words come
way=light("AREA","way",1,(1,.84,.60),(0,0,0),size=46);way.data.spread=math.radians(110);way.light_linking.receiver_collection=no
# --- where it ends: the first camera of the Kedusha film, looking a little wider, so that its picture lies whole inside this one (KED: left, top, breadth, height, in parts of ours)
FW,FH=(1600,1000) if D_ else (880,1100);KED=(60,300,1480,666) if D_ else (66,150,748,935)
el,az,wd,tx,ty=(46,-13,338,3,-14) if D_ else (46,-6,172,1,-6);el,az=math.radians(el),math.radians(az);t=Vector((tx,ty,0));d=wd*50/36;loc=(t+d*Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))))*M;rot=(t*M-loc).to_track_quat('-Z','Y');f_=(t*M-loc).normalized()
kw,kh=(1600,720) if D_ else (880,1100);big=max(FW,FH);sensor=36*FW/KED[2]*(big/max(FW,FH))
B1=dict(loc=loc+at,rot=rot,lens=50.,sensor=sensor,foc=(Vector((wx,wy-20,4))*M-loc).dot(f_),fst=5.6,sx=(FW/2-(KED[0]+KED[2]/2))/FW,sy=((KED[1]+KED[3]/2)-FH/2)/FW,p=Vector((PX*M,PY*M,7.2*M))+at,pr=(math.radians(-1.1),0,math.radians(-4 if D_ else 0)))
def ahead(B):return B['rot']@Vector((0,0,-1))
def look_(B):return B['loc']+ahead(B)*((B['p']-B['loc']).dot(ahead(B)))-B['p']                   # what the camera looks at, seen from the phone
T0,T1=look_(B0),look_(B1);s.render.resolution_x,s.render.resolution_y=FW,FH
def stand(u):
    # the phone: up and forward, tipped back on the way, and laid down; it is never lower than its own foot allows
    m=ease(u) if u<1 else 1;tip=quint((u-.12)/.76);a0=B0['pr'][0];ang=L(a0,B1['pr'][0],tip);foot=74.8*abs(math.sin(ang))+4.2*abs(math.cos(ang));under=OZ*ease((u-.05)/.2)
    air=(26 if D_ else 20)*math.sin(math.pi*min(1,max(0,u/.92)))**2;z=L(B0['p'].z/M,B1['p'].z/M,0) if u==0 else foot+air+under+L(B0['p'].z/M-(74.8*math.sin(a0)+4.2*math.cos(a0)),B1['p'].z/M-(74.8*abs(math.sin(B1['pr'][0]))+4.2+OZ),quint(u))
    if u==1:z=B1['p'].z/M
    p.location=Vector((L(B0['p'].x,B1['p'].x,m),L(B0['p'].y,B1['p'].y,m),z*M));p.rotation_euler=(ang,0,L(B0['pr'][2],B1['pr'][2],tip))
    # the camera: back at once, up a little later, and always with the phone in its eye
    k=ease(u);h=quint((u-.02)/.96)*.55+ease(u)*.45;c.location=Vector((L(B0['loc'].x,B1['loc'].x,k),L(B0['loc'].y,B1['loc'].y,k),L(B0['loc'].z,B1['loc'].z,h)))
    g_=p.location+T0.lerp(T1,quint(u)*.6+.4*k);v=(g_-c.location);q=v.to_track_quat('-Z','Y');c.rotation_euler=q.to_euler();w=quint(u)*.5+.5*k
    c.data.lens=L(B0['lens'],B1['lens'],w);c.data.sensor_width=L(B0['sensor'],B1['sensor'],w);c.data.shift_x=L(B0['sx'],B1['sx'],w);c.data.shift_y=L(B0['sy'],B1['sy'],w);bpy.context.view_layer.update()
    fw=(c.matrix_world.to_quaternion()@Vector((0,0,-1)));near=(p.location-c.location).dot(fw);c.data.dof.focus_distance=near+L(B0['foc']-(B0['p']-B0['loc']).dot(ahead(B0)),B1['foc']-(B1['p']-B1['loc']).dot(ahead(B1)),w);c.data.dof.aperture_fstop=L(B0['fst'],B1['fst'],ease((u-.1)/.6))
    out,come=1-ease((u-.42)/.46),ease((u-.16)/.66)
    for o in old:o.data.energy=E0[o]*out
    for o in new:o.data.energy=E1[o]*come
    way.data.energy=(20 if D_ else 15)*ease((u-.12)/.34)*(1-ease((u-.60)/.34));way.location=p.location+Vector((-170 if D_ else -90,300,150))*M;way.rotation_euler=Vector((110 if D_ else 70,-300,-150)).to_track_quat('-Z','Y').to_euler()
    c0,s0,_=AIR['chan'];world(tuple(x*(1-come)+y*come for x,y in zip(c0,(1,.86,.66))),s0*(1-come)+.10*come)
    for q in EM:q.inputs[1].default_value=PANE['chan'][0]*(1-ease((u-.1)/.5))
    return out,come
def places(n):
    # n moments, so that what is seen moves by about as much from each to the next, and a little less at both ends
    from numpy import linspace,array,interp,diff,concatenate,cumsum,median
    T=linspace(0,1,161);Q=[Vector((x*M,y*M,z*M)) for x,y,z in((B0['p'].x/M-100,-4,40),(B0['p'].x/M-60,-4,0))]+[at+Vector((x*M,y*M,0)) for x,y in((-120,20),(20,20),(-60,-40))];S_=[]
    for u in T:
        stand(u);P_=[(q.x,q.y,1. if q.z>0 and -.15<q.x<1.15 and -.15<q.y<1.15 else 0.) for q in[w2c(s,c,v) for v in Q+[sc.matrix_world@Vector((x*SW/2*M,y*SH/2*M,0)) for x in(-1,1) for y in(-1,1)]]];S_.append(P_)
    S_=array(S_);d=diff(S_[:,:,:2],axis=0);d[...,1]*=FH/FW;w=S_[1:,:,2]*S_[:-1,:,2]+1e-6;v=(((d**2).sum(-1)**.5)*w).sum(1)/w.sum(1);mid=(T[1:]+T[:-1])/2;v=v+.12*v.mean();v*=1+1.1*(1-array([ease(min(a,1-a)/.22) for a in mid]));k=concatenate([[0],cumsum(v)]);return [float(q) for q in interp(linspace(0,k[-1],n),k,T)]
if __name__=='__main__':
    cy=s.cycles;cy.max_bounces,cy.diffuse_bounces,cy.glossy_bounces,cy.transmission_bounces=[int(q) for q in os.environ.get('BOUNCE','5,2,3,2').split(',')];cy.adaptive_threshold=float(os.environ.get('THR','.02'))
    U=places(N);print('MOMENTS',form,[round(q,3) for q in U])
    plain=bool(os.environ.get('LOOK'))
    m=sc.data.materials[0].node_tree.nodes['Principled BSDF'];full=.55;m.inputs['Emission Strength'].default_value=full;m.inputs['Emission Color'].default_value=(1,1,1,1)   # the light of the screen as in the Kedusha film; here it comes up with the lamp over the words (come)
    if not plain:
        # the screen here is a small light in a lit room: three bands of it tell what it throws on the table (the shelf needs thirty-two); and what is cleaned is one picture's worth of light, not thirty
        import glass;glass.ZONES=((0,1,0,.4),(0,1,.4,.8),(0,1,.8,1));import layers as LY;look,layers=LY.setup(s,sc,OUT,S);s.cycles.samples=max(1,SPP//3);s.cycles.adaptive_threshold=.04   # layers.py takes three times the samples at half the threshold: SPP and .02
    for n in ONLY:
        u=U[n];out,come=stand(u);bpy.context.view_layer.update();F=[]
        for x,y,z_,L_ in FL:
            g_=[w2c(s,c,Vector((x*M,y*M,(z_+h)*M))) for h in(1,L_)];F.append([g_[0].x,1-g_[0].y,((g_[1].x-g_[0].x)*FW/FH)**2 and math.hypot((g_[1].x-g_[0].x)*FW/FH,g_[1].y-g_[0].y),g_[0].z])
        if os.environ.get('ROOM'):
            # what lies above the picture, from the same camera, small: UP breadths above it and IN into it (scroll.js: higher)
            up,in_=(.6,.22) if D_ else (1.05,.22);m.inputs['Emission Strength'].default_value=0;q=s.render;was=(q.resolution_x,q.resolution_y,c.data.shift_y);c.data.shift_y+=(FH/FW)/2+(up-in_)/2;q.resolution_x,q.resolution_y=320,round(320*(up+in_));render(S+f'room/{form}-{n:03d}.png');q.resolution_x,q.resolution_y,c.data.shift_y=was
            json.dump({'come':come,'u':u},open(OUT(S+f'room/{form}-{n:03d}.json',S),'w'));print('ROOM',form,n,flush=True);continue
        name=f'passage/{form}-{n:03d}';c0,c1,c2,c3=[sc.matrix_world@Vector((x*SW/2*M,y*SH/2*M,4.135*M)) for x,y in((-1,1),(1,1),(1,-1),(-1,-1))]
        j={'c':corners(sc),'u':u,'of':N,'fl':F,'out':out,'come':come,'ked':[KED[0]/FW,KED[1]/FH,KED[2]/FW,KED[3]/FH],'screen':[list(q) for q in(c0,c1,c2,c3)],'camera':[list(r) for r in c.matrix_world],'lens':c.data.lens,'sensor':c.data.sensor_width,'shift':[c.data.shift_x,c.data.shift_y],'focus':c.data.dof.focus_distance,'fstop':c.data.dof.aperture_fstop,'size':[FW*SCALE//100,FH*SCALE//100],'spp':SPP,'strength':full*come,'full':full,'blender':bpy.app.version_string,'view':[s.view_settings.view_transform,s.view_settings.look,s.view_settings.exposure,s.view_settings.gamma]}
        if plain:m.inputs['Emission Strength'].default_value=0;render(S+name+'.png')
        else:layers(S+name,j)
        json.dump(j,open(OUT(S+name+'.json.part',S),'w'));os.replace(OUT(S+name+'.json.part',S),OUT(S+name+'.json',S));print('PASSAGE',form,n,round(u,3),flush=True)
