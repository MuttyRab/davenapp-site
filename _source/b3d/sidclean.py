# the siddur's front board, flat on, in even light. sidclean.py <spp>
import re;S='/tmp/claude-0/s/286183541315/scratchpad/';s=open(S+'b3d/tome.py').read()
s=s.replace("B=[(","B=[('סידור',50,236,'green'),(",1).replace("C={","C={'green':('#0c3320','#082217'),",1).replace("D_=round(h*.56)","D_=162").replace("tome/{k}-{face}.png","tome/sid-clean.png")
import sys;sys.argv=['x',sys.argv[1],'0'];s=s.replace("for face in('spine','board')","for face in('board',)");exec(compile(s,'t','exec'))
