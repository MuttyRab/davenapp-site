import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/tools')
from prev import warp;import json,os,numpy as np
from PIL import Image
S='/tmp/claude-0/s/286183541315/scratchpad/'
SCR={'day-tue':'tue','day-chan':'chan','day-purim':'purim','day-av':'av','day-teshuva':'teshuva','day-hoshana':'hoshana','lean':'reader','kos':'reader','lie':'zlist-dark','stack':'cal','teh':'tehillim','nun':'chan','share':'reader'}
def go(n,f):
    a=np.asarray(Image.open(S+f'look/st-{n}-{f}.png').convert('RGB'),np.float32)/255;j=json.load(open(S+f'exr/st-{n}-{f}.json'))
    if 'c' in j:a=warp(a,S+f'cap3/{SCR[n]}.png',j['c'])
    if 'c2' in j:a=warp(a,S+f'cap3/fri-am.png',j['c2'])
    return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
if __name__=='__main__':
    f,w,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);I=[go(n,f) for n in sys.argv[4:]];I=[i.resize((w,round(i.height*w/i.width))) for i in I];h=max(i.height for i in I)
    o=Image.new('RGB',(cols*(w+6),-(-len(I)//cols)*(h+6)))
    for k,i in enumerate(I):o.paste(i,(k%cols*(w+6),k//cols*(h+6)))
    o.save(S+'look.png')
