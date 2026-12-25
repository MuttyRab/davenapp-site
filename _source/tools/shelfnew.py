# the parts of film.js that belong to the new Premium film for phones: "off" puts the live ones back, "on" brings the new ones in (with the 101-picture film only)
import sys;p='/home/user/davenapp-site/film.js';s=open(p).read()
P=[("(tall.matches ? stands : lies)(u); head.classList.toggle('is-on', u > (tall.matches ? 0.27 : 0.37));","lies(u); head.classList.toggle('is-on', u > 0.37);"),
("const slim = pacer([[0, 0], [0.16, 0.14], [0.28, 0.33], [0.84, 0.8], [0.93, 0.96], [1, 1]]);","const slim = pacer([[0, 0], [0.16, 0.12], [0.32, 0.42], [1, 1]]);"),
("tell: (u) => { lift(u); if (own()","tell: (u) => { if (own()")]
S='/tmp/claude-0/s/286183541315/scratchpad/hold18/film.js';f=open(S).read();a=f.index("    const stands = cues(tags");b=f.index("\n",a)+1;P.append((f[a:b],""));a=f.index("    // on a phone the picture rises as the iPhone comes in");b=f.index("    run(stage, { watch: root",a);P.append((f[a:b],""))
off=sys.argv[1]=='off'
ANCH=["    // on a wide screen the shelf stays, and three sayings","    run(stage, { watch: root"]
for new,old in P[:3]:
    x,y=(new,old) if off else (old,new);assert s.count(x)==1,(s.count(x),x[:60]);s=s.replace(x,y)
for (new,_),an in zip(P[3:],ANCH):
    if off:assert s.count(new)==1;s=s.replace(new,"")
    else:assert s.count(an)==1 and new not in s;s=s.replace(an,new+an)
open(p,'w').write(s);print(sys.argv[1])
