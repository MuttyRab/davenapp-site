# release 18's stills of the calendar, from the film's own pictures (19 is where it sets out, the nearest listed picture to 110 shows the prayer)
import sys,os;S='/tmp/claude-0/s/286183541315/scratchpad/';os.environ['DATES']=S+'dm/';F=[l.strip().split('/')[1] for l in open('/home/user/davenapp-site/_source/gpu-days/frames.txt') if l.startswith('dates')]
sys.argv=['roll.py'];sys.path.insert(0,S+'tools');exec(open(S+'tools/roll.py').read().split("\nfor n in('friday'")[0],globals())
real=C.still;got=catch(C.dates);FO='/home/user/davenapp-site/assets/film/'
for f in('desk','port'):
    page=min((int(x[-3:]) for x in F if x.startswith(f)),key=lambda i:abs(i-110))
    for i in(19,page):assert '/dates/full/' not in os.path.realpath(S+f'dm/{f}-{i:03d}.png'),'an old picture'
    a=got['days-'+f][0](19);real('day-purim-'+f,a);real('day-purim-page-'+f,got['days-'+f][0](page));print(f,19,page)
    if f=='desk':Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(FO+'day-purim-desk.jpg',quality=80,optimize=True,progressive=True)
