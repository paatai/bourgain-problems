"""Auditor A: S2(+-)(N)/N and S2(++)(N)/N for N = 4, 8, ..., q: is there a hidden log N?  (sup over all x, beta, beta' by FFT)"""
import sys, time, math
src = open("partA_sup.py").read(); exec(src[:src.index("fam = {")])
for name, a in {"golden 2584/4181": [1] * 18, "[0;1,2,3,1,2,1,3,2,1,2,1]": [1, 2, 3, 1, 2, 1, 3, 2, 1, 2, 1], "M=1: [0;25,16,9,1]": [25, 16, 9, 1], "1/4001 (not in class)": [4001]}.items():
    x = val(a); q = x.denominator; al = x + Fr(1, 64) / q**2; f = np.exp(2j * np.pi * ph(al, q + 1)).astype(np.complex64); fc = np.conj(f); Ns = [n for n in (4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096) if n <= q] + [q]
    print("%s = %s, q=%d, M=%.2f" % (name, x, q, Mof(a)))
    for n in Ns:
        s1, m, p = S1(f, n) / math.sqrt(n), S2(f, fc, n) / n, S2(f, f, n) / n; L = 1 + math.log(q / n)
        print("   N=%5d: S1/sqrt N %6.2f   S2(+-)/N %7.2f   S2(++)/N %7.2f   | divided by Lam, Lam^2, Lam^2: %.3f %.3f %.3f" % (n, s1, m, p, s1 / L, m / L**2, p / L**2)); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
