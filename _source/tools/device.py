# turn a real app capture into a full device screen: 62pt status area in the page's own top colour, plus clock
from PIL import Image,ImageDraw,ImageFont
import sys,glob
S='/tmp/claude-0/s/286183541315/scratchpad/'
def make(name,time,out,full=False,battery=.8):
    i=Image.open(S+f'cap/{name}.png').convert('RGB');W,H=1206,2622
    if full:c=i.copy()
    else:
        c=Image.new('RGB',(W,H),i.getpixel((600,1)));c.paste(i.crop((0,0,1,1)).resize((W,186)),(0,0));c.paste(i.crop((0,0,W,H-186)),(0,186))
    px=c.getpixel((100,60));fg=(24,24,22) if sum(px)>380 else (246,240,228);d=ImageDraw.Draw(c)
    f=ImageFont.truetype(S+'inter.ttf',51)
    try:f.set_variation_by_axes([32,620])
    except Exception:
        try:f.set_variation_by_axes([620])
        except Exception:pass
    d.text((195,100),time,font=f,fill=fg,anchor='mm')
    # signal, battery
    x=905
    for k in range(4):d.rounded_rectangle((x+k*15,113-(12+k*7)+3,x+k*15+9,116),3,fill=fg)
    from math import radians
    cx,cy=1003,114
    for r,wd in((35,8),(22,8)):d.arc((cx-r,cy-r,cx+r,cy+r),225,315,fill=fg,width=wd)
    d.pieslice((cx-10,cy-10,cx+10,cy+10),225,315,fill=fg)
    mix=tuple(int(a*.45+b*.55) for a,b in zip(fg,px));d.rounded_rectangle((1046,82,1118,117),11,outline=mix,width=3);d.rounded_rectangle((1121,93,1125,106),2,fill=mix);d.rounded_rectangle((1051,87,1051+int(62*battery),112),7,fill=fg)
    if full:d.rounded_rectangle((W//2-210,H-39,W//2+210,H-24),8,fill=fg)
    c.save(out);return c
if __name__=='__main__':
    for n,t in {'fri-am':'8:02','fri-pm':'1:40','fri-late':'4:04','fri-gate':'4:20','tue':'8:02','chan':'8:02','purim':'8:02','omer':'8:40','pesach':'8:02','teshuva':'8:02','av':'8:02','hoshana':'8:02'}.items():make('d-'+n,t,S+f'cap3/{n}.png',n=='fri-gate')

    for n,t,o in(('r-modeh','8:05','reader'),('z-list','8:50','zlist'),('z-list-dark','8:50','zlist-dark'),('t-cal','8:50','cal'),('t-tehillim','8:06','tehillim'),('e-bi','8:06','flat')):make(n,t,S+f'cap3/{o}.png')
    for n in('purim','av0','chan'):make('n-'+n,'8:02',S+f"cap3/{n.replace('0','')}-page.png")
    for n in('ka','ks'):make('n-'+n,'8:10',S+f'cap3/kedusha-{n[1]}.png')
