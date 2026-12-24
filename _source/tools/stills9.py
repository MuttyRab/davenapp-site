# the still of each new scene: the very picture its film sets out from (and, for the shelf on a tall screen, the last one too)
import sys
sys.argv=['roll.py'];sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/tools');exec(open('/tmp/claude-0/s/286183541315/scratchpad/tools/roll.py').read().split("\nfor n in('friday'")[0],globals())
FO='/home/user/davenapp-site/assets/film/';want={'friday':[('friday',0)],'kedusha':[('nusach',36)],'window':[('zman',84),('zman-am',27)],'shelf':[('shelf-first',0),('shelf-last',-1)],'nights':[('nights',0)],'morning':[('morning',0)]}
def pack(name,f,n,cuts,**m):
    form=cuts[0]
    if name=='shelf' and form=='desk':return
    for out,i in want[name]:
        i=i%n;a=f(i);b=avif(a,62,a.shape[1],4)[0];open(FO+f'{out}-{form}.avif','wb').write(b);print(out,form,a.shape[1],a.shape[0],len(b)//1024,'KB','u',round(i/(n-1),4),m['c'][i] if 'c' in m else '',flush=True)
        if out=='friday' and form=='desk':Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(FO+'friday-desk.jpg',quality=84,optimize=True,progressive=True)
for n in sys.stdin.read().split():globals()[n]()
