import re,glob,sys
R='/home/user/davenapp-site/'
html={f:open(f).read() for f in glob.glob(R+'*.html')}
W={'is-stuck','is-on','is-off','glide','js','is-next','is-live','is-paused','veil','is-sent','is-active','is-today'}
def names(fs): return set(w for f in fs for m in re.findall(r'class="([^"]*)"',html[f]) for w in m.split())
def clean(s,used,drop=()):
    def rule(m):
        sel,b=m.group(1),m.group(2);lead=re.match(r'\s*(/\*.*?\*/\s*)*',sel,re.S).group(0);core=sel[len(lead):].strip()
        if not core or core.startswith(('@font','@page','@property')):return m.group(0)
        if core.startswith('@'):return lead if not b.strip() else m.group(0)
        parts=re.split(r',\s*(?![^()]*\))',core);keep=[]
        for q in parts:
            c=re.findall(r'\.([a-z][\w-]*)',re.sub(r':not\([^)]*\)','',q))
            if all(x in used or x in W for x in c) and not any(d in q for d in drop):keep.append(q)
        if len(keep)==len(parts):return m.group(0)
        return lead+', '.join(keep)+' {'+b+'}' if keep else lead.rstrip(' \t')
    for _ in range(3):s=re.sub(r'((?:/\*.*?\*/|[^{}/]|/(?!\*))+)\{([^{}]*)\}',rule,s,flags=re.S)
    kf=set(re.findall(r'@keyframes (\w+)',s))
    for k in kf:
        if not re.search(r'animation[^;]*\b'+k+r'\b',s):s=re.sub(r'\s*@keyframes '+k+r' \{(?:[^{}]*\{[^{}]*\})*[^{}]*\}','',s)
    s=re.sub(r'(/\*[^*]*\*/\s*)+(?=/\*)','',s);return re.sub(r'\n[ \t]*\n(\s*\n)*','\n\n',s)
home=[R+'index.html'];rest=[f for f in html if f not in home]
s=open(R+'scenes.css').read();u=names(html);t=clean(s,u,('.set','data-lit','data-tall'))
t=re.sub(r'^@\w+ [^{}]*\{\s*\}\n','',t,flags=re.M);open(R+'scenes.css','w').write(t);print(len(s),len(t),t.count('{')-t.count('}'))
s=open(R+'styles.css').read();js=open(R+'site.js').read()+open(R+'luach.js').read();W|=set(re.findall(r'[a-z][\w-]*',js));t=clean(s,u);open(R+'styles.css','w').write(t);print(len(s),len(t),t.count('{')-t.count('}'))
