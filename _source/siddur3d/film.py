# from the bare pictures and the app's pages to the finished moments of the shelf's film: python film.py <bare folder> <textures> <out folder> <desk|port>
# Every moment has a place in units: 0 is the shelf film's picture 10, 31 the open siddur, 43 the reader bent over the Shema (near/), then two leaves of 12 (with the first the reader sits up again; until v139 there was a third, Megillas Esther), 67 to 91 the way to the open machzor, 91 to 131 the machzor back to its place, and 131 is the shelf film's picture 40.
# PART=<folder>: the pictures with the app's phone held over the book (hand/handphone.py) are laid in where there are any; SCREENS=<folder> has its pages. Their corners go into 'k'; 'c' belongs to the phone of the shelf.
# Kept by date: a moment is made again only if its picture or a page is newer.
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from frames import *
NAMES=['shach','teh','hag'];OPEN,NEAR,LEAF,WAY,BACK=31,12,12,24,40;TURNS_=len(NAMES)-1;TOTAL=OPEN+NEAR+TURNS_*LEAF+WAY+BACK;RS=sorted(list(range(1,12))+[2.5,8.5,9.5]+[k+t for k in range(3,8) for t in(.33,.67)])
STILL={'o30','t1','t11'}   # hardly a point of movement: rendered, and left out of the film for its weight (o28, o29, t2 and t10 were left out at first: the letters of the page that comes down stood double)
SLIDE=(OPEN+NEAR+LEAF+3,OPEN+NEAR+LEAF+9)                                                     # while the leaf goes over, the app goes from Tehillim to the Haggadah
def moments():                                                                               # (place, picture, spread, name)
    L=[(k,nm('o',k),0,nm('o',k)) for k in O if nm('o',k) not in STILL]
    L+=[(OPEN+k,nm('n',k),0,nm('n',k)) for k in range(1,NEAR+1)]+[(OPEN+NEAR+k,nm('r',k),0,nm('r',k)) for k in RS]+[(OPEN+NEAR+LEAF,'o31',1,'o31-1')]
    for s in range(1,TURNS_):L+=[(OPEN+NEAR+LEAF*s+k,nm('t',k),s,nm('t',k)+f'-{s}') for k in T if nm('t',k) not in STILL]+[(OPEN+NEAR+LEAF*(s+1),'o31',s+1,f'o31-{s+1}')]
    a=OPEN+NEAR+TURNS_*LEAF;return L+[(a+WAY*q/100,nm('a',q),TURNS_,nm('a',q)) for q in AS]+[(a+WAY+BACK*v/100,nm('b',v),TURNS_,nm('b',v)) for v in BS if v<100]
if __name__=='__main__':
    B,TX,O_,F=sys.argv[1:5]
    from page import *
    PART=os.environ.get('PART');HAND=None
    if PART:sys.path.insert(0,PART+'/..');import handlay as HAND;from slide import screen
    os.makedirs(O_,exist_ok=True);P={};tx=lambda n:P.setdefault(n,ratio(cv2.imread(f'{TX}/{n}.png')[...,::-1]))
    def held(n,k,F):                                                                             # the picture of the phone that goes with this moment
        if not PART or n[0] not in 'rtao' or n[0]=='o' and (n!='o31' or not k):return None
        q=f'{PART}/{F}-{n if n[0]!="o" else "h%d"%k}.json';return q if os.path.exists(q) else None
    for at,n,k,name in moments():
        a=f'{B}/{F}-{n}' if n[0] not in 'nr' else f'{os.environ["NEARS"]}/{F}-{n}';o=f'{O_}/{F}-{name}';p=lambda q,s:tx(f'{NAMES[q]}-{s}')
        if not os.path.exists(a+'.json'):continue
        calm=f'{os.environ.get("CALM","")}/{F}-{n}.npz';src=[a+'.json',*([calm] if os.path.exists(calm) else []),*([q for q in[held(n,k,F)] if q]),f'{TX}/{NAMES[k]}-r.png',f'{TX}/{NAMES[k]}-l.png']
        if os.path.exists(o+'.json') and os.path.getmtime(o+'.json')>max(map(os.path.getmtime,src)):continue
        pages={1:p(k,'l'),2:p(k,'r')} if n[0] not in 'tr' else {1:p(k+1,'l'),2:p(k,'r'),3:p(k,'l'),4:p(k+1,'r')}
        if n[0] in 'ab':pages.update({5:tx('kol2-l'),6:tx('kol2-r')})
        j=json.load(open(a+'.json'));h=held(n,k,F);x=HAND.whole(a,h[:-5],{**pages,7:screen((at-SLIDE[0])/(SLIDE[1]-SLIDE[0]))}) if h else lay(a,pages);x=np.maximum(0,x+np.load(calm)['d'].astype(np.float32)) if os.path.exists(calm) else x;view(x,j,o+'.part.png');os.replace(o+'.part.png',o+'.png');json.dump({'c':j.get('c',[[2,2],[3,2],[3,3],[2,3]]),'f':j.get('f',0),'of':n,'spread':NAMES[k],**({'k':json.load(open(h))['c']} if h else {})},open(o+'.json','w'));print(F,name,flush=True)
