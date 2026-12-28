# take.sh <INDEX link>: fetch the card's pictures, check them, then make the film, its motion fields and its stills in w21
set -e; S=/tmp/claude-0/s/286183541315/scratchpad; cd $S; [ "$1" = none ] || bash /home/user/davenapp-site/_source/gpu-compass/get.sh "$1" cmp/card || true   # with "none" only the processor's own
[ "$1" = none ] || bl/bin/python -B /home/user/davenapp-site/_source/gpu-compass/join.py cmp/cpu cmp/card || { echo "JOIN: look before going on"; exit 4; }
# what the card was not let make comes from the processor, packed the same way; a picture of the card is never replaced
rm -rf cmp/fill cmp/fillin; mkdir -p cmp/full cmp/fillin; [ "$1" = none ] || { rm -f cmp/full/*; cp cmp/card/full/*.avif cmp/full/; }; for f in cmp/cpu/*.png; do b=$(basename $f .png); case $b in *.part) continue;; esac; [ -e cmp/full/$b.avif ] || ln -s $S/$f cmp/fillin/; done
[ -n "$(ls cmp/fillin)" ] && { bl/bin/python /home/user/davenapp-site/_source/gpu-compass/pack.py cmp/fillin cmp/fill; echo "from the processor: $(ls cmp/fill)" | tr '\n' ' '; echo; cp -n cmp/fill/*.avif cmp/full/; }
n=$(ls cmp/full/*.avif | wc -l); echo "PICTURES $n of 194"; [ "$n" = 194 ] || { echo NOTALL; exit 3; }
bl/bin/python -I - <<'P'
from PIL import Image;import numpy as np,glob
S='/tmp/claude-0/s/286183541315/scratchpad/cmp/full/';bad=[]
for f,w in(('desk',(1600,900)),('port',(880,1320))):
    A=[np.asarray(Image.open(S+f'{f}-{i:03d}.avif').convert('RGB').resize((w[0]//8,w[1]//8),Image.BOX),np.float32) for i in range(97)]
    for i in range(97):
        z=Image.open(S+f'{f}-{i:03d}.avif').size
        if z!=w:bad.append((f,i,z))
    d=[float(np.abs(A[i+1]-A[i]).mean()) for i in range(96)]
    # a picture that does not belong between its neighbours
    m=[float(np.abs(A[i]-(A[i-1]+A[i+1])/2).mean()) for i in range(1,96)]
    print(f,'step min %.2f median %.2f max %.2f'%(min(d),np.median(d),max(d)),'odd ones out',[(i+1,round(v,2)) for i,v in enumerate(m) if v>4*np.median(m)],flush=True)
print('WRONG SIZE',bad)
P
export ROLLS=$S/w21/assets/roll/ J=3; rm -f w21/assets/roll/compass-*; bl/bin/python tools/roll.py compass
bl/bin/python -I - <<'P'
import subprocess
from PIL import Image
S='/tmp/claude-0/s/286183541315/scratchpad/'
for f in('desk','port'):
    im=Image.open(S+f'cmp/full/{f}-096.avif').convert('RGB');im.save(S+f'w21/assets/film/compass-{f}.avif',quality=62,speed=2,subsampling='4:4:4');print(f,im.size)
P
(bl/bin/python tools/flow.py compass-desk & bl/bin/python tools/flow.py compass-port & wait); bl/bin/python tools/flowpack.py compass-desk compass-port; ls -la w21/assets/roll/compass-* w21/assets/film/compass-*; echo TAKEN
