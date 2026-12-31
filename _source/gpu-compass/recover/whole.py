#!/usr/bin/env python3
# whole.py <copied folder> <ALL.sha256> <out>: is every one of the 194 originals here, byte for byte as the card wrote it down when it made them? Only reads. Writes folder.txt and missing.txt to <out>. Nothing but Python itself is needed.
import sys,os,hashlib,collections
root,man,out=sys.argv[1:4];want=dict(reversed(l.split()) for l in open(man));c=collections.Counter(d for d,_,fs in os.walk(root) for f in fs if f in want)
D=max(c,key=c.get) if c else root      # also right when the folder was copied into itself (png/png)
gone=[n for n in want if not os.path.exists(f'{D}/{n}')];other=[n for n in want if n not in gone and hashlib.sha256(open(f'{D}/{n}','rb').read()).hexdigest()!=want[n]]
open(out+'/folder.txt','w').write(os.path.abspath(D));open(out+'/missing.txt','w').write(''.join(f'{n} not here\n' for n in gone)+''.join(f'{n} other bytes\n' for n in other))
print(f'{len(want)-len(gone)-len(other)} of {len(want)} originals are here, byte for byte as the card listed them')
if gone:print('MISSING',len(gone),*gone)
if other:print('OTHER BYTES',len(other),*other)
sys.exit(bool(gone or other))
