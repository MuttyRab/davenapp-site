# pack.py : two evaluators, opposite order, neutral names. Which is which is in key.json only.
import os,json,shutil,secrets
A='/tmp/claude-0/s/286183541315/scratchpad/ab/';o=['x','y'];secrets.SystemRandom().shuffle(o);K={}
for who,pair in(('p',o),('q',o[::-1])):
    d=A+'eval-'+who;os.makedirs(d+'/own',exist_ok=True)
    for n,s in zip(('one','two'),pair):
        for v in('phone','desktop','small'):shutil.copyfile(A+f'rec/{s}-{v}.mp4',d+f'/{n}-{v}.mp4');os.utime(d+f'/{n}-{v}.mp4',(1,1))
    open(d+'/BRIEF.md','w').write(open(A+'BRIEF.in').read().replace('@DIR@',d));K[who]=dict(zip(('one','two'),pair))
json.dump(K,open(A+'order.json','w'));os.chmod(A+'order.json',0o600);print('packed')
