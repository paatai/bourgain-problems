# Size of the part of P_+ that kamvec.py leaves out before its second step (everything except the 700 largest terms and their conjugates).
src = open('kamvec.py').read()
exec(src[:src.index("for e, seed in ((1e-6, 1)")])
for e, seed in ((1e-6, 1), (1e-8, 2), (1e-10, 3)):
    rng = np.random.default_rng(seed); s = (1.2, 2.5, 6.); r = .1; w = (1., 1., 2.718)
    om = np.array([.37, -.81, .59]) + .1 * rng.random(3); A = np.diag(rng.uniform(-1, 1, n)) + .02 * (np.eye(n, k=1) + np.eye(n, k=-1))
    P = randP(3, 2, e, s, r, w, p=.05); a = onestep(om, A, P, e, s, (.06, .12, .3), r, w); e1 = e**1.25
    P1 = {m: v for m, v in a['Pp'].items() if deg(m) <= 3 and ab(m[0]) <= 4 and abs(v) > 0}
    big = sorted(P1.items(), key=lambda kv: -abs(kv[1]) * math.exp(sum(x * abs(y) for x, y in zip(a['s'], kv[0][0]))) * a['r']**deg(kv[0]))[:700]
    keep = {m for m, v in big} | {(tuple(-x for x in m[0]), m[1], m[3], m[2]) for m, v in big}
    rest = {m: v for m, v in a['Pp'].items() if m not in keep}
    print("e=%.0e: P_+ has %d terms, kept %d; |P_+| = %.2e, |left out| = %.2e, e1 = e^1.25 = %.2e, e1^1.25 = %.2e" % (e, len(a['Pp']), len(keep), a['nP'], Nrm(rest, a['s'], a['r'], w), e1, e1**1.25), flush=True)
