# one winter day through the window, in 37 steps: name, sun height, degrees right of the middle of the window, step
import numpy as np
_K=[('night',-19,-50),('dawn',-9,-38),('d2',-5,-32),('d3',-2,-28),('netz',.9,-24),('m1',4.5,-19),('m2',9,-13),('morning',14,-9),('n1',19,-4),('day',24,3),('a1',21,8),('a2',16,13),('late',10.5,17),('l1',6,20),('l2',2.8,23),('shkiah',.4,25),('s1',-2,28),('s2',-4.5,32),('dusk',-7,38)]
_L=[.42,.40,.36,.30,.18,.10,.06,.05,.04,.04,.04,.05,.07,.12,.22,.34,.44,.50,.55];_X=[.055,.16,.24,.36,.60,.66,.68,.70,.72,.72,.72,.70,.68,.66,.62,.56,.40,.26,.17];_E=[.7*e for e in [.9,.9,1.1,1.2,1.3,1.3,1.3,1.3,1.3,1.3,1.3,1.3,1.3,1.4,1.5,1.6,1.6,1.4,1.2]]
def _mid(v):
    o=[]
    for i,a in enumerate(v):
        o.append(a)
        if i<len(v)-1:o.append((a+v[i+1])/2)
    return o
EL,AZ,LIT,KEY,EMS=map(_mid,([k[1] for k in _K],[k[2] for k in _K],_L,_X,_E))
T=[(_K[i//2][0] if i%2==0 else _K[i//2][0]+'+',EL[i],AZ[i],i) for i in range(37)]
