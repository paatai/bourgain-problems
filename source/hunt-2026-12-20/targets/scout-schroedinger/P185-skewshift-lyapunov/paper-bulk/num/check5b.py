# constants of the fallback proof (Theorem D'), mpmath interval arithmetic
from mpmath import iv, mpf, mp
iv.dps=30
I=iv.mpf
def ok(name,cond): print(('ok  ' if cond else 'FAIL'),name)
s33=iv.sqrt(33); u=1/s33; hm=I('2.7')*u
ok('h max',hm.b<=I('0.4701').a)
ok('2.7^2-1>2pi',(I('2.7')**2-1).a>(2*iv.pi).b)
ok('0.42',(iv.exp(-I('0.9402')-I('1e-100'))*(2*iv.cosh(1) if hasattr(iv,'cosh') else (iv.exp(1)+iv.exp(-1))-0)-0).a>0)
ch=lambda x:(iv.exp(x)+iv.exp(-x))/2
sh=lambda x:(iv.exp(x)-iv.exp(-x))/2
v=iv.exp(-I('0.9402')-I('1e-100'))*(2*ch(I(1))-2); print(v); ok('|f|^2>=0.42',v.a>=I('0.42').b)
v=-iv.log(1-iv.exp(-1))*iv.exp(1); print(v); ok('1.247<=1.25',v.b<=1.247)
import mpmath
mp.dps=40
U=1/mpmath.sqrt(33); ds=mpmath.asin((mpf(1)/2+U+mpf(10)**-100)*U)
r=mpmath.cosh(2.7*U)*(ds/U)**2+2*ds; print('r',r); ok('r<0.7432',r<mpf('0.7432'))
print('sin',mpmath.sin(mpf('0.7432'))); ok('sin<=.6768',mpmath.sin(mpf('0.7432'))<mpf('0.6768'))
v=mpmath.exp(-mpf('0.9403'))*(2-mpf('1.3536')); print(v); ok('>=0.252',v>mpf('0.252'))
for a,b,c in ((0,.5,.28),(.5,.75,.16),(.75,1,.06)):
    v=mpmath.log(2*mpmath.cosh(a)-mpf('1.3536'))/2-mpf(b)/2+mpf(5)/4*mpmath.exp(-b); print(a,b,v); ok('g',v>=c)
v=2/(mpmath.sqrt(3)*mpmath.pi)+mpf(2)/3*mpmath.e*mpmath.sqrt(33)*mpmath.exp(-mpmath.sqrt(33)); print(v); ok('<=.401',v<mpf('.401')); ok('5/4*.401<=.502',mpf('1.25')*mpf('.401')<=mpf('.502'))
ok('sinh h*1.01<=.5',1.01*mpmath.sinh(mpf('.4701'))<=.5)
ok('norm 1.9',mpmath.sqrt(1+mpmath.exp(mpf('.9402')))<=1.89)
ok('v2',mpmath.exp(mpf('.4701'))<=1.61)
for s in (35,36,40,60,100,1000):
    s=mpf(s); g=mpmath.exp(mpf('.01')-s*s/4); om=mpmath.exp(-s*s/8); h=1/mpmath.sqrt(mpf('1.01')*s)
    ok('small s=%s'%s, om<=mpf(10)**-60*h and g*mpmath.exp(s/2)<=mpf(10)**-55*om*h and 1.9*om/h+3.4*g*mpmath.exp(s/2)/h<=mpf(10)**-55)
    ok('r prime', (1.01*mpmath.exp(s/2)+1/(50*h))/mpf('.49')<=3*mpmath.exp(s/2))
v=4/mpmath.pi*33*mpmath.sinh(2.7*U)*(mpmath.cosh(2.7*U)-1); print(v); ok('<=2.305',v<=mpf('2.305'))
v=mpf('.4701')-mpmath.log(mpmath.cosh(mpf('.9402'))); print(v); ok('>0',v>0)
ok('1.004/sqrt33',mpf('1.004')/mpmath.sqrt(33)<=mpf('.175'))
v=mpf('.01')+mpf('2.305')+2*mpmath.log(2)+mpf('.175')+mpf(10)**-40; print(v); ok('<=3.88',v<=mpf('3.88'))
ok('1.4',mpf('.01')+2*mpmath.log(2)<1.4); ok('62.1',mpf('3.88')*16<=62.1); ok('22.4',mpf('1.4')*16<=mpf('22.4'))
ok('.98',1-mpf(63)/4900>=.98); ok('1/17',mpf('.98')/16>=mpf(1)/17)
# monotonicity in u of the two expressions
f1=lambda x: mpmath.cosh(2.7*x)*(mpmath.asin((.5+x)*x)/x)**2+2*mpmath.asin((.5+x)*x)
f2=lambda x: mpmath.sinh(2.7*x)*(mpmath.cosh(2.7*x)-1)/x**2
xs=[U*k/200 for k in range(1,201)]
ok('mono1',all(f1(a)<f1(b) for a,b in zip(xs,xs[1:]))); ok('mono2',all(f2(a)<f2(b) for a,b in zip(xs,xs[1:])))
