# the wordings and the gilt rule that are pressed into the leather, as one height picture (white is the bottom of the cut)
import os,sys;from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../frank500.ttf';FL=H+'/../frank-latin.ttf';OUT=os.environ.get('DAVEN_STONE',H+'/../stone/')
Q=12  # dots to the millimetre
LAY={
 'desk':dict(size=(420,262),rule=(-172,-93,172,93),rows=[('נְקַדֵּשׁ אֶת־שִׁמְךָ בָּעוֹלָם',-57,43,210,0),('Ashkenaz',-57,14,0,9.2),('נַקְדִּישָׁךְ וְנַעֲרִיצָךְ',-57,-27,172,0),('Sefard, Edot Mizrach, Chabad',-57,-55,0,9.2)]),
 'port':dict(size=(230,330),rule=(-80,-127,80,127),rows=[('נְקַדֵּשׁ אֶת־שִׁמְךָ בָּעוֹלָם',0,103,134,0),('Ashkenaz',0,89,0,6.2),('נַקְדִּישָׁךְ וְנַעֲרִיצָךְ',0,-97,112,0),('Sefard, Edot Mizrach, Chabad',0,-113.5,0,6.4)])}
# release 9: one opening to a cover, large, on two lines
A2=('נְקַדֵּשׁ אֶת־שִׁמְךָ','בָּעוֹלָם');S2=('נַקְדִּישָׁךְ','וְנַעֲרִיצָךְ')
LAY2={'port':dict(size=(220,260),x=0,at=(72,34),high=17.5,s=((70,28),25)),'desk':dict(size=(420,250),x=-52,at=(9,-37),high=22.5,s=((8,-46),31))}
def make2(f,c,words):
    # both lines at one size of letter: high is the height of a plain letter in millimetres
    L=dict(LAY2[f])
    if c=='s':L['at'],L['high']=L['s']
    w,h=L['size'];im=Image.new('L',(w*Q,h*Q),0);d=ImageDraw.Draw(im);k=dict(direction='rtl',language='he')
    f_=ImageFont.truetype(F,1000);b=f_.getbbox('ם',**k);n=round(1000*L['high']*Q/(b[3]-b[1]));f_=ImageFont.truetype(F,n)
    for s,y in zip(words,L['at']):d.text(((L['x']+w/2)*Q,(h/2-y)*Q),s,font=f_,fill=255,anchor='ms',**k);b=d.textbbox((0,0),s,font=f_,anchor='ms',**k);print(f,c,s,round((b[2]-b[0])/Q),'mm wide')
    im.filter(ImageFilter.GaussianBlur(Q*.10)).save(OUT+f'ked2-{f}-{c}.png',optimize=True)
def make(f):
    L=LAY[f];w,h=L['size'];im=Image.new('L',(w*Q,h*Q),0);d=ImageDraw.Draw(im);X=lambda x:(x+w/2)*Q;Y=lambda y:(h/2-y)*Q
    x0,y0,x1,y1=L['rule']
    for g,t in((0,1.15),(3.4,.55)):d.rounded_rectangle((X(x0+g),Y(y1-g),X(x1-g),Y(y0+g)),radius=(9-g)*Q,outline=255,width=round(t*Q))
    for s,x,y,wide,high in L['rows']:
        k=dict(direction='rtl',language='he') if wide else {}
        f_=ImageFont.truetype(F if wide else FL,1000);b=d.textbbox((0,0),s,font=f_,anchor='ms',**k);n=1000*wide*Q/(b[2]-b[0]) if wide else high*Q/.70
        f_=ImageFont.truetype(F if wide else FL,round(n));d.text((X(x),Y(y)),s,font=f_,fill=255,anchor='mm' if not wide else 'ms',**k)
    im.filter(ImageFilter.GaussianBlur(Q*.10)).save(OUT+f'kedusha-{f}.png',optimize=True)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    if 'two' in sys.argv:
        for f in LAY2:make2(f,'a',A2);make2(f,'s',S2)
    else:
        for f in LAY:make(f)
