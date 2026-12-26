# from the bare pictures and the app's pages to the finished moments, in the order of the page: python film.py <bare folder> <textures> <out folder> <desk|port>
# out/<form>-000.png is the first after the shelf film's picture 10; the last is its picture 40. Kept by date: a moment is made again only if its picture or a page is newer.
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
B,TX,O,F=sys.argv[1:5];NAMES=['shach','maa','teh','est','hag'];NO,NT,NC=32,12,18
def moments():
    L=[(f'o{i}',0) for i in range(1,NO)]
    for k in range(4):L+=[(f't{i}',k) for i in range(1,NT)]+[(f'o{NO-1}',k+1)]
    return L+[(f'c{i}',4) for i in range(1,NC+1)]
if __name__=='__main__':
    from page import *
    os.makedirs(O,exist_ok=True);T={};tx=lambda n:T.setdefault(n,ratio(cv2.imread(f'{TX}/{n}.png')[...,::-1]))
    for i,(n,k) in enumerate(moments()):
        a=f'{B}/{F}-{n}';o=f'{O}/{F}-{i:03d}';p=lambda q,s:tx(f'{NAMES[q]}-{s}')
        if not os.path.exists(a+'.json'):continue
        src=[a+'.json',f'{TX}/{NAMES[k]}-r.png',f'{TX}/{NAMES[k]}-l.png']
        if os.path.exists(o+'.json') and os.path.getmtime(o+'.json')>max(map(os.path.getmtime,src)):continue
        pages={1:p(k,'l'),2:p(k,'r')} if n[0]!='t' else {1:p(k+1,'l'),2:p(k,'r'),3:p(k,'l'),4:p(k+1,'r')}
        j=json.load(open(a+'.json'));view(lay(a,pages),j,o+'.part.png');os.replace(o+'.part.png',o+'.png');json.dump({'c':j.get('c',[[2,2],[3,2],[3,3],[2,3]]),'f':j.get('f',0),'of':n,'spread':NAMES[k]},open(o+'.json','w'));print(F,i,n,flush=True)
