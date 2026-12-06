"""AUDITOR1 independent checks of CONSTRUCTOR Prop. 4.1 / Cor. 4.2 (NUMERICAL evidence only).

F_a(z) = (i/pi) (1+z)/(1-z) log kappa_a(z),  kappa_a(z) = (z - e^{ia})/(1 - e^{ia} z),  Im log in (-pi, 0) on D.
Claimed: F_a* = h_a + i k_a with
   h_a(t) = -(1/pi) cot(t/2) log|sin((t-a)/2)/sin((t+a)/2)| >= 0,   k_a(t) = cot(t/2) 1_{a<|t|<=pi},
   int h_a dt = 2(pi - a).
Checks (all independent of the constructor's code):
 1. F_a(r e^{it}) at r = 1 - 1e-14 (mpmath, 40 digits, principal log; kappa lies in the open lower half plane so the
    principal branch is the required one) versus the closed forms, at 400 random t.
 2. The pairing identity that Lemma 1 actually uses, tested on psi = Re(z^m) = cos(mt) (chi = -D_tau Re z^m ... see
    below):  int h cos(mt) dt = int k sin(mt) dt  for m = 1..6, for F_a and for F_{g,b} = F_g - F_b.
    (For u = Re(z^m)/m: psi = D_n u = cos(mt), chi = -D_tau u = sin(mt); Lemma 2.3 gives int h psi = int k chi.)
 3. int h_a = 2(pi - a) and min h_a >= 0 on a fine grid including points near the singularities.
 4. ||h_{g,b}||_1 for the parameter ranges used in Thms A, B, D (b = r in {1, pi/40, pi/400}, g = b 2^{-J}) versus 4 pi.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40
rng = np.random.default_rng(12345)


def F(z, a):
    w = mp.expj(a)
    kap = (z - w) / (1 - w * z)
    return (1j / mp.pi) * (1 + z) / (1 - z) * mp.log(kap)


def h1(t, a):
    return -(1 / mp.pi) * mp.cot(t / 2) * mp.log(abs(mp.sin((t - a) / 2) / mp.sin((t + a) / 2)))


def k1(t, a):
    return mp.cot(t / 2) if abs(t) > a else mp.mpf(0)


print("1. boundary values: F_a(r e^{it}), r = 1 - 1e-14, versus closed forms (400 random t per a)")
for a in [mp.mpf('1e-4'), mp.mpf('0.05'), mp.mpf('0.5'), mp.mpf(1), mp.mpf('2.9')]:
    er, ei = 0, 0
    for t in rng.uniform(-np.pi, np.pi, 400):
        t = mp.mpf(t)
        if min(abs(abs(t) - a), abs(t)) < mp.mpf('1e-6'):
            continue
        val = F((1 - mp.mpf('1e-14')) * mp.expj(t), a)
        er = max(er, abs(val.real - h1(t, a)) / (1 + abs(h1(t, a))))
        ei = max(ei, abs(val.imag - k1(t, a)) / (1 + abs(k1(t, a))))
    print(f"   a={mp.nstr(a,4):>6}: max rel err Re {mp.nstr(er,3)}, Im {mp.nstr(ei,3)};  F_a(0) = {mp.nstr(F(mp.mpc(0),a),15)}  (pi-a)/pi = {mp.nstr((mp.pi-a)/mp.pi,15)}")


def quad_pieces(f, sing, lo=-mp.pi, hi=mp.pi):
    pts = sorted(set([lo, hi] + [s for s in sing if lo < s < hi]))
    return mp.quad(f, pts)


print("\n2. pairing identity int h cos(mt) = int k sin(mt), m = 1..6")
mp.mp.dps = 25
for (g, b) in [(mp.mpf('0.3'), mp.pi), (mp.mpf('0.01'), mp.mpf(1)), (mp.mpf(1) / 1024, mp.mpf(1)), (mp.pi / 40 / 64, mp.pi / 40)]:
    if b == mp.pi:
        h = lambda t: h1(t, g)
    else:
        h = lambda t: h1(t, g) - h1(t, b)
    k = lambda t: (mp.cot(t / 2) if g < abs(t) <= b else 0)
    sing = [-b, -g, 0, g, b, -2 * g, 2 * g, -g / 2, g / 2]
    worst = 0
    for m in range(1, 7):
        L = 2 * quad_pieces(lambda t: h(t) * mp.cos(m * t), [s for s in sing if s >= 0], 0, mp.pi)
        R = 2 * mp.quad(lambda t: mp.cot(t / 2) * mp.sin(m * t), [g, b])
        worst = max(worst, abs(L - R))
    print(f"   (g,b)=({mp.nstr(g,4)},{mp.nstr(b,4)}): max_m |int h cos - int k sin| = {mp.nstr(worst,3)}   (e.g. m=1: {mp.nstr(R,12)})")

print("\n3. mass and positivity of h_a")
for a in [1e-6, 1e-3, 0.2, 1.0, 3.0]:
    am = mp.mpf(a)
    val = 2 * quad_pieces(lambda t: h1(t, am), [am / 2, am, 2 * am, (am + mp.pi) / 2], 0, mp.pi)
    tt = np.concatenate([np.linspace(1e-9, np.pi, 400001), a * (1 + np.logspace(-12, -1, 2000)), a * (1 - np.logspace(-12, -1, 2000))])
    tt = tt[(tt > 0) & (tt <= np.pi)]
    hv = -(1 / np.pi) / np.tan(tt / 2) * np.log(np.abs(np.sin((tt - a) / 2) / np.sin((tt + a) / 2)))
    print(f"   a={a:8.1e}: int h_a = {mp.nstr(val,15)}  2(pi-a) = {mp.nstr(2*(mp.pi-am),15)};  min h_a on grid (t>0) = {hv.min():.3e}")

print("\n4. ||h_{g,b}||_1 for the parameters of Thms A, B, D, versus 4 pi = 12.566")
for b in [mp.mpf(1), mp.pi / 40, mp.pi / 400]:
    for J in [1, 5, 20, 60]:
        g = b / mp.mpf(2) ** J
        f = lambda t: abs(h1(t, g) - h1(t, b))
        pts = [0, g / 2, g, 2 * g, b / 2, b, 2 * b, mp.pi]
        pts = sorted(set([p for p in pts if p <= mp.pi]))
        val = 2 * mp.quad(f, pts)
        print(f"   b={mp.nstr(b,6):>9} J={J:3d}: ||h||_1 = {mp.nstr(val,8)}")
