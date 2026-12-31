# which moments of the open siddur there are. Whole numbers were made first (26 December 2026); between them, wherever the cover, the leaf or the camera goes far from one to the next, stand more (27 December):
# the page's film passes from picture to picture by moving what is in them, and that holds only for short ways.
OS=[2.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5,10.5,11.5,12.5,13.5,14.5,15.5,16.5]+[k+t for k in range(17,24) for t in(.33,.67)]+[24.5,25.5,26.5]
TS=[2.5]+[k+t for k in range(3,8) for t in(.33,.67)]+[8.5,9.5]
CS=[]                                                              # the camera's way on goes to the open machzor since: mach.py
# mach.py: the way to the open machzor, and the machzor back to its place, closer together where it moves quickest (v/tmp/eq.py)
AS=[round(100*i/27,2) for i in range(1,27)]
BS=[0.0, 7.0, 10.25, 12.75, 14.75, 16.75, 18.25, 19.75, 21.25, 22.5, 23.75, 24.75, 26.0, 26.75, 27.5, 28.25, 29.0, 30.0, 30.75, 31.75, 32.75, 33.75, 34.75, 36.0, 37.75, 39.75, 42.0, 44.25, 46.5, 48.25, 50.5, 53.0, 55.25, 57.5, 59.5, 61.5, 63.75, 66.0, 68.75, 72.25, 76.25, 78.25, 80.25, 82.5, 85.0, 88.25, 92.25, 100.0]
nm=lambda a,k:f'{a}{k:g}'
O=sorted(list(range(1,32))+OS);T=sorted(list(range(1,12))+TS);C=sorted(list(range(1,19))+CS)
GLARE=[1,2,3,4,5,6,7,8,9,10]                                       # made again with less of the window's reflection on the cover
if __name__=='__main__':
    import sys
    m=[nm('a',k) for k in AS]+[nm('b',k) for k in BS]
    if sys.argv[1:]==['m']:print(','.join(m[::4]+m[2::4]+m[1::2]));sys.exit()
    a=[nm('o',k) for k in GLARE+OS];b=[nm('t',k) for k in TS];c=[nm('c',k) for k in CS];print({'o':a,'t':b,'c':c}[sys.argv[1]] if len(sys.argv)>1 else a+b+c)
