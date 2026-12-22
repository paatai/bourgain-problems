# numbers of Sections 4, 5 and Remark 10 of the sharpened version as printed; worst case s = 15 unless a loop over s is needed
from mpmath import mp, mpf, sqrt, exp, log, sinh, cosh, coth, asin, zeta, pi, besselj, e, quad, cos
mp.dps=40
def show(n,v,c,b):
    v=mpf(v); b=mpf(b); ok=v<=b if c=='<=' else v>=b; print('%-62s %-13s %s %-9s %s'%(n,mp.nstr(v,7),c,mp.nstr(b,6),'ok' if ok else 'FAILS')); return ok
allok=True
for s in [mpf(15),mpf(20),mpf(40),mpf(200)]:
    h0=exp(-s*s/16); vp=h0/100; sp=s-vp; g=mpf('1.01')*h0**4; io=-log(1-g); d0=sp*h0**2/2; w=2*g/d0; print('s =',s)
    L=[('h0',h0,'<=','1e-6'),('s h0',s*h0,'<=','1e-4'),('iota/h0^3',io/h0**3,'<=',1),('2 pi - 10.1 s\' h0^2',2*pi-mpf('10.1')*(s+vp)*h0**2,'>=',0)]
    for m in (1,2,3):
        h=m*h0; sg=(h+io/2)/(sp*sinh(h)); L+=[('sigma, h=%d h0'%m,sg,'<=','0.07'),('1.01 d0/(2 s\' sinh h) / (d0/(s\' h))',mpf('1.01')*h/(2*sinh(h)),'<=','0.51'),
          ('change of theta / d0',mpf('0.52')/(sp*h)*(mpf('1.03')*d0/h+mpf('1.01')*io/h+h*h),'<=','0.3'),('|1-(h+iota/2)coth h| / h^2',abs(1-(h+io/2)*coth(h))/h**2,'<=',1),
          ('Phi\'/(s\' h)',(2*sp*sinh(h)*sqrt(1-sg**2)+2*(1-sp*sg*cosh(h))**2/(sp*sinh(h)*sqrt(1-sg**2)))/(sp*h),'<=','2.01'),
          ('Phi\'/(s\' h) lower',(2*sp*sinh(h)*sqrt(1-sg**2))/(sp*h),'>=','1.99'),
          ('|Im zeta|',(s+vp)*sinh(h),'<=','0.01'),('norm e_K, l_K',sqrt(1+exp(2*h)),'<=','1.5'),('(e^{2h-iota}-1)/h',mp.expm1(2*h-io)/h,'>=',1),
          ('eta_K / h0',(mpf('1.5')*w/h+mpf('1.1')*g/(h*d0))/h0,'<=',1),('r\' / omega',(g/(mpf('0.99')*d0))*(mpf('1.02')+(mpf('1.6')*w+mpf('1.1')*g+mpf('1.6')*vp)/h)/w,'<=',1),
          ('|mu_K| h0',mpf('0.99')*d0*h/g*h0,'>=',1),('error in Lemma 9 / h0',(vp+2*h+io+mpf('1.1')*h0)/h0,'<=',9)]
    L+=[('d0/h0^2',d0/h0**2,'>=',7),('g/d0/h0^2',g/d0/h0**2,'<=','0.15'),('K bound * sqrt s',mpf('1.48')*sqrt(s/sp),'<=','1.481'),('K bound',mpf('1.481')/sqrt(s),'<=','0.4'),
        ('m(1): s\' sinh1+1+log2 vs 1.2 s\'+2',sp*sinh(1)+1+log(2)+io-mpf('1.2')*sp-2,'<=',0),('log bound tau=1: 2log(e+1/e)+s\' sinh1 vs 1.2 s\'+3',2*log(e+1/e)+sp*sinh(1)+3*vp-mpf('1.2')*sp-3,'<=',0)]
    K=mpf('1.481')/sqrt(s); worst=max((K+13*h0+h*(mpf('1.2')*sp+3))/(1-h)-K for h in (h0,2*h0,3*h0))
    L+=[('lower bound: remainder/(h0(4s+26))',worst/(h0*(4*s+26)),'<=',1),('h0(4s+26) sqrt s',h0*(4*s+26)*sqrt(s),'<=','0.01'),('total * sqrt s',mpf('1.481')+h0*(4*s+26)*sqrt(s),'<=','1.5')]
    for t in L: allok&=show(*t)
allok&=show('zeta(3/2)/sqrt(pi) (1-14.9^-2)^(-1/2)',zeta(mpf(3)/2)/sqrt(pi)/sqrt(1-1/mpf('14.9')**2),'<=','1.48')
allok&=show('6*2^(5/2)',6*mpf(2)**mpf('2.5'),'<=',34); allok&=show('1-34*30^(-5/2)',1-34*mpf(30)**mpf('-2.5'),'>=','0.99'); allok&=show('0.99*17/16',mpf('0.99')*17/16,'>=',1)
# Bessel sum and Remark 10
for S in ('14.9','20','33.3'):
    S=mpf(S); K=sum(abs(besselj(2*k,2*k*S))/k for k in range(1,400)); tail=2*sum(1/(sqrt(pi*k*S)*k) for k in range(400,401))*400
    allok&=show('K(%s) sqrt S (400 terms + tail bound)'%mp.nstr(S,4),(K+2/sqrt(pi*S*399))*sqrt(S)/sqrt(1-1/S**2),'<=','1.48')
print('ALL OK' if allok else 'SOMETHING FAILS')
