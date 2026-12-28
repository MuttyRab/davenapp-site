from PIL import Image
C='cap/';O='/home/user/davenapp-site/assets/app/'
import os;os.makedirs(O,exist_ok=True)
# name: (capture, crop in CSS px or None)
J={'today':('t-today-am',(0,0,402,752)),'zmanim':('f-zman-dark',(0,374,402,834)),'rest':('t-gate',None),'reader':('r-modeh',(0,0,402,776)),'translation':('e-bi',(0,0,402,488)),'calendar':('t-cal',(0,0,402,560)),'zmanim-full':('t-zmanim',None),'today-full':('t-today-am',None),'today-he':('e-he-today',None),'tehillim':('t-tehillim',None),'opinions':('t-tzman',None)}
for n,(s,c) in J.items():
    i=Image.open(C+s+'.png').convert('RGB')
    if c:i=i.crop([v*3 for v in c])
    for w in(1206,804):
        r=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
        r.save(f'{O}{n}-{w}.webp',quality=86,method=6);r.save(f'{O}{n}-{w}.avif',quality=70,subsampling='4:4:4')
    print(n,i.size,[os.path.getsize(f'{O}{n}-{w}.{e}')//1024 for w in(1206,804) for e in('webp','avif')])
