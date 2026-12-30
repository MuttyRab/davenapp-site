# release 4, first part: everything finished, with Kedusha and the last scene exactly as they are live. interim.py <out folder>
import subprocess,sys,os,re,shutil
R='/home/user/davenapp-site/';O=os.path.abspath(sys.argv[1])+'/'
live=lambda f:subprocess.run(['git','-C',R,'show','origin/main:'+f],capture_output=True,text=True,check=True).stdout
if os.path.exists(O):shutil.rmtree(O)
shutil.copytree(R,O,ignore=shutil.ignore_patterns('.git','_source'))
def put(f,s):open(O+f,'w').write(s)
def swap(s,l,pat):
    a,b=re.findall(pat,s,re.S),re.findall(pat,l,re.S);assert len(a)==len(b)==1,(pat,len(a),len(b));return s.replace(a[0],b[0])
h,lh=open(O+'index.html').read(),live('index.html')
for c in('act--gold','act--last'):h=swap(h,lh,r'<section class="act '+c+r'".*?</section>')
put('index.html',h)
j=swap(open(O+'film.js').read(),live('film.js'),r"  // ---- Kedusha\..*?\n  \}\)\(\);\n");put('film.js',j)
s,l=open(O+'film.css').read(),live('film.css')
a=re.search(r'\.act--gold \{ display: block.*?white-space: nowrap; \}\n',s,re.S);b=re.search(r'\.act--gold \{ min-height: clamp.*?white-space: nowrap; \}\n',l,re.S);s=s.replace(a[0],b[0])
a=re.search(r'  \.act--gold \.act__see \{ aspect-ratio: 800 / 1000; max-height.*?var\(--night\)\); \}\n',s,re.S);b=re.search(r'  \.act--gold \.act__see \{ aspect-ratio: 800 / 1000; margin-top.*?var\(--night\)\); \}\n',l,re.S);assert '.shul ' in a[0];s=s.replace(a[0],b[0])
k='.act--last .shot { position: absolute; inset: 0; }\n';i=l.index(k);after=l[i+len(k):].split('\n')[0];assert s.count(after+'\n')==1,after;s=s.replace(after+'\n',k+after+'\n')
p='@media print { .both { position: static; width: auto; height: auto; clip-path: none; white-space: normal; } ';assert p in s;s=s.replace(p,[x for x in l.split('\n') if x.startswith('@media print')][0].split('.act__see')[0])
put('film.css',s)
