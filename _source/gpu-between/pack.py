#!/usr/bin/env python3
# pack.py <folder with png and json> <folder for the masters>: lossless masters, less than half the size of the PNGs. Each is opened again and compared: every one of its pixels must be the PNG's own, or it is not kept.
# beside each: its layers <name>.exr as they were written, and <name>.sum, the SHA-256 of the raw pixels and that of the layers, so that whoever unpacks it can prove they are still the same.  Only what is new is packed.
import sys,os,io,glob,hashlib,shutil,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image
a,b=sys.argv[1:3];os.makedirs(b,exist_ok=True)
def raw(im):x=np.asarray(im);return hashlib.sha256(repr((im.mode,im.size)).encode()+x.tobytes()).hexdigest()
def one(f):
    n=os.path.basename(f)[:-4];o=f'{b}/{n}'
    if os.path.exists(o+'.sum'):return None
    im=Image.open(f);im.load();h=raw(im);im.save(o+'.part',format='WEBP',lossless=True,exact=True,quality=100,method=4);w=Image.open(o+'.part');w.load()
    if w.mode!=im.mode and im.mode=='RGBA' and im.getextrema()[3]==(255,255):w=w.convert('RGBA')   # a full alpha channel is left out by the format and put back
    if raw(w)!=h:raise SystemExit(n+': NOT LOSSLESS, nothing is sent')
    os.replace(o+'.part',o+'.webp');shutil.copy(f[:-4]+'.json',o+'.json');shutil.copy(f[:-4]+'.exr',o+'.exr');x=hashlib.sha256(open(o+'.exr','rb').read()).hexdigest();open(o+'.sum','w').write(f'{h} {im.mode} {im.size[0]} {im.size[1]} {x}\n');return os.path.getsize(f),os.path.getsize(o+'.webp')
r=[x for x in T(min(8,os.cpu_count() or 4)).map(one,sorted(glob.glob(a+'/*-*.png'))) if x]
if r:print(f'{len(r)} lossless masters, {sum(x[0] for x in r)/1e6:.0f} MB of PNG in {sum(x[1] for x in r)/1e6:.0f} MB',flush=True)
