# fin.py <scene> <folder with whole rolls>: puts newly packed pictures into the site's two files, keeping what the heading already says of them (c, cues are the new ones if packed)
import sys,json,struct;S='/tmp/claude-0/s/286183541315/scratchpad/';n,d=sys.argv[1:3]
def rd(p):b=open(p,'rb').read();k=struct.unpack('>I',b[:4])[0];return json.loads(b[4:4+k]),b[4+k:]
for f in('desk','port','mini'):
    h,b=rd(S+f'{d}/{n}-{f}.roll');o,_=rd(S+f'w21/assets/roll/{n}-{f}.roll');assert (h['n'],h['w'],h['h'])==(o['n'],o['w'],o['h']);h={**o,**h};h['half']=o['half'];c=sum(h['size'][:h['half']]);assert len(b)==sum(h['size']);j=json.dumps(h,separators=(',',':')).encode()
    open(S+f'w21/assets/roll/{n}-{f}.roll','wb').write(struct.pack('>I',len(j))+j+b[:c]);open(S+f'w21/assets/roll/{n}-{f}.more','wb').write(b[c:]);print(n,f,sorted(h),len(b)//1024,'KB')
