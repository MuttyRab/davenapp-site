# stand.py <port> <w> : stretches of the page in which the screen does not change (mean difference under .35 of 255 from one stop to the next, the thin top bar left out)
import sys,glob,os,numpy as np;from PIL import Image
port,w=sys.argv[1:];F=sorted(glob.glob(f'/tmp/claude-0/s/286183541315/scratchpad/v/tmp/stand-{port}-{w}/*.jpg'));Y=[int(os.path.basename(f)[:-4]) for f in F]
def L(f):
    i=Image.open(f).convert('RGB');return np.asarray(i.resize((160,round(160*i.height/i.width)),Image.BOX),np.float32)
a=L(F[0]);D=[]
for f in F[1:]:
    b=L(f);D.append(float(np.abs(a-b).mean()));a=b
R=[];s=0
for k,d in enumerate(D+[99]):
    if d>=.35:
        if k-s>=2:R.append((Y[k]-Y[s],Y[s],Y[k]))
        s=k+1
R.sort(reverse=True);print(w,'stops',len(F),'still px in all',sum(r[0] for r in R));print([f'{r[0]} at {r[1]}-{r[2]}' for r in R[:14]])
