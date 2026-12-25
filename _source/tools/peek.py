# a still with its real screen in place, to look at, not for the site: peek.py <out.png> <still.png>:<exr/st-….json>:<screen> …
import sys;args=sys.argv[1:];sys.argv=['peek','none']
src=open('/tmp/claude-0/s/286183541315/scratchpad/tools/assets2.py').read();exec(src[:src.index("if what=='flame'")])
W=[]
for q in args[1:]:
    p,j,s=q.split(':');W.append(Image.fromarray((np.clip(onto(load(p),screen(s),json.load(open(j))['c'],b=.93),0,1)*255).astype(np.uint8)))
o=Image.new('RGB',(sum(w.width+8 for w in W),max(w.height for w in W)));x=0
for w in W:o.paste(w,(x,0));x+=w.width+8
o.thumbnail((2000,2000));o.save(args[0]);print(o.size)
