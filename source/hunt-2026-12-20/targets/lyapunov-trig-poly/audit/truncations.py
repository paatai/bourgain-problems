# Fourier truncations f_D of Bjerkloev's function f = exp(cos 4 pi x) + exp(-cos 2 pi x) over x -> 2x: L(0) -> 0 as the degree D grows
# (so "bounded degree" cannot be dropped in the uniform statement).
import subprocess, math
def I(n, x=1.0): return sum((x/2)**(2*k+n)/(math.factorial(k)*math.factorial(k+n)) for k in range(30))
for D in (1, 2, 4, 6, 8, 12, 16, 20, 24):
    a = [0.0]*(D+1)
    for n in range(0, D+1):
        c = I(n) if n == 0 else 2*I(n)
        a[n] += c*(-1)**n
        if 2*n <= D: a[2*n] += c
    args = []
    for n in range(1, D+1): args += [repr(a[n]), "0"]
    tail = sum(2*I(n) for n in range(D+1, 40)) + sum(2*I(n) for n in range(1, 40) if 2*n > D)
    o = subprocess.run(["./lyap_audit", "2", "1e8", "81", repr(-a[0]), "0.1", "1", "p", *args], capture_output=True, text=True).stdout.splitlines()
    print(f"D = {D:2d}: sup-norm error <= {tail:.1e},  {o[-1] if o else 'no output'}")
