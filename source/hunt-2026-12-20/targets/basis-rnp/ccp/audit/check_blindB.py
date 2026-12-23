"""Check of BLIND-B.md (own code of the auditor; no script of the author was read).

Part 1: formulas (3.9)-(3.11), exact, for all S <= SMAX and all atoms J.
        f = z + sum_I X_I h_I with X_I = 2^{r(I)/2} x_I, so that everything is rational.
        g = f on [0,a), g = p on J (p stands for P_i f(J), a free variable), g = 0 on the right of J.
        Every coefficient of g is a linear form in z, X_I, p; the forms are compared.
Part 2: the numbers of Sections 3.2-3.6 and 4, with 50 digits.
"""
from fractions import Fraction as Fr
from decimal import Decimal as D, getcontext

getcontext().prec = 50
SMAX = 6
bad = 0
count = 0


def add(form, key, val):
    if val:
        form[key] = form.get(key, Fr(0)) + val
        if form[key] == 0:
            del form[key]


for S in range(1, SMAX + 1):
    n = 2 ** S
    Is = [(r, q) for r in range(S) for q in range(2 ** r)]

    def val(I, c):
        r, q = I
        w = n >> r
        if not q * w <= c < (q + 1) * w:
            return 0
        return 1 if c < q * w + w // 2 else -1

    H = {I: [val(I, c) for c in range(n)] for I in Is}
    for l in range(n):                         # J = [l/n, (l+1)/n)
        # linear forms of the values of g on the atoms c < l and on J
        chain = [(r, l >> (S - r)) for r in range(S)]
        eps = [H[I][l] for I in chain]
        beta = [Fr(sum(H[I][:l]), n) for I in chain]
        for r in range(S):
            if not 0 <= beta[r] <= Fr(1, 2 ** (r + 1)):
                bad += 1

        def coeff(h):
            """integral of g*h as a linear form, from the definition"""
            form = {}
            add(form, 'z', Fr(sum(h[:l]), n))
            for I in Is:
                add(form, I, Fr(sum(a * b for a, b in zip(h[:l], H[I][:l])), n))
            add(form, 'p', Fr(h[l], n))
            return form

        # (3.11)
        claim = {}
        add(claim, 'z', Fr(l, n))
        for r in range(S):
            add(claim, chain[r], beta[r])
        add(claim, 'p', Fr(1, n))
        bad += coeff([1] * n) != claim
        count += 1
        # value f(J) in (3.11)
        fJ = {I: H[I][l] for I in Is if H[I][l]}
        bad += fJ != {chain[r]: eps[r] for r in range(S)}
        for I in Is:
            r, q = I
            got = {k: v * 2 ** r for k, v in coeff(H[I]).items()}
            claim = {}
            if I in chain:
                add(claim, 'z', 2 ** r * beta[r])
                for s in range(S):
                    if s < r:
                        v = 2 ** r * eps[s] * beta[r]
                    elif s == r:
                        w = n >> r
                        v = Fr(2 ** r * max(0, min(l, (q + 1) * w) - q * w), n)
                        bad += not 0 <= v <= 1
                    else:
                        v = 2 ** r * eps[r] * beta[s]
                    # gamma_{r,s} = v * 2^{(s-r)/2}; claim (3.10): |gamma| <= 2^{-|r-s|/2}/2
                    if s != r:
                        bad += 4 * v * v * Fr(2) ** (s - r) * 2 ** abs(r - s) > 1
                    add(claim, chain[s], v)
                add(claim, 'p', Fr(2 ** r * eps[r], n))
            elif (q + 1) * (n >> r) <= l:
                add(claim, I, Fr(1))
            bad += got != claim
            count += 1
print("Part 1: S <= %d, linear forms compared: %d, differences or violated bounds: %d" % (SMAX, count, bad))

print("Part 2")
two = D(2)
P = lambda x: two ** D(x)
ok = True


def line(name, value, bound):
    global ok
    good = value <= D(bound)
    ok &= good
    print("  %-66s %.4f <= %s %s" % (name, value, bound, good))


half = 1 / (1 - P('-0.5'))            # sum_{r>=0} 2^{-r/2} = 2+sqrt2
up = 1 / (P('0.5') - 1)               # sum_{u>=1} 2^{-u/2} = 1+sqrt2
q14, q34 = 1 / (P('0.25') - 1), 1 / (P('0.75') - 1)
line("(3.4) exp(1/2)", D('0.5').exp(), '2')
line("(3.12)-(3.15) 4/(2^{1/4}-1)", 4 * q14, '21.15')
line("(3.15) 2 + 21.15(y-1) - 22y at y = 2 (then decreasing... )", 2 + D('21.15') - 44, '0')
line("(i) 2 + 2(2+sqrt2) + 22*2^{-2}", 2 + 2 * half + D('5.5'), '14.4')
line("(iii) first: 4(2+sqrt2)", 4 * half, '13.7')
line("(iii) last: 88(sqrt2+1)", 88 * up, '212.5')
line("(iii) middle: 5 + 20(sqrt2+1)", 5 + 20 * up, '53.3')
line("(iii) sum", D('13.7') + D('212.5') + D('53.3'), '279.5')
line("(iv) first: 4 sum 2^{-r/4}", 4 / (1 - P('-0.25')), '25.2')
line("(iv) last: 88/(2^{3/4}-1)", 88 * q34, '129.1')
line("(iv) middle: 5 + 10/(2^{1/4}-1) + 10/(2^{3/4}-1)", 5 + 10 * q14 + 10 * q34, '72.6')
line("(iv) sum", D('25.2') + D('129.1') + D('72.6'), '226.9')
line("(i)-(iv)", D('14.4') + 5 + D('279.5') + D('226.9'), '530')
line("(4.1) exp(1/3)", (D(1) / 3).exp(), '2')
line("Lemma 2: 1/2 - (3/4)/(5/4)", D('0.5') - D('0.75') / D('1.25'), '0')
print("  constant of Y in Statement 2: 4K+2 =", 4 * 530 + 2)
print("  all ok:", ok)
# The remark after the proof ("a K below 100"): all constants 2 of 3.1-3.3 -> 1, S -> infinity.
i = 1 + half
ii = D(2)
iii = half + 0 + 2 + 2 * 2 * up
iv = 1 / (1 - P('-0.25')) + 2 * (2 * q14) * q34 + 2 + 2 * q14 + 2 * q34
print("  limit of the same computation: %.2f + %.2f + %.2f + %.2f = %.2f" % (i, ii, iii, iv, i + ii + iii + iv))
