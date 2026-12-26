# the wordings and the gilt rule that are pressed into the leather, as one height picture (white is the bottom of the cut)
import os,sys;from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../frank500.ttf';FL=H+'/../frank-latin.ttf';OUT=os.environ.get('DAVEN_STONE',H+'/../stone/')
Q=12  # dots to the millimetre
LAY={
 'desk':dict(size=(420,262),rule=(-172,-93,172,93),rows=[('נְקַדֵּשׁ אֶת־שִׁמְךָ בָּעוֹלָם',-57,43,210,0),('Ashkenaz',-57,14,0,9.2),('נַקְדִּישָׁךְ וְנַעֲרִיצָךְ',-57,-27,172,0),('Sefard, Edot Mizrach, Chabad',-57,-55,0,9.2)]),
 'port':dict(size=(230,330),rule=(-80,-127,80,127),rows=[('נְקַדֵּשׁ אֶת־שִׁמְךָ בָּעוֹלָם',0,103,134,0),('Ashkenaz',0,89,0,6.2),('נַקְדִּישָׁךְ וְנַעֲרִיצָךְ',0,-97,112,0),('Sefard, Edot Mizrach, Chabad',0,-113.5,0,6.4)])}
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
    for f in LAY:make(f)
