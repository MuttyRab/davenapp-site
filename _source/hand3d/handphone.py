# The app's own phone, held over the open siddur: only the part of each picture that the phone (with its shadow and what its screen throws) touches is rendered, for the camera and the book of open.py.
#   python handphone.py <spp> <scale> <threads> <desk|port> <folder> <names> [draft]
# For every moment, cut to one part of the picture that both sides know (json 'box', in points of the full picture):
#   <F>-<n>.exr        linear light, bare paper, the screen dark, with its glare; <F>-<n>-uv.npz  which page or screen (7) is there and where on it, 3 x 3 in a point
#   <F>-<n>-lit.exr    only what a white screen throws on everything else: times the mean of any screen it is that screen's light
import sys,os,json,math,time
H_=os.path.dirname(os.path.abspath(__file__));SRC=os.environ.get('SID','/home/user/davenapp-site/_source/siddur3d');DRAFT=len(sys.argv)>7
argv=sys.argv[:7];M_=argv[6][0]=='a';NAME_=SRC+('/mach.py' if M_ else '/open.py');src=open(NAME_).read();cut=src.index('loop=src0[CUT_:]' if M_ else 'import time\nfor n in want:');sys.argv=argv;__file__=NAME_;exec(compile(src[:cut],NAME_,'exec'))
if M_:exec(compile(src0[src0.index('def uvpass(name)'):src0.index('im=s.render.image_settings')],NAME_,'exec'));im=s.render.image_settings;im.file_format='OPEN_EXR';im.color_depth='16';im.exr_codec='ZIP'
import numpy as np
from mathutils import Euler
W_,H__=s.render.resolution_x,s.render.resolution_y;sc['page']=7
scr=sc.data.materials[0];bs=scr.node_tree.nodes['Principled BSDF']
for l in list(bs.inputs['Emission Color'].links):scr.node_tree.links.remove(l)
bs.inputs['Emission Color'].default_value=(1,1,1,1);bs.inputs['Emission Strength'].default_value=0
# where the phone is, in the reader's own view: k = 0 below the edge of the picture, 1 held where it is read, and on to 2, down again. The hand is never quite still: it goes on turning a little all the time
def held(k,drift=0):
    e=soft(min(1,k));o=soft(max(0,k-1));u=e*(1-o);fx=A(.80,.69)+A(.03,.05)*(1-e)+A(.05,.06)*o;fy=A(.535,.52)+(1-e)*A(1.12,.98)+o*A(1.15,1.0);d=A(425,292)-A(48,26)*soft(drift)
    yaw=math.radians(A(-13,-12)+(1-e)*-26+o*22+drift*A(9,8));pitch=math.radians(-6+(1-e)*30-o*18+drift*2);roll=math.radians(A(-3.2,-3)-(1-e)*9+o*8+drift*1.2)
    cm=c.data;x=(fx-.5+cm.shift_x)*36/cm.lens*d;y=((.5-fy)*H__/W_+cm.shift_y)*36/cm.lens*d;q=c.rotation_quaternion.normalized();p.rotation_mode='QUATERNION';p.rotation_quaternion=q@Euler((pitch,yaw,roll),'XYZ').to_quaternion();p.location=c.location+q@(Vector((x,y,-d))*M)
    edge.location=p.location+q@(Vector((110,40,60))*M);edge.rotation_euler=(p.location-edge.location).to_track_quat('-Z','Y').to_euler();edge.data.energy=6*u+.01
def moment(n):
    k=float(n[1:])
    if n[0]!='a':tame(99)
    if n[0]=='n':pose(1);near(k/NN)
    elif n[0]=='r':pose(1,k/NT);near(1-k/NT);held((k-3)/9)
    elif n[0]=='t':pose(1,k/NT if k else None);held(1,k/NT)
    elif n[0]=='h':pose(1);held(1,k-1)                                                       # h1 over Tehillim, h2 over the Haggadah
    elif n[0]=='a':draw(n);held(1+max(0,k-10)/38,1+k/25)
BOX=json.loads(os.environ.get('BOX','null')) or A([.44,.0,1,1],[.22,.0,1,1])                  # left, top, right, bottom of the part
def border():
    r=s.render;r.use_border=True;r.use_crop_to_border=True;x0,y0,x1,y1=[int(round(v*n)) for v,n in zip(BOX,(W_,H__,W_,H__))];r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/W_,x1/W_,1-y1/H__,1-y0/H__;return [x0,y0,x1,y1]
if __name__=='__main__' and 'HOLD' not in os.environ:
    for n in want:
        dst=f'{O}/{F}-{n}';t0=time.time()
        if os.path.exists(dst+'.json'):continue
        moment(n);c.data.dof.aperture_fstop=float(os.environ.get('STOP','64'));box_=border();s.render.filepath=dst+'.part.exr';bpy.ops.render.render(write_still=True);uvpass(f'{F}-{n}')
        # the light of the screen alone
        L_=[(o,o.hide_render) for o in bpy.data.objects if o.type=='LIGHT'];bg=s.world.node_tree.nodes['Background'].inputs[1];w0=bg.default_value
        for o,_ in L_:o.hide_render=True
        bg.default_value=0;bs.inputs['Emission Strength'].default_value=.30;sc.visible_camera=False;s.render.filepath=dst+'-lit.exr';bpy.ops.render.render(write_still=True);sc.visible_camera=True;bs.inputs['Emission Strength'].default_value=0;bg.default_value=w0
        for o,h in L_:o.hide_render=h
        os.replace(dst+'.part.exr',dst+'.exr');json.dump({'view':[s.view_settings.view_transform,s.view_settings.look,s.view_settings.exposure,s.view_settings.gamma],'camera':[list(r) for r in c.matrix_world],'phone':[list(r) for r in p.matrix_world],'lens':c.data.lens,'shift':[c.data.shift_x,c.data.shift_y],'box':box_,'c':corners(sc),'spp':spp,'strength':.30,'seconds':round(time.time()-t0)},open(dst+'.json','w'));print('HAND',F,n,round(time.time()-t0),flush=True)
