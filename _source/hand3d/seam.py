import sys,os,json
sys.argv=['x'];from handlay import *;from slide import screen
S='/tmp/claude-0/s/286183541315/scratchpad/';n,F,k=os.environ.get('N','h1'),os.environ.get('F','desk'),int(os.environ.get('K','1'))
tx=lambda n:ratio(cv2.imread(f'{S}sid3/tex3/{n}.png')[...,::-1]);NM=['shach','teh','hag'];b=os.environ.get('B','full/desk-o31')
pg={1:tx(NM[k]+'-l'),2:tx(NM[k]+'-r'),7:screen(float(os.environ.get('V','0')))};a=f'{S}handp/full/{F}-{n}';j=json.load(open(a+'.json'));bj=json.load(open(f'{S}sid3/{b}.json'))
view(whole(S+'sid3/'+b,None,pg),bj,S+'v/tmp/a.png');G=float(os.environ.get('ST','.3'));json.dump({**j,'strength':G},open(a+'.json','w'));view(whole(S+'sid3/'+b,a,pg),bj,S+'v/tmp/q.png');json.dump(j,open(a+'.json','w'))
