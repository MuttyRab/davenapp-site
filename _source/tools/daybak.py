# the finished pictures of the daylight watch film, lossless, into the repo's _source/dayw, each once
import glob,os;from PIL import Image
S='/tmp/claude-0/s/286183541315/scratchpad/';D='/home/user/davenapp-site/_source/dayw/'
for p in sorted(glob.glob(S+'dayw/*.png')):
    o=D+os.path.basename(p)[:-4]+'.webp'
    if os.path.exists(o):continue
    try:im=Image.open(p);im.load()
    except OSError:continue
    im=im.convert('RGB') if im.mode!='I;16' else im;im.save(o,lossless=True,quality=40,method=3)
print(len(glob.glob(D+'*.webp')))
