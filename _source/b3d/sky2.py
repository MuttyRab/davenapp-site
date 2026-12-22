# Midtown across the Reservoir, looking south, at nine moments of a winter day. Real scale in metres.
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
# sun: degrees above the horizon, degrees right of south
E={'night':(-20,0),'dawn':(-6,-50),'netz':(.8,-21),'morning':(13,-25),'day':(21,17),'late':(4.5,20),'shkiah':(-.2,24),'dusk':(-5,50)}
spp,scale,th=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
def towers(k):
    rng=np.random.default_rng(11);m=mat('tower',(.045,.047,.055),.45);t=m.node_tree;b=t.nodes['Principled BSDF']
    lit={'night':.55,'dawn':.42,'netz':.16,'dusk':.62,'shkiah':.34,'late':.05,'day':2.5,'morning':2.5}.get(k,0)
    if lit:
        g=t.nodes.new('ShaderNodeNewGeometry');mp=t.nodes.new('ShaderNodeVectorMath');mp.operation='MULTIPLY';mp.inputs[1].default_value=(1/5.2,1/5.2,1/5.6);fl=t.nodes.new('ShaderNodeVectorMath');fl.operation='FLOOR';wn=t.nodes.new('ShaderNodeTexWhiteNoise');wn.noise_dimensions='3D'
        t.links.new(g.outputs['Position'],mp.inputs[0]);t.links.new(mp.outputs[0],fl.inputs[0]);t.links.new(fl.outputs[0],wn.inputs['Vector']);fr=t.nodes.new('ShaderNodeVectorMath');fr.operation='FRACTION';t.links.new(mp.outputs[0],fr.inputs[0]);sx=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(fr.outputs[0],sx.inputs[0])
        gt=t.nodes.new('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=1-lit*.40;t.links.new(wn.outputs['Value'],gt.inputs[0]);wz=t.nodes.new('ShaderNodeMath');wz.operation='GREATER_THAN';wz.inputs[1].default_value=.45;t.links.new(sx.outputs[2],wz.inputs[0]);mu=t.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';t.links.new(gt.outputs[0],mu.inputs[0]);t.links.new(wz.outputs[0],mu.inputs[1])
        st=t.nodes.new('ShaderNodeMath');st.operation='MULTIPLY';st.inputs[1].default_value={'night':1.1,'dawn':.9,'netz':.8,'dusk':1.3,'shkiah':1.1,'late':.9,'day':.34,'morning':.34}[k];cw=t.nodes.new('ShaderNodeSeparateColor');t.links.new(wn.outputs['Color'],cw.inputs[0]);m2=t.nodes.new('ShaderNodeMath');m2.operation='MULTIPLY';t.links.new(cw.outputs[1],m2.inputs[0]);t.links.new(mu.outputs[0],m2.inputs[1]);t.links.new(m2.outputs[0],st.inputs[0]);t.links.new(st.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(.80,.90,1,1) if k in('day','morning') else (1,.66,.34,1)
    # air: the further towers take on the colour of the horizon
    hz=t.nodes.new('ShaderNodeEmission');hz.inputs[0].default_value=(*{'night':(.10,.085,.09),'dawn':(.42,.30,.32),'netz':(.95,.55,.36),'morning':(.72,.74,.78),'day':(.70,.76,.82),'late':(.98,.80,.58),'shkiah':(.95,.50,.38),'dusk':(.10,.16,.40)}[k],1)
    cd=t.nodes.new('ShaderNodeCameraData');mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=2200;mr.inputs['From Max'].default_value=5400;mr.inputs['To Min'].default_value=.10 if k in('night','dusk') else .06 if k in('shkiah','netz','dawn') else .14;mr.inputs['To Max'].default_value=.45 if k in('night','dusk') else .40 if k in('shkiah','netz','dawn') else .60;t.links.new(cd.outputs['View Distance'],mr.inputs['Value']);mx=t.nodes.new('ShaderNodeMixShader');t.links.new(mr.outputs[0],mx.inputs[0]);t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(hz.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],t.nodes['Material Output'].inputs[0])
    V=[];F=[]
    def bx(x,y,w,d,z0,z1,tp=1):
        n=len(V)
        for z,q in((z0,1),(z1,tp)):V.extend([(x-w/2*q,y-d/2*q,z),(x+w/2*q,y-d/2*q,z),(x+w/2*q,y+d/2*q,z),(x-w/2*q,y+d/2*q,z)])
        F.extend([(n,n+1,n+5,n+4),(n+1,n+2,n+6,n+5),(n+2,n+3,n+7,n+6),(n+3,n,n+4,n+7),(n+4,n+5,n+6,n+7)])
    for i in range(760):
        x=rng.uniform(-2600,2600);y=rng.uniform(2300,4600);c=math.exp(-(x/950)**2);h=35+rng.gamma(2.0,26)+c*rng.gamma(2.2,52);w=rng.uniform(22,54);h=min(h,290);bx(x,y,w,rng.uniform(28,60),0,h*.82);bx(x,y,w*.72,30,h*.82,h)
    # a few everyone knows, roughly where they stand from here
    x,y=-60,5200;bx(x,y,120,60,0,90);bx(x,y,70,45,90,250);bx(x,y,46,36,250,320);bx(x,y,16,16,320,381,.6);bx(x,y,4,4,381,443,.2)          # Empire State
    x,y=430,2550;bx(x,y,28.5,28.5,0,426)                                                                                                     # 432 Park, seen to the left in life; kept slender
    V[-8:]=[(a-1010,b,c) for a,b,c in V[-8:]]
    x,y=-140,2450;bx(x,y,18,24,0,300);bx(x,y,15,20,300,380);bx(x,y,10,14,380,435,.5)                                                         # 111 West 57th
    x,y=120,2400;bx(x,y,38,44,0,360);bx(x,y,30,36,360,472)                                                                                    # Central Park Tower
    x,y=-640,4000;bx(x,y,60,60,0,200);bx(x,y,34,34,200,262,.75);bx(x,y,24,24,262,319,.06)                                                     # Chrysler
    x,y=330,2500;bx(x,y,34,40,0,306)
    me=bpy.data.meshes.new('city');me.from_pydata(V,[],F);o=bpy.data.objects.new('city',me);bpy.context.collection.objects.link(o);me.materials.append(m)
    # the far bank: bare winter trees as a soft dark line
    tm=mat('trees',(.012,.012,.010),1);V=[];F=[];xs=np.linspace(-3000,3000,2600);h=20+6*np.sin(xs/210)+rng.normal(0,2.4,2600)+5*np.abs(np.sin(xs/33+rng.normal(0,.3,2600)))
    for i,(x,z) in enumerate(zip(xs,h)):
        V+=[(x,1180,0),(x,1180,z*.62)]
        if i:F.append((2*i-2,2*i,2*i+1,2*i-1))
    obj('trees',V,F,tm,False)
def clouds(cover,scale_,dark,seed):
    m=bpy.data.materials.new('cloud');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');mix=t.nodes.new('ShaderNodeMixShader');tr=t.nodes.new('ShaderNodeBsdfTransparent');ad=t.nodes.new('ShaderNodeMixShader');ad.inputs[0].default_value=.62;d=t.nodes.new('ShaderNodeBsdfDiffuse');l=t.nodes.new('ShaderNodeBsdfTranslucent')
    g=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale_,scale_*1.7,1);mp.inputs['Location'].default_value=(seed,seed*.7,0);mp.inputs['Rotation'].default_value=(0,0,.5);w=t.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=.8;w.inputs['Detail'].default_value=3
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=13;n.inputs['Roughness'].default_value=.58;n.inputs['Distortion'].default_value=.35
    t.links.new(g.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs['Vector']);r=t.nodes.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs['From Min'].default_value=1-cover;r.inputs['From Max'].default_value=1-cover+.24;t.links.new(n.outputs[0],r.inputs['Value'])
    c=t.nodes.new('ShaderNodeMapRange');c.inputs['From Min'].default_value=1-cover+.05;c.inputs['From Max'].default_value=1-cover+.34;c.inputs['To Min'].default_value=.95;c.inputs['To Max'].default_value=dark;t.links.new(n.outputs[0],c.inputs['Value'])
    for q in(d,l):t.links.new(c.outputs[0],q.inputs[0])
    t.links.new(r.outputs[0],mix.inputs[0]);t.links.new(tr.outputs[0],mix.inputs[1]);t.links.new(d.outputs[0],ad.inputs[1]);t.links.new(l.outputs[0],ad.inputs[2]);t.links.new(ad.outputs[0],mix.inputs[2]);t.links.new(mix.outputs[0],o.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=2,location=(0,0,2200));p=bpy.context.object;p.scale=(60000,60000,1);bpy.ops.object.transform_apply(scale=True,location=False);p.data.materials.append(m);p.visible_shadow=False
for k in sys.argv[4].split(','):
    s=reset(spp=spp,w=2000,h=1000,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast';el,az=E[k]
    s.cycles.transparent_max_bounces=16
    t=s.world.node_tree;b=t.nodes['Background'];n=t.nodes.new('ShaderNodeTexSky');n.sky_type='MULTIPLE_SCATTERING';n.sun_elevation=math.radians(max(el,-16));n.sun_rotation=math.radians(az);n.sun_disc=k in('netz','late','shkiah','day','morning');n.sun_size=math.radians(.8);n.sun_intensity=.006;n.altitude=20
    for a,v in(('air_density',1.0),('aerosol_density',1.3),('ozone_density',1.5)):
        if hasattr(n,a):setattr(n,a,v)
    t.links.new(n.outputs[0],b.inputs[0]);b.inputs[1].default_value={'night':1,'dawn':3.0,'netz':.16,'morning':.050,'day':.042,'late':.075,'shkiah':.26,'dusk':2.2}[k]
    if k=='night':
        t.links.remove(b.inputs[0].links[0]);g=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeValToRGB');t.links.new(g.outputs['Generated'],sp.inputs[0]);t.links.new(sp.outputs[2],r.inputs[0]);r.color_ramp.elements[0].color=(.050,.046,.060,1);r.color_ramp.elements[1].color=(.0035,.0055,.016,1);r.color_ramp.elements[1].position=.42;t.links.new(r.outputs[0],b.inputs[0])
    a,e=math.radians(az),math.radians({'netz':-.5,'shkiah':-1.0,'dusk':-2.5,'dawn':-2.5}.get(k,el))
    if k!='night':
        d=Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)));E_={'dawn':(.22,(1,.40,.30)),'netz':(3.0,(1,.50,.22)),'morning':(2.6,(1,.90,.76)),'day':(2.6,(1,.94,.86)),'late':(3.4,(1,.66,.34)),'shkiah':(3.4,(1,.38,.16)),'dusk':(.28,(1,.34,.30))}[k];q_=light('SUN','s',E_[0]*(2.4 if k in('netz','shkiah','late') else 1.5),E_[1],rot=(-d).to_track_quat('-Z','Y').to_euler(),angle=.02);q_.visible_glossy=False
    clouds({'night':.44,'dawn':.50,'netz':.53,'morning':.50,'day':.52,'late':.52,'shkiah':.55,'dusk':.52}[k],1/5200,.42,{'night':3,'dawn':8,'netz':8.4,'morning':9,'day':10,'late':11.2,'shkiah':11.4,'dusk':11.8}[k])
    towers(k)
    w=mat('sea',(.004,.008,.011),.20 if k in('day','morning','late') else .09,0);w.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.33
    tt=w.node_tree;g=tt.nodes.new('ShaderNodeTexCoord');mp=tt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.10,.26,1);nn=tt.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=1;nn.inputs['Detail'].default_value=9;nn.inputs['Roughness'].default_value=.6;bu=tt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.9
    tt.links.new(g.outputs['Object'],mp.inputs[0]);tt.links.new(mp.outputs[0],nn.inputs['Vector']);tt.links.new(nn.outputs[0],bu.inputs['Height']);tt.links.new(bu.outputs[0],tt.nodes['Principled BSDF'].inputs['Normal'])
    bpy.ops.mesh.primitive_plane_add(size=16000);bpy.context.object.data.materials.append(w)
    c=cam((0,0,1400),(0,100000,1400),30);c.data.clip_end=2e5;c.data.clip_start=.5;c.data.shift_y=.135
    render(S+f'look/sky2-{k}.png');print('SKY',k,flush=True)
