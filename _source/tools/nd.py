import sys,json,cv2
sys.path.insert(0,'/home/user/davenapp-site/_source/siddur3d')
from page import *
S='/tmp/claude-0/s/286183541315/scratchpad/sid3/';tx=lambda n:ratio(cv2.imread(S+f'tex3/{n}.png')[...,::-1]);p=lambda k,s:tx(f'{k}-{s}')
D,O_=sys.argv[1:3]
for F in('desk','port'):
    r=[]
    for n in sys.argv[3].split(','):
        a=S+f'{D}/{F}-{n}'
        try:j=json.load(open(a+'.json'))
        except OSError:continue
        P={1:p('shach','l'),2:p('shach','r')} if n[0]!='r' else {1:p('teh','l'),2:p('shach','r'),3:p('shach','l'),4:p('teh','r')};view(lay(a,P),j,S+f'{D}/{F}-{n}.png');i=cv2.imread(S+f'{D}/{F}-{n}.png');r.append(cv2.resize(i,(480,int(480*i.shape[0]/i.shape[1])),interpolation=cv2.INTER_AREA))
    cv2.imwrite(S+f'../v/tmp/{O_}-{F}.png',np.hstack(r))
