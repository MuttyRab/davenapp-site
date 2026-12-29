# which frames next: order.py <desk|port> <keys|rest> <folder that has frames> [frame names to leave out, such as desk-012]
# keys: the views the film can already be built from, coarse first. rest: what is between them, always halving the widest gap, so a render cut short is still even
import sys,os,json
f,w,o,no=sys.argv[1],sys.argv[2],sys.argv[3],set(sys.argv[4:]);k=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/keys.json'))[f];l=k[::2]+k[1::2]
if w=='rest':
    have=sorted(k);l=[]
    while len(have)<360:
        n=[]
        for a,b in zip(have,have[1:]+[360]):
            if b-a>1:n.append((a+b)//2)
        l+=n;have=sorted(have+n)
print(','.join(str(i) for i in l if f'{f}-{i:03d}' not in no and not os.path.exists(f'{o}/kedusha/{f}-{i:03d}.png')))
