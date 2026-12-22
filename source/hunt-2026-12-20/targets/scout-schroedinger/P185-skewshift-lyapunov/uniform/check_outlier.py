"""The value q=17711, A=8, varrho=0.12, eta=3e-3 of lyap5 against q=1 (and golden q=13,144) with the same s, varrho, nearly the same eta and the same chi' mod 2 pi."""
import subprocess, math
from math import pi, sin
def chi(p, q, h, vr, eta):
    r = (h * pow(p, -1, q)) % q if q > 1 else 0
    return (-(r * h % q) / q - vr * vr / eta) % 1
P, Q, vr, eta0 = 10946, 17711, 0.12, 3e-3
h = int(0.42 * Q); kap = pi * (h + vr) / Q; s = 8 / (2 * sin(kap)); c0 = chi(P, Q, h, vr, eta0)
print(f"target: s={s:.4f} chi'/2pi={c0:.4f}")
lines = []
def add(p, q, h, eta, cells, seed):
    k = pi * (h + vr) / q; lines.append(f"{p} {q} {eta/q**2!r} {2*sin(k)*s!r} {k!r} 0.0 {cells} {seed}")
def match(p, q, h):        # eta near 3e-3 with chi(p,q,h,eta)=c0
    base = chi(p, q, h, vr, eta0); d = (base - c0 + 0.5) % 1 - 0.5     # need vr^2/eta to increase by d
    return vr * vr / (vr * vr / eta0 + d)
add(P, Q, h, eta0, 400, 5)
e1 = match(0, 1, 0); add(0, 1, 0, e1, 20000, 5)
for (p, q, hh) in ((8, 13, 5), (89, 144, 60)):
    add(p, q, hh, match(p, q, hh), 6000, 5)
# q=1 for a full period of chi'
for j in range(8):
    add(0, 1, 0, vr * vr / (vr * vr / eta0 + j / 8), 8000, 7)
out = subprocess.run(["../audit-bulk/B/own_lyap"], input="\n".join(lines) + "\n", capture_output=True, text=True).stdout
prd = subprocess.run(["python3", "../audit-bulk/B/own_predict.py"], input=out, capture_output=True, text=True).stdout
for a, b in zip(lines, prd.splitlines()[1:]):
    w = a.split(); q = int(w[1]); eta = float(w[2]) * q * q; hh = round(float(w[4]) * q / pi - vr)
    print(f"eta={eta:.5f} chi'/2pi={chi(int(w[0]), q, hh, vr, eta):.4f} |", b)
