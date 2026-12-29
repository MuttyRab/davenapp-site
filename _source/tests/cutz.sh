node v/tmp/cutz.cjs; bl/bin/python - <<'P'
from PIL import Image;import glob
S='/tmp/claude-0/s/286183541315/scratchpad/out22/'
im=Image.new('RGB',(7*300,2*200))
for r,n in enumerate('lb'):
    for i,f in enumerate(sorted(glob.glob(S+f'cz-{n}[0-9e].png'))[:7]):
        a=Image.open(f).convert('RGB');a.thumbnail((296,196));im.paste(a,(i*300,r*200))
im.save(S+'cz.png')
P
