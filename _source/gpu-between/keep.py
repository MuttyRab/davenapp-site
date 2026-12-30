#!/usr/bin/env python3
# keep.py <folder> <folder for the masters> : what is finished, kept for good. Every PNG as a lossless WebP (opened again and compared pixel by pixel), its .json, its layers .exr as written, <name>.sum, and manifest.jsonl.
# A file is taken only if it is the one the manifest names (SHA-256). Nothing kept is ever overwritten or removed.
import sys,os,json,hashlib,shutil,numpy as np
from PIL import Image
a,b=sys.argv[1:3];os.makedirs(b,exist_ok=True);sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
def raw(im):x=np.asarray(im);return hashlib.sha256(repr((im.mode,im.size)).encode()+x.tobytes()).hexdigest()
n=[0,0]
for l in open(a+'/manifest.jsonl'):
    j=json.loads(l);f=a+'/lib/'+j['file'];k,e=j['file'].rsplit('.',1);o=f'{b}/{k}'
    if sha(f)!=j['sha256']:sys.exit(f+' is not what the manifest names')
    if e=='png' and not os.path.exists(o+'.webp'):
        im=Image.open(f);im.load();h=raw(im);im.save(o+'.part',format='WEBP',lossless=True,exact=True,quality=100,method=4);w=Image.open(o+'.part');w.load()
        if w.mode!=im.mode:w=w.convert(im.mode)
        if raw(w)!=h:sys.exit(k+': NOT LOSSLESS')
        os.replace(o+'.part',o+'.webp');shutil.copy(f'{a}/lib/{k}.json',o+'.json');open(o+'.sum','w').write(f'{h} {im.mode} {im.size[0]} {im.size[1]}\n');n[0]+=1
    if e=='exr' and not os.path.exists(o+'.exr'):shutil.copy(f,o+'.part');os.replace(o+'.part',o+'.exr');shutil.copy(f'{a}/lib/{k}.json',o+'.json');n[1]+=1
shutil.copy(a+'/manifest.jsonl',b+'/manifest.jsonl');print('kept now:',n[0],'pictures',n[1],'layers; in all',len([x for x in os.listdir(b) if x.endswith('.webp')]),len([x for x in os.listdir(b) if x.endswith('.exr')]))
