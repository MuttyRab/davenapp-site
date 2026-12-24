# leather-bound seforim with raised bands and gilt lettering
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
FONT=None
def leather(name,c,c2=None):
    m=mat(name,hexl(c),.40,0,Specular_IOR_Level=.34);noise_bump(m,150,.34,.0035,hexl(c2 or c),5,5);return m
def gilt():
    m=mat('gilt',hexl('#e9b95f'),.24,1.0);noise_bump(m,90,.18,.0012);return m
def pages():
    m=mat('pages',hexl('#d9c49a'),.7);t=m.node_tree;b=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeTexCoord');w=t.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=9;w.inputs['Distortion'].default_value=.6;w.bands_direction='X';t.links.new(g.outputs['Object'],w.inputs['Vector']);u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.5;u.inputs['Distance'].default_value=.004;t.links.new(w.outputs[1],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal']);return m
def arcband(T,b,z0,z1,out,m,th=2.2,n=40,name='arc'):
    # strip following the curve of the spine
    def P(u,o):
        x=u*T/2;y=-b*(1-u*u);s=1+o/(T/2);return x*s,y-o
    V=[];F=[]
    for z in(z0,z1):
        for o in(out,-th):
            for i in range(n+1):V.append((*[c*M for c in P(-1+2*i/n,o)],z*M))
    k=n+1
    for i in range(n):
        F+=[(i,i+1,2*k+i+1,2*k+i),(k+i+1,k+i,3*k+i,3*k+i+1),(i+1,i,k+i,k+i+1),(2*k+i,2*k+i+1,3*k+i+1,3*k+i)]
    F+=[(0,2*k,3*k,k),(n,k+n,3*k+n,2*k+n)]
    o=obj(name,V,F,m,True,40);b_=o.modifiers.new('b','BEVEL');b_.width=min(.7,(z1-z0)*.35,max(out,.3)*.8)*M;b_.segments=3;b_.limit_method='ANGLE';return o
def text(body,size,m,bend=None,ext=.35):
    global FONT
    FONT=FONT or bpy.data.fonts.load(S+'frank500.ttf')
    d=bpy.data.curves.new('t','FONT');d.body=body[::-1];d.font=FONT;d.size=size*M;d.extrude=ext*M;d.bevel_depth=.12*M;d.resolution_u=10;d.align_x='CENTER';d.align_y='CENTER'
    o=bpy.data.objects.new('t',d);bpy.context.collection.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    xs=[v.co.x for v in me.vertices];ys=[v.co.y for v in me.vertices];cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2
    for v in me.vertices:
        x,z,h=v.co.x-cx,v.co.y-cy,v.co.z;y=-h
        if bend:T,b=bend;u=x/M/(T/2);y=-h-b*(1-u*u)*M
        v.co=(x,y,z)
    me.materials.clear();me.materials.append(m);q=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(q);return q,(max(xs)-min(xs))/M
def book(title,T,H,D,lea,gold,pg,cover=None,ts=None):
    b=T*.17;k=[]
    k.append(arcband(T,b,0,H,0,lea,3.2,name='spine'))
    for s in(-1,1):
        o=box('board',s*T/2-(3.2 if s>0 else 0),s*T/2+(0 if s>0 else 3.2),-.5,D,0,H,lea,1.1);k.append(o)
    k.append(box('pages',-T/2+3,T/2-3,2,D-5,4,H-5,pg,.5))
    zs=[H*.13,H*.30,H*.47,H*.64,H*.86]
    for z in zs:
        k.append(arcband(T,b,z-2.1,z+2.1,2.0,lea))
        for e in(-5.2,5.2):k.append(arcband(T,b,z+e-.45,z+e+.45,.18,gold,1))
    for z in(4,7.2,H-7.2,H-4):k.append(arcband(T,b,z-.4,z+.4,.18,gold,1))
    size=ts or T*.40;t,w=text(title,size,gold,(T,b))
    mx=T*.80
    if w>mx:
        bpy.data.objects.remove(t);t,w=text(title,size*mx/w,gold,(T,b))
    t.location.z=(zs[3]+zs[4])/2*M;k.append(t)
    # a small tooled lozenge in the other panels
    for a,c in((0,1),(1,2),(2,3)):
        z=(zs[a]+zs[c])/2;r=T*.085;me=text('׃',1,gold)[0];bpy.data.objects.remove(me)
        V=[(0,0,r),(r*.62,0,0),(0,0,-r),(-r*.62,0,0)];V=[(x*M,(-b*(1-(x/(T/2))**2)-.35)*M,(zz+z)*M) for x,_,zz in V]+[(0,(-b-.75)*M,z*M)]
        k.append(obj('loz',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],gold,False))
    if cover:
        # gilt frame and title on the front board; a Hebrew sefer opens from the right, so the front is the -x board
        x=-T/2;gx=lambda y0,y1,z0,z1:k.append(box('g',x-.35,x+.2,y0,y1,z0,z1,gold,.15))
        for ins,w_ in((9,1.3),(12.5,.6)):
            gx(ins,D-ins,ins,ins+w_);gx(ins,D-ins,H-ins-w_,H-ins);gx(ins,ins+w_,ins,H-ins);gx(D-ins-w_,D-ins,ins,H-ins)
        t,w=text(cover,D*.27,gold,None,.6);
        if w>D*.62:bpy.data.objects.remove(t);t,w=text(cover,D*.27*D*.62/w,gold,None,.6)
        t.rotation_euler=(0,0,-math.pi/2);t.location=(x*M,D/2*M,H*.60*M);k.append(t)
    return parent(k,'book-'+title)
