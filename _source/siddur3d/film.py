# from the bare pictures and the app's pages to the finished moments of the shelf's film: python film.py <bare folder> <textures> <out folder> <desk|port>
# Every moment has a place in units: 0 is the shelf film's picture 10, 31 the open siddur, then three leaves of 12, 67 to 91 the way to the open machzor, 91 to 131 the machzor back to its place, and 131 is the shelf film's picture 40.
# Kept by date: a moment is made again only if its picture or a page is newer.
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from frames import *
NAMES=['shach','teh','est','hag'];OPEN,LEAF,WAY,BACK=31,12,24,40;TOTAL=OPEN+3*LEAF+WAY+BACK
STILL={'o30','t1','t11'}   # hardly a point of movement: rendered, and left out of the film for its weight (o28, o29, t2 and t10 were left out at first: the letters of the page that comes down stood double)
def moments():                                                                               # (place, picture, spread, name)
    L=[(k,nm('o',k),0,nm('o',k)) for k in O if nm('o',k) not in STILL]
    for s in range(3):L+=[(OPEN+LEAF*s+k,nm('t',k),s,nm('t',k)+f'-{s}') for k in T if nm('t',k) not in STILL]+[(OPEN+LEAF*(s+1),'o31',s+1,f'o31-{s+1}')]
    a=OPEN+3*LEAF;return L+[(a+WAY*q/100,nm('a',q),3,nm('a',q)) for q in AS]+[(a+WAY+BACK*v/100,nm('b',v),3,nm('b',v)) for v in BS if v<100]
if __name__=='__main__':
    B,TX,O_,F=sys.argv[1:5]
    from page import *
    os.makedirs(O_,exist_ok=True);P={};tx=lambda n:P.setdefault(n,ratio(cv2.imread(f'{TX}/{n}.png')[...,::-1]))
    for at,n,k,name in moments():
        a=f'{B}/{F}-{n}';o=f'{O_}/{F}-{name}';p=lambda q,s:tx(f'{NAMES[q]}-{s}')
        if not os.path.exists(a+'.json'):continue
        src=[a+'.json',f'{TX}/{NAMES[k]}-r.png',f'{TX}/{NAMES[k]}-l.png']
        if os.path.exists(o+'.json') and os.path.getmtime(o+'.json')>max(map(os.path.getmtime,src)):continue
        pages={1:p(k,'l'),2:p(k,'r')} if n[0]!='t' else {1:p(k+1,'l'),2:p(k,'r'),3:p(k,'l'),4:p(k+1,'r')}
        if n[0] in 'ab':pages.update({5:tx('kol2-l'),6:tx('kol2-r')})
        j=json.load(open(a+'.json'));view(lay(a,pages),j,o+'.part.png');os.replace(o+'.part.png',o+'.png');json.dump({'c':j.get('c',[[2,2],[3,2],[3,3],[2,3]]),'f':j.get('f',0),'of':n,'spread':NAMES[k]},open(o+'.json','w'));print(F,name,flush=True)
