# mk.sh <new site folder> : two neutral copies, ab/x and ab/y, which is which drawn by lot and written to ab/key.json only
cd /tmp/claude-0/s/286183541315/scratchpad/ab; rm -rf x y; python3 - "$1" <<'P'
import sys,secrets,json,shutil,re,glob,os
new=sys.argv[1];o=['old','new'];secrets.SystemRandom().shuffle(o);k=dict(zip('xy',o));json.dump(k,open('key.json','w'))
for a,b in k.items():
    shutil.copytree('src/old' if b=='old' else new,a,ignore=shutil.ignore_patterns('docs','_source','.git*','.claude','README.md','marketing'))
    n=0
    for f in glob.glob(a+'/*.html')+glob.glob(a+'/*.js')+glob.glob(a+'/*.css'):
        s=open(f).read();t=re.sub(r'\?v=\d+','?v=0',s);t=re.sub(r"const V = '\d+'","const V = '0'",t);n+=t!=s;open(f,'w').write(t)
    for r,_,F in os.walk(a):
        for f in F:os.utime(os.path.join(r,f),(1,1))
    left=[f for f in glob.glob(a+'/*.*') if re.search(r'v=1\d\d|release \d|v1[12]\d\b',open(f,errors='ignore').read())];print(a,'files neutral',n,'names left in',left)
P
chmod 600 key.json
