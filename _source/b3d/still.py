# every still life on the site. usage: still.py <name> <desk|port> <spp> <scale%> <threads>
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from things import *
name,fmt,spp,scale,th=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);D=fmt=='desk'
DAY=name.startswith('day-');k=name.split('-')[-1]
SIZE={'day':((1920,1440),(1000,1240)),'head':((1920,820),(1000,1000)),'big':((1920,1080),(1000,1180))}
kind='day' if DAY else 'head' if name in('faq','support','contact','share','privacy','404') else 'big'
W,H=SIZE[kind][0 if D else 1]
s=reset(spp=spp,w=W,h=H,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
s.cycles.sample_clamp_indirect=4
def room(wall='#a98f69',wall2='#8f7650',led='#6f5638',led2='#55402a',wy=150,rough=.34):
    w=mat('wall',hexl(wall),.92);noise_bump(w,14,.35,.02,hexl(wall2),1.1,12)
    l=mat('ledge',hexl(led),rough);noise_bump(l,34,.10,.003,hexl(led2),2.2,12)
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,wy*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
    box('ledge',-3000,3000,-420,wy+5,-90,0,l,3)
def sun(az,el,t,w,h,e,col,bars=(1,3)):
    g,su=gobo(az,el,t,w,h,bars,800);su.data.energy=e;su.data.color=col
def stand(x,y,yaw=-13,lean=8):
    p,sc=iphone(None);a=math.radians(lean);p.rotation_euler=(math.pi/2-a,0,math.radians(yaw));p.location=(x*M,y*M,(74.8*math.cos(a)+4*math.sin(a)+.2)*M);return sc
def lie(x,y,yaw,z=5.8,**k):
    p,sc=iphone(None);p.rotation_euler=(0,0,math.radians(yaw));p.location=(x*M,y*M,z*M);return sc
def flames(tops,e=1.0,col=(1,.56,.24)):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    out=[];bpy.context.view_layer.update()
    for x,y,z in tops:
        light('POINT','c',e,col,(x,y,z+13),size=4.5)
        a=w2c(s,s.camera,Vector((x*M,y*M,(z+1)*M)));b=w2c(s,s.camera,Vector((x*M,y*M,(z+24)*M)));out.append([round(a.x,5),round(1-a.y,5),round((b.y-a.y),5)])
    return out
def candlepair(L,h=.8,c=72):
    t=[]
    for x,y in L:
        o,z=candlestick(silver(),waxm(),h,c);place(o,x,y);t.append((x,y,z))
    return t
SC=None;FL=[]
if DAY:
    # one room, six days: the date in gold, the phone beside it, and the day's own light
    N={'tue':5,'chan':1,'purim':14,'av':9,'teshuva':4,'hoshana':21}[k]
    P={'tue':dict(wall='#a99f8c',wall2='#8d836f',led='#6c5b44',led2='#54442f'),'av':dict(wall='#6e6a64',wall2='#57544f',led='#3b3733',led2='#2e2b28',rough=.42),'teshuva':dict(wall='#9d8f86',wall2='#81746c',led='#5f4d40',led2='#493a30'),
       'hoshana':dict(wall='#ab9a78',wall2='#8d7c5c',led='#6b5335',led2='#523e27'),'purim':dict(wall='#bd9a62',wall2='#a07f4a',led='#7a5a34',led2='#5e4326')}.get(k,{})
    room(**P)
    g=antique('#93836a' if k=='av' else '#d09a3e',.32 if k=='av' else .23);light('AREA','rimR',9 if k not in('av','chan') else 2.5,(1,.86,.68),((300,-120,150) if D else (210,-120,150)),size=14,size_y=260,look=(100,-40,70))
    long=len(he(N))>2
    if k=='chan' and D:SC=stand(108,-46,-12);c=cam((26,-740,112),(26,0,82),61,sx=-.175,sy=.124)
    elif k=='chan':SC=stand(46,-60,-11);c=cam((0,-760,120),(0,0,86),92,sy=.0)
    elif D:place(letters(N,104 if not long else 96,g,22,206),-20 if not long else -16,-34,0,7);SC=stand(108,-46,-12);c=cam((26,-740,112),(26,0,82),61,sx=-.175,sy=.124)
    else:place(letters(N,96 if not long else 93,g,20,140),-56,20,0,6);SC=stand(46,-60,-11);c=cam((0,-760,120),(0,0,86),92,sy=.0)
    X=26 if D else 0
    wc=lambda st,col:windowcard((-520,-700,330),(0,0,60),420,560,st,col)
    if k=='tue':
        world((.72,.82,1),.30);sun(-46,34,(X-10,120,70),230,300,5.5,(1,.93,.82));wc(3.2,(.95,.97,1))
    if k=='chan':
        world((.55,.5,.75),.035);R=bpy.data.objects.new('row',None);bpy.context.collection.objects.link(R);sil=silver();lo=lightsrow(9,R,sil,waxm(),23,True,7);yaw=math.radians(-4);rx,ry,q=(-24,-2,.86) if D else (-54,-40,.56);R.location=(rx*M,ry*M,0);R.rotation_euler=(0,0,yaw);R.scale=(q,q,q);lo=[(x*q,z*q) for x,z in lo]
        FL=flames([(rx+x*math.cos(yaw),ry+x*math.sin(yaw),z) for x,z in lo],3.4,(1,.55,.23));wc(.8 if D else .12,(1,.62,.30));light('AREA','warm',26,(1,.60,.30),(-160,-420,260),size=220,look=(X,0,60)).visible_glossy=False
    if k=='purim':
        world((1,.90,.70),.30);sun(-40,42,(X-4,120,74),290,330,9,(1,.86,.58));wc(4.2,(1,.90,.66));mg=megillah();place(mg,66 if D else 8,56 if D else 90,0,20)
        if D:pass
    if k=='av':
        # no window sun, no gilt: one low light on the ground
        world((.45,.56,.85),.11);t=lathe('stub',[(13,0),(13,20),(12.4,22),(9,21),(3,19),(.01,18.6)],waxm(),64,60);x,y=(48,-92) if D else (-20,-120);t.location=(x*M,y*M,0);lathe('w',[(.01,0),(.6,0),(.5,6),(.01,6.4)],mat('wick',(.02,.015,.01),.9),10).location=(x*M,y*M,18.4*M)
        FL=flames([(x,y,24)],7,(1,.58,.28));wc(1.0,(.62,.72,1));light('AREA','moon',115,(.55,.68,1),(-420,-260,420),size=160,look=(X-30,0,50));light('AREA','edge',9,(.70,.80,1),(-190,60,190),size=16,size_y=200,look=(-10,-20,60))
    if k=='teshuva':
        world((.66,.72,1),.17);sun(-62,13,(X-6,120,64),240,250,5.5,(1,.60,.38));wc(2.4,(1,.76,.60));place(shofar(),-96 if D else -20,-128 if D else -150,0,-6 if D else 6)
        if not D:pass
    if k=='hoshana':
        world((.86,.93,.92),.24);sun(-34,36,(X-20,120,74),260,310,7,(1,.90,.62));wc(3.4,(1,.94,.74));place(willow(),-190 if D else -92,-126 if D else -150,0,2)
elif name=='lean':   # iPhone page: the phone against a stack of seforim, clean morning
    room('#b9a27c','#9f8761','#775d3e','#5c462d');G,Pg=gilt(),pages()
    X=0
    for i,(t,T,h,d,cc,yw) in enumerate((('מחזור',46,230,160,'#3a0c11',4),('תהלים',36,214,150,'#14223f',-5),('סידור',44,224,156,'#0a2a1a',2))):
        b=book(t,T,h,d,leather('L'+str(i),cc),G,Pg);z=sum((46,36,44)[:i]);b.rotation_euler=(0,math.radians(90),0);b.location=(0,0,0);e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e);b.parent=e;e.location=(-112*M,30*M,(z+(46,36,44)[i]/2+i*1.2)*M);e.rotation_euler=(0,0,math.radians(yw))
    a=math.radians(20);p,SC=iphone(None);p.rotation_euler=(math.pi/2-a,0,math.radians(-10));p.location=((16 if D else 14)*M,-56*M,(74.8*math.cos(a)+4*math.sin(a)+.2)*M)
    world((.80,.86,1),.22);sun(-50,32,(10,120,96),300,330,9,(1,.86,.62));light('AREA','soft',8,(1,.9,.75),(200,-500,300),size=260,look=(0,0,70))
    c=cam((20,-640,120),(0,0,80),66,sx=-.235,sy=-.005) if D else cam((8,-680,130),(-14,0,84),82,sy=.10)
elif name=='kos':    # Hebrew page: late light, a becher
    room('#a58353','#8a6a3f','#6a4c2c','#50381f');SC=stand(0,-52,12);place(cup(silver(),92),104,-20);windowcard((420,-760,300),(100,0,60),420,560,2.6,(1,.72,.45));
    b=book('סידור',44,214,150,leather('green','#0a2a1a','#071d12'),gilt(),pages());b.rotation_euler=(0,0,math.radians(-20));b.location=(-86*M,46*M,0)
    world((.7,.68,.9),.12);sun(-56,18,(0,120,84),300,280,8,(1,.60,.30));light('AREA','soft',7,(1,.75,.5),(-100,-560,260),size=240,look=(0,0,70))
    c=cam((-10,-660,116),(4,0,88),58,sx=.19) if D else cam((0,-700,120),(6,0,92),80,sy=.10)
elif name=='lie':    # on the desk, very close, sun raking across
    l=leather('desk','#2c1d12','#3a2616');l.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.44;bpy.ops.mesh.primitive_plane_add(size=80);bpy.context.object.data.materials.append(l)
    SC=lie(0,0,-15 if D else -12);world((.8,.76,.80),.34);sun(-62,34,(-4,0,0),330,360,15,(1,.76,.48));windowcard((-900,700,520),(0,0,0),500,560,.6);light('AREA','soft',9,(1,.86,.68),(-300,-420,520),size=300,look=(0,0,0))
    c=cam((-4,-172,330),(0,-2,0),56,sx=-.185) if D else cam((-6,-150,292),(0,-5,0),66)
elif name=='stack':  # calendar: phone leaning on two seforim that stand open to the light, from the left
    room('#8f7452','#76603f','#5c442a','#44311d');G,Pg=gilt(),pages()
    b=book('מחזור',54,226,158,leather('wine','#3a0c11','#29080c'),G,Pg);b.rotation_euler=(0,0,math.radians(24));b.location=(-92*M,50*M,0)
    b=book('סליחות',40,206,146,leather('navy','#14223f','#0d182e'),G,Pg);b.rotation_euler=(0,0,math.radians(24));b.location=(-148*M,30*M,0)
    SC=stand(10,-50,14,10);world((.7,.72,1),.10);sun(52,24,(0,110,90),260,290,9,(1,.72,.42));light('AREA','soft',6,(1,.8,.6),(120,-560,260),size=240,look=(0,0,70))
    c=cam((-10,-560,116),(-34,0,94),50,sx=.16) if D else cam((0,-700,120),(-40,0,92),76)
elif name=='teh':    # the Tehillim, and the phone open to the day's portion
    room('#94784f','#7b613c','#5f4629','#47331d');b=book('תהלים',44,212,146,leather('wine','#3a0c11','#29080c'),gilt(),pages(),'תהלים')
    b.rotation_euler=(0,0,math.radians(56));b.location=((-74 if D else -52)*M,30*M,0);SC=stand(56 if D else 50,-56,-12);world((.75,.70,.8),.12);sun(-50,28,(0,110,90),280,300,10,(1,.76,.46));light('AREA','soft',7,(1,.8,.6),(-60,-560,260),size=240,look=(0,0,70))
    c=cam((6,-600,120),(-6,0,90),54,sx=-.18) if D else cam((0,-720,120),(-12,0,90),78)
elif name=='nun':    # Chanukah: the phone by the lights
    room('#9c7a50','#80613b','#5f4527','#47311a');R=bpy.data.objects.new('row',None);bpy.context.collection.objects.link(R);lo=lightsrow(9,R,silver(),waxm(),23,True,7);yaw=math.radians(20);rx,ry=(-70,40) if D else (-24,60);R.location=(rx*M,ry*M,0);R.rotation_euler=(0,0,yaw)
    SC=stand(66 if D else 40,-52,-13);c=cam((6,-600,116),(-6,0,78),46,sx=-.214) if D else cam((0,-740,120),(0,0,82),82)
    world((.5,.5,.85),.05);FL=flames([(rx+x*math.cos(yaw),ry+x*math.sin(yaw),z) for x,z in lo],1.0);windowcard((-420,-700,300),(0,0,50),420,460,1.6,(1,.62,.32));light('AREA','warm',46,(1,.62,.32),(-160,-460,260),size=220,look=(0,0,60))
elif name=='faq':    # a pile of seforim, being used
    room('#7d6343','#654e32','#4c3722','#392817');G,Pg=gilt(),pages();z=0
    for i,(t,T,h,d,cc,yw,ox) in enumerate((('הלכות',58,236,164,'#15110d',3,0),('טעמי',40,222,156,'#5e3315',-7,6),('סידור',48,216,150,'#0a2a1a',9,-8),('מנהגים',30,196,138,'#14223f',-3,4))):
        b=book(t,T,h,d,leather('L'+str(i),cc),G,Pg);b.rotation_euler=(0,math.radians(90),0);e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e);b.parent=e;e.location=((ox-112)*M,0,(z+T/2)*M);e.rotation_euler=(0,0,math.radians(yw));z+=T+1.2
    world((.7,.7,.9),.10);sun(-50,24,(0,110,100),300,300,9,(1,.74,.46));light('AREA','soft',9,(1,.8,.6),(-100,-620,300),size=260,look=(0,0,90))
    c=cam((30,-760,150),(0,0,86),66,sx=-.25) if D else cam((20,-900,170),(0,0,88),92,sy=.14)
elif name=='support': # come in: the doorpost
    w=mat('wall',hexl('#9a805a'),.92);noise_bump(w,14,.35,.02,hexl('#7f6643'),1.1,12);wd=mat('door',hexl('#3b2313'),.42,0,Coat_Weight=.15)
    t=wd.node_tree;b=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(14,14,.7);n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=10;t.links.new(g.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs['Vector']);r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.68;r.color_ramp.elements[0].color=(*hexl('#2a170b'),1);r.color_ramp.elements[1].color=(*hexl('#5a3820'),1);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color']);u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.25;u.inputs['Distance'].default_value=.004;t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,60*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
    # frame: outer post, a stepped bead, then the open doorway
    box('post',-46,46,0,62,-1500,1500,wd,2.5);box('bead',34,46,-7,4,-1500,1500,wd,2.5);box('bead2',-46,-36,-5,4,-1500,1500,wd,2)
    dk=mat('dark',(.006,.005,.004),1);o=box('open',-1500,-46,40,64,-1500,1500,dk,.1)
    mz=mezuzah(silver(),gilt());mz.rotation_euler=(math.radians(90),math.radians(-17),0);mz.location=(-1*M,-7.5*M,10*M)
    world((.8,.82,1),.12);sun(50,28,(40,30,20),260,280,10,(1,.80,.54));windowcard((70,-800,150),(0,0,0),330,420,1.5)
    c=cam((-40,-700,-60),(10,0,11),57,sx=-.22) if D else cam((-30,-760,-60),(-4,0,12),88,sy=.12)
elif name=='contact':
    l=leather('desk','#33210f','#432c17');l.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.46;bpy.ops.mesh.primitive_plane_add(size=80);bpy.context.object.data.materials.append(l)
    place(envelope('#6d1410',gilt()),0,0,1.2,-14);world((.7,.68,.8),.16);sun(-66,26,(0,0,0),260,280,11,(1,.76,.48))
    c=cam((10,-300,250),(0,4,0),58,sx=-.25,sy=0) if D else cam((0,-420,350),(0,-6,0),70,sy=.15)
elif name=='share':  # two phones, face to face at one table
    room('#a1855c','#866c46','#664b2d','#4c361f');SC=stand(-54,-40,16);SC2=stand(62,-52,-16);world((.78,.80,1),.16);sun(-48,30,(0,110,90),300,300,9,(1,.80,.54));light('AREA','soft',6,(1,.85,.65),(0,-560,260),size=240,look=(0,0,70))
    c=cam((4,-720,120),(4,0,78),60,sx=-.2,sy=.03) if D else cam((4,-820,130),(4,0,78),86,sy=.15)
elif name=='privacy': # a closed siddur, and the key
    room('#7c6446','#645035','#4a3522','#382717');G=gilt();b=book('סידור',48,214,150,leather('green','#0a2a1a','#071d12'),G,pages(),'סידור');b.rotation_euler=(0,0,math.radians(62));b.location=(-20*M,40*M,0)
    q=key(antique('#b98a3c',.26));place(q,44,-60,0,-16);world((.7,.72,.95),.10);sun(-54,24,(0,100,80),280,280,9,(1,.72,.44));light('AREA','soft',8,(1,.8,.6),(-60,-600,240),size=240,look=(0,0,70));windowcard((-300,-700,420),(0,0,0),400,460,1.6)
    c=cam((30,-720,210),(8,0,76),48,sx=-.2) if D else cam((20,-860,170),(4,0,76),92,sy=.15)
elif name=='404':    # one sefer is not in its place
    room('#6a553a','#54422b','#43301d','#322314');G,Pg=gilt(),pages();x=-190
    for i,(t,T,h,cc) in enumerate((('תענית',36,226,'#5e3315'),('ראש השנה',42,226,'#5e3315'),('ביצה',38,226,'#5e3315'),(None,54,0,''),('יומא',44,226,'#5e3315'),('שקלים',34,226,'#5e3315'),('פסחים',52,226,'#5e3315'))):
        if t:
            b=book(t,T,h,156,leather('L'+str(i),cc,'#46240d'),G,Pg);b.location=((x+T/2)*M,(-3 if i%2 else 2)*M,0)
            if i==2:b.rotation_euler=(0,math.radians(9.5),0);b.location=((x+T/2-2)*M,0,3.2*M)
        x+=T+1.6
    world((.7,.7,.9),.10);sun(-46,26,(-20,60,110),300,300,9,(1,.72,.44));light('AREA','soft',14,(1,.8,.6),(-60,-660,300),size=280,look=(-20,0,110))
    c=cam((-10,-820,150),(-20,0,104),55,sx=-.21) if D else cam((-10,-1060,170),(-30,0,108),92,sy=.14)
js={}
if SC:js['c']=corners(SC)
if name=='share':js['c2']=corners(SC2)
if FL:js['f']=FL
json.dump(js,open(S+f'exr/st-{name}-{fmt}.json','w'))
render(S+(f'look/st-{name}-{fmt}.png' if len(sys.argv)<7 else sys.argv[6]))
