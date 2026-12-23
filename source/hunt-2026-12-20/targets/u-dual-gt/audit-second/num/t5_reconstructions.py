from math import *
# BLIND-3 (n>=2)
print('L4a',16/sqrt(4*pi),'<=5'); print('L4b',sqrt(2)+16/pi,'<=7')
print('case1',2*sqrt(2)+.5+32,'<36'); print('case2',2.25+24+64/sqrt(2),'<73'); print('L4c',146/(2*pi)+.42,'<25')
print('h partial',3*(2.4+pi**2/4),'<=15'); print('J',3*51+15,'Q',2*16,'C',(3*51+15)*32)
for n in range(2,7):
    d=4**n; m=1/(8*d); print(n,2*d*m<=.25,2**n*6*m<=1,(n-1)*6*m<=.25,5*m<=.5,2*n/(4*n)<1)
# BLIND-3B
print('L3',4*sqrt(2)/sqrt(2*pi),'<3'); print('T',(3*pi+12)/pi+2/pi,'<7.6',.5+.5+((3*pi+12)/pi+2/pi)/2,'<5')
print('K0 for n=1',(32/7)**4); print('F5',7/32,'<1/4'); print('J',5*16+2,'Q',4*2*10,'C',82*80)
import itertools
for n in range(1,5):
    V=list(itertools.product([1,-1,2,-2],repeat=n))
    ok=all(any(sum(a*b for a,b in zip(l,v))==0 for v in V) for l in itertools.product([-1,0,1],repeat=n) if sum(map(abs,l))>=2)
    print('zero coordinate n',n,ok)
