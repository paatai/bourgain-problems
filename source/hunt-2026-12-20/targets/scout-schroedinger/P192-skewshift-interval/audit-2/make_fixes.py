# Audit 2 of P192: the fixes of AUDIT-2-many-gaps.md, Section 7, as exact replacements in the frozen text (sha256 7c2624db...).
# Reads audit-2/CONSTRUCTOR-2_1447.md, checks that each old string occurs exactly once, writes the patch many_gaps_fixes.diff.
# The author's file is not changed.
import hashlib, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, 'CONSTRUCTOR-2_1447.md')
t = open(src, encoding='utf-8').read()
assert hashlib.sha256(t.encode()).hexdigest() == '7c2624db2d56f22faecac1d340b579b84fbd55c13e73edf75d2a1659e9eff530'
R = []
# M1 (required): credit
R.append((r"the theorem of Borel and Bernstein, Birkhoff's theorem for the Gauss map)." + "\n\nAs far as we know",
          r"the theorem of Borel and Bernstein, Birkhoff's theorem for the Gauss map)." + "\n\n"
          r"The logarithmic law for one model operator is not new. L. Read (Ann. Henri Poincaré 26 (2025), 81–97, arXiv:2309.06434) proved in his Theorem 1, for the potential \(\mu\sin(s^2)\) (that is \(d=1\), \(\alpha=2\) there, and \(\varphi=\pm\frac\pi2\) here), that the number of eigenvalues below \(-E\) is \(\frac\nu\pi\log\frac1E+O(1)\) for \(E\to0\) if \(\mu>\sqrt2\), and that it is bounded if \(\mu\le\sqrt2\). In his Corollary 2 he gets that the eigenvalues are comparable to a geometric sequence with the ratio \(e^{-\pi/\nu}\). His proof uses a similar transformation, and it works for every phase. Earlier results on such oscillating potentials are due to Willett (1969), Wong (1969), Sasaki (2007) and Raikov (2016); see the references in Read's paper. The new point in Sections 1 to 4 is that for some \(\mu\) the gaps between these eigenvalues are common to all phases \(\varphi\) (Propositions 5 and 7)."
          "\n\nAs far as we know"))
# M2 (required): wrong digit
R.append((r"The predicted ratio is \(e^{2\pi/\nu}=115.6\).", r"The predicted ratio is \(e^{2\pi/\nu}=115.5\)."))
# M3 (required): status
R.append((r"Written by an AI agent; not audited yet; no human has checked it.",
          r"Written by an AI agent. Audited once by another AI agent (`AUDIT-2-many-gaps.md`); there is no reconstruction from the statement, and no human has checked it."))
R.append((r"The computer-assisted step is Proposition 5. It has not been repeated with an independent program.",
          r"The computer-assisted step is Proposition 5. The audit proved it a second time, for all four rows, with its own program and a different method (`audit-2/free_arc_bracket.c`: piecewise constant comparison potentials and directed rounding, no Taylor expansion of the solutions, no ball arithmetic)."))
# M4 (required): size of the constant
R.append((r"- The constants \(\kappa,c,C,c_N\) are not explicit. The power \(\eta^{1/5}\) is not optimal.",
          r"- The constants \(\kappa,C,c_N\) are not explicit. The proof gives \(c=\min_{\mathcal M}\frac\nu{10\pi}\). So one more gap costs a factor \(e^{10\pi/\nu}\) in \(\frac1\eta\); this is about \(2\cdot10^{27}\) for \(\mu=2\) and about \(10^9\) for \(\mu=\frac92\). The theorem is a statement about the limit \(\eta\to0\). The power \(\eta^{1/5}\) is not optimal."))
# S1: constant in the summary of (c)
R.append((r"and for generic \(\alpha\) it is at least \(c''\log\frac1\lambda\) along a sequence.",
          r"and for generic \(\alpha\) it is at least \(\frac12c''\log\frac1\lambda\) along a sequence \(\lambda\to0\)."))
# S2: third digit
R.append((r"is 0.177, 0.156, 0.080, 0.041 for \(\mu=2,3,4,\frac92\), larger than \(\gamma\) in each case.",
          r"is 0.176, 0.156, 0.080, 0.041 for \(\mu=2,3,4,\frac92\), larger than \(\gamma\) in each case."))
# S3 (optional): measurable set
R.append((r"the set of all irrational \(\alpha\in(0,1)\) with \(G(\alpha,\lambda)\ge N\) has measure at least \(c_N'\).",
          r"the set of all irrational \(\alpha\in(0,1)\) with \(G(\alpha,\lambda)\ge N\) contains all irrational points of an open set of measure at least \(c_N'\)."))
new = t
for old, rep in R:
    assert new.count(old) == 1, (new.count(old), old[:80])
    new = new.replace(old, rep)
tmp = '/tmp/p192b/CONSTRUCTOR-2-many-gaps_fixed.md'
open(tmp, 'w', encoding='utf-8').write(new)
d = subprocess.run(['diff', '-u', '--label', 'a/CONSTRUCTOR-2-many-gaps.md', '--label', 'b/CONSTRUCTOR-2-many-gaps.md', src, tmp], capture_output=True, text=True).stdout
open(os.path.join(here, 'many_gaps_fixes.diff'), 'w', encoding='utf-8').write(d)
print('replacements:', len(R), ' sha256 of the text with all fixes:', hashlib.sha256(new.encode()).hexdigest())
