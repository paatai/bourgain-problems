"""Auditor A, Part A: suprema over ALL x, beta, beta', starting points (by zero-padded FFT) of
   S1(N) = |sum_{n<N} e(n(n-1)/2 alpha + xi n)|,
   S2(N) = |sum_{m<n<N} e(sg n(n-1)/2 alpha + xi n + sg' m(m-1)/2 alpha + xi' m)|, (sg,sg') = (1,-1), (1,1),
   compared with sqrt(N) Lambda(N) and N Lambda(N)^2.  (A shift of the interval only changes xi, xi'.)"""
import numpy as np, math, sys, time
from fractions import Fraction as Fr
t0 = time.time()
def cf(p, q):
    a = []
    while q: a.append(p // q); p, q = q, p % q
    return a[1:]
def val(a):
    x = Fr(0)
    for c in reversed(a): x = 1 / (c + x)
    return x
def Mof(a): k = len(a); return max(a[k - 1 - j] / (1 + j)**2 for j in range(k))
def ph(al, N):                                    # exact phases n(n-1)/2 alpha mod 1, alpha a Fraction
    return np.array([float((Fr(n * (n - 1) // 2) * al) % 1) for n in range(N)])
def S1(f, N, pad=8):
    K = 1 << math.ceil(math.log2(pad * N)); return np.abs(np.fft.fft(f[:N], K)).max()
def S2(f, g, N, pad=2):
    K = 1 << math.ceil(math.log2(pad * N)); M = np.zeros((K, K), np.complex64)
    for n in range(1, N): M[n, :n] = f[n] * g[:n]
    return np.abs(np.fft.fft2(M)).max()
fam = {"golden 610/987": [1] * 15, "M=1: [0;9,4,1,..] ": [16, 9, 4, 1], "M=3: [0;27,12,3]": [27, 12, 3], "M=2: [0;18,8,2]": [18, 8, 2], "M=1, two scales [0;1,25,1,1,4,1]": [1, 25, 1, 1, 4, 1], "sqrt2-1: 408/985": [2] * 8, "NOT in class: 1/987": [987], "NOT: [0;2,300,1]": [2, 300, 1]}
for name, a in fam.items():
    x = val(a); q = x.denominator; M = Mof(a)
    for eta in (Fr(1, 64), Fr(0)):
        al = x + eta / q**2; N0 = q; th = ph(al, N0 + 1); f = np.exp(2j * np.pi * th).astype(np.complex64); fc = np.conj(f)
        Ns = sorted(set([1, 2, 3] + [int(q * 2**(-i / 2)) for i in range(0, 20)])); Ns = [n for n in Ns if n >= 1]
        r1 = [(S1(f, n) / (math.sqrt(n) * (1 + math.log(q / n))), S1(f, n) / math.sqrt(n), n) for n in Ns]
        N2 = [n for n in Ns if 2 <= n]
        rm = [(S2(f, fc, n) / (n * (1 + math.log(q / n))**2), S2(f, fc, n) / n, n) for n in N2]; rp = [(S2(f, f, n) / (n * (1 + math.log(q / n))**2), S2(f, f, n) / n, n) for n in N2]
        print("%-34s %s q=%d M=%.2f eta=%.4f | S1/(sqrt(N) Lam): %.3f at N=%d, S1/sqrt(N): %.2f at N=%d | S2(+-)/(N Lam^2): %.3f at N=%d, /N: %.2f at %d | S2(++)/(N Lam^2): %.3f at N=%d, /N: %.2f at %d   [%.0f s]" % (name, x, q, M, float(eta), max(r1)[0], max(r1)[2], max(r[1:] for r in r1)[0], max(r[1:] for r in r1)[1], max(rm)[0], max(rm)[2], max(r[1:] for r in rm)[0], max(r[1:] for r in rm)[1], max(rp)[0], max(rp)[2], max(r[1:] for r in rp)[0], max(r[1:] for r in rp)[1], time.time() - t0)); sys.stdout.flush()
