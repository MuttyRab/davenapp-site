# the iPhone guide's still life: the morning goes over the seforim and the phone wakes to Shacharis
import sys;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
import numpy as np,cv2,json,functools
from grade import *
N=49
@functools.lru_cache(2)
def F(f):return exr(S+f'lean/{f}-fill.exr')
@functools.lru_cache(4)
def R(f,i):return exr(S+f'lean/{f}-{i:02d}.exr')
SUNC=[(0,(1.10,.52,.20)),(.35,(1.25,.74,.38)),(.75,(1.28,.92,.62)),(1,(1.26,.98,.72))];SKYC=[(0,(.42,.50,.85)),(.4,(.70,.72,.85)),(1,(1.05,1.0,.95))]
def base(f,i):
    u=i/(N-1);x=F(f)*lerp(SKYC,u)*(.55+.45*u)+R(f,i)*lerp(SUNC,u)*(.72+.28*u);return np.clip(film(bloom(x)*1.0),0,1)
