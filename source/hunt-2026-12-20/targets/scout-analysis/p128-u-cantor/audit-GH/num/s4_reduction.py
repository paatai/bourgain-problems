"""Lemma R in AUDIT-SPARSE.md, II.5: from Y_i<=Y_{i-1}+f(e_i Y_i)+d_i, Y_i->oo, sum d_i<=1/4, Y_i>=5 to condition (S):
   x_i=e_i Y_i, t_i=min(x_i^2,1)/5, l_i=sum t, D_i=sum d, s_i=2(Y_i-D_i)+l_i;  claim (s_i-s_{i-1})^+ <= f(e_i(s_i-l_i)) and l_i->oo.
   Also without errors: s_i=2Y_i+sum log(1+tanh^2 x_k) gives equality in (S)."""
import numpy as np, math
f = lambda x: x+math.log1p(math.exp(-2*x))-math.log(2)
rng = np.random.default_rng(5)
def test(name, e, Y, i0, n, noise, slack=0.):
    s = 2*Y; lam = D = 0.; worst = -1e9; worst0 = 0.; S0 = 2*Y; L0 = 0.; Z = Y
    for i in range(i0, n+1):
        E = e(i); d = noise*.25*(6/math.pi**2)/(i-i0+1)**2*rng.random(); base = Y+d
        y = base*(1+E)
        for _ in range(8): y -= (y-f(E*y)-base)/(1-E*math.tanh(E*y))
        y = max(base-slack*rng.random()*(y-Y), 5.) if slack else y       # also sequences that are not maximal
        if y-f(E*y) > base*(1+1e-14): y = base
        Y = y; D += d; x = E*Y; lam += min(x*x, 1)/5; new = 2*(Y-D)+lam
        worst = max(worst, (max(new-s, 0)-f(E*(new-lam))-1e-15*new)/max(1e-9, min(x*x, 1))); s = new   # 1e-15*new: rounding
        z = Z*(1+E)
        for _ in range(8): z -= (z-f(E*z)-Z)/(1-E*math.tanh(E*z))
        L0 += math.log1p(math.tanh(E*z)**2); N0 = 2*z+L0; worst0 = max(worst0, abs(N0-S0-f(E*(N0-L0)))/N0); S0 = N0; Z = z
        if Y > 1e14: break
    print(f'  {name:26s} stop i={i}: Y={Y:.3g} lambda={lam:.3g}  max (lhs-rhs)/min(x^2,1) = {worst:.3f} (must be <=0);  no errors: |lhs-rhs|/s <= {worst0:.1e}, lambda={L0:.3g}')
big = {}; l, R, i = 0, 1., 20
while i < 10**5: l += 1; i += 1; big[i] = 2/(l+3); R *= 1-2/(l+3); i += int(math.ceil(1/R))
for noise in (0., 1.):
    print('noise', noise)
    test('1.5/i', lambda i: 1.5/i, 100., 20, 10**5, noise); test('2/(l+3) recounted', lambda i: big.get(i, 1e-12), 100., 20, 10**5, noise)
    test('i^-1/2', lambda i: min(.5, i**-.5), 5., 20, 10**5, noise); test('e=1/2', lambda i: .5, 5., 20, 10**5, noise)
    test('1/i+2/(i log i)', lambda i: 1/i+2/(i*math.log(i+2)), 200., 20, 10**5, noise); test('random/i^.7', lambda i: min(.5, 2*rng.random()/i**.7), 30., 20, 10**5, noise)
    test('1.5/i, not maximal', lambda i: 1.5/i, 1e4, 20, 10**4, noise, .3)
