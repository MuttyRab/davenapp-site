# passage_lead.py : how the menorah goes through the small pictures of the room above the passage (x, y in widths of the picture, one place for each of the 20), written into the head of the days' rolls ("lead"). After passage_roll.py. ROLLS as there
import json,struct,os,numpy as np
S='/tmp/claude-0/s/286183541315/scratchpad/';R=os.environ['ROLLS']
for f,Z in(('desk',('desk',)),('port',('port','mini'))):
    js=[json.load(open(S+f'bp/passage/{f}-{i:03d}.json')) for i in range(49)];us=[j['u'] for j in js];h=js[0]['size'][1]/js[0]['size'][0]
    L=[[round(float(np.interp(json.load(open(S+f'bp/room/{f}-{i:03d}.json'))['u'],us,[j['fl'][4][k] for j in js]))*(h if k else 1),4) for k in(0,1)] for i in range(20)];print(f,L)
    for z in Z:
        b=open(R+f'days-{z}.roll','rb').read();l=struct.unpack('>I',b[:4])[0];H=json.loads(b[4:4+l]);H['lead']=L;d=json.dumps(H,separators=(',',':')).encode();open(R+f'days-{z}.roll','wb').write(struct.pack('>I',len(d))+d+b[4+l:])
