# split.py : from the whole rolls in rollfull/ to what the site serves. No picture is drawn again.
# 1. the glass of the phone in every picture of the days and Kedusha goes into the heading ('c'), so a passage can take hold of the phone wherever its film stands
# 2. the first half of a film (every second picture) stays in x.roll, the rest goes into x.more: two plain files instead of a byte range, which a filter that compresses anew gets wrong
import os,sys,json,struct,glob
import numpy as np
S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools');sys.argv=['roll'];os.environ.setdefault('DATES',S+'dmd/');os.environ['ROLLS']=S+'rollx/'
import roll as T
from roll import *
O=S+'w21/assets/roll/'
def flat(c):return [round(float(v),4) for q in c for v in q]
def days_c(f):
    a,b=19,2*DAY+156;path=pch([0,20,56,80,158,184,200,251],[0,7,33,41,50,69,83,132]);pos=np.array([path(m%DAY)+132*(m//DAY) for m in range(a,b+1)]);w=np.diff(pos)/(pos[-1]-pos[0])*.62+.38/(b-a);at=[a+i for i in even_by(w,210)]
    return [flat(json.load(open(S+('dmd/' if f=='desk' else 'dmp/')+f'{f}-{i%(3*DAY):03d}.json'))['c']) for i in at]
def ked_c(f):
    na=DRAWN(f'ked2/{f}-a',67);have=[i for i in range(36,96) if os.path.exists(G9+f'ked2/{f}-s-{i:03d}.json')];near=lambda i:min(have,key=lambda z:abs(z-i));g=lambda k,i:json.load(open(G9+f'ked2/{f}-{"as"[k]}-{(na(i) if k==0 else near(i)):03d}.json'))['c']
    return [flat(g(0 if i<51 else 1,i)) for i in range(96)]
if __name__=='__main__':
    tot=0
    for p in sorted(glob.glob(S+'rollfull/*.roll')):
        n=os.path.basename(p)[:-5];name,form=n.split('-');b=open(p,'rb').read();k=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+k]);src='desk' if form=='desk' else 'port'
        if name=='days':h['c']=days_c(src)
        if name=='kedusha':h['c']=ked_c(src)
        if name=='watch':x=0 if form=='desk' else round(.82*526);w=1200 if form=='desk' else 674;h['c']=[[round((v*1200-x)/w if z%2==0 else v*675/674,5) for z,v in enumerate(q)] for q in json.load(open(S+'exr/wglass.json'))]
        if 'c' in h and name in('days','kedusha'):print(n,'first',h['c'][0],'last',h['c'][-1])
        half=(h['n']+1)//2;h['half']=half;body=b[4+k:];cut=sum(h['size'][:half]);assert len(body)==sum(h['size'])
        j=json.dumps(h,separators=(',',':')).encode();open(O+n+'.roll','wb').write(struct.pack('>I',len(j))+j+body[:cut]);open(O+n+'.more','wb').write(body[cut:]);tot+=1
    print(tot,'films')
