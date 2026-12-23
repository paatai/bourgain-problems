# Audit 2 of P192: the fixes for the paper papers/p192-many-gaps-skew-shift.tex (version of 15:21 UTC, sha256 5c9a9685...),
# AUDIT-2-many-gaps.md, Section 10.  Reads audit-2/paper_v1521.tex, checks that each old string occurs exactly once, writes paper_fixes.diff.
# The author's file is not changed.
import hashlib, os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, 'paper_v1521.tex')
t = open(src, encoding='utf-8').read()
assert hashlib.sha256(t.encode()).hexdigest() == '5c9a9685bf3e8fed75f131930969b842bf8f6a8a43526ed88312aaa6588d2c0b'
R = []
# Q1 (required): provenance
R.append((r"It has not been audited yet, and there is no independent reconstruction of the proof. The computer-assisted step, Proposition~\ref{prop:arc}, was done with one program; the angles were compared with a floating point integration by a different method, which is not a proof.",
          r"It was checked in one hostile audit by another AI agent. The audit derived every step of the proof again and proved Proposition~\ref{prop:arc} a second time, for all rows of Table~\ref{tab:arc}, with its own program and a different method. In floating point computations with $H$ on large finite boxes it saw the predicted gaps, two for $\mu=4$ and three for $\mu=\frac92$. It found no error and no missing step in the proof. The corrections that it asked for concerned the text and have been made. There is no independent reconstruction of the proof from the statement."))
# Q2 (recommended): size of the constant
R.append((r"The proof depends on a computer calculation in ball arithmetic (Proposition~\ref{prop:arc}). The constants are not explicit.",
          r"The proof depends on a computer calculation in ball arithmetic (Proposition~\ref{prop:arc}). The constants $\kappa$, $C$ and $c_N$ are not explicit. The proof gives $c=\min\frac\nu{10\pi}$ with $\nu=\sqrt{\mu^2/8-1/4}$, where the minimum is over $|\mu-\mu_0|\le\kappa$. So one more gap costs a factor $e^{10\pi/\nu}$ in $\frac1\eta$; this is about $2\cdot10^{27}$ for $\mu=2$ and about $10^9$ for $\mu=\frac92$. The theorem is a statement about the limit $\eta\to0$."))
# Q3 (recommended): earlier authors
R.append((r"this is the analogue of a theorem of Kirsch and Simon on inverse square potentials, see the references there.",
          r"this is the analogue of a theorem of Kirsch and Simon on inverse square potentials. Earlier results on such oscillating potentials are due to Willett, Wong, Sasaki and Raikov; see the references there."))
# Q4 (optional): half-length
R.append((r"leave free an arc of $\R/\pi\Z$ that is longer than the error, then",
          r"leave free an arc of $\R/\pi\Z$ whose half-length is larger than the error, then"))
new = t
for old, rep in R:
    assert new.count(old) == 1, (new.count(old), old[:80])
    new = new.replace(old, rep)
tmp = '/tmp/p192b/p192-many-gaps-skew-shift_fixed.tex'
open(tmp, 'w', encoding='utf-8').write(new)
d = subprocess.run(['diff', '-u', '--label', 'a/papers/p192-many-gaps-skew-shift.tex', '--label', 'b/papers/p192-many-gaps-skew-shift.tex', src, tmp], capture_output=True, text=True).stdout
open(os.path.join(here, 'paper_fixes.diff'), 'w', encoding='utf-8').write(d)
print('replacements:', len(R), ' sha256 of the paper with all fixes:', hashlib.sha256(new.encode()).hexdigest())
