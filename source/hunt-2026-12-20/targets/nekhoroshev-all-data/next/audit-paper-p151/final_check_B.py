#!/usr/bin/env python3
"""Comparison of a corrected version B with draft 2 (paper-B2-1845-frozen.tex).
usage: final_check_B.py NEW.tex [NEW.pdf]"""
import difflib, hashlib, os, re, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
new = sys.argv[1]
T = open(new).read()
B = open(os.path.join(here, 'paper-B2-1845-frozen.tex')).read()
print('sha256', hashlib.sha256(open(new, 'rb').read()).hexdigest(), 'lines', T.count('\n'))

items = [
 ('B1', r'is stronger, since it covers all $\sigma>1$.', r'is stronger than part~(i), since it covers all $\sigma>1$.'),
 ('B2', r'in norms of order less than $\frac12$ (Carles and Gassot)', r'in norms of small positive order (Carles and Gassot)'),
 ('B3', r'which is the proof that is printed here.', r'This is the proof that is printed here, except that Lemmas~\ref{lem:independent} and~\ref{lem:squares} have new proofs.'),
 ('B4 text', None, r'For the same half-wave equation, solutions whose $H^s$ norms with $\frac12<s<\frac32$ grow exponentially are announced in the preprint \cite{Che26b}, which is not refereed and which we did not check.'),
 ('B4 entry', None, r'\bibitem[Che26b]{Che26b} X.~Chen, \emph{Infinite cascades for the defocusing cubic half-wave equation on the torus}, preprint (2026), arXiv:2609.24930.'),
 ('B4 sources', r'For \cite{HPTV15} and \cite{Kuk97} we read only the abstract,', r'For \cite{HPTV15}, \cite{Kuk97} and \cite{Che26b} we read only the abstract,'),
 ('B5', r'is about $2.8$ times the right-hand side if $\eta=4/J$', r'is between $2.8$ and $3$ times the right-hand side if $\eta=4/J$'),
 ('open place', r'To be completed', None),
 ('Audits, end', r'The audits concern texts from which this paper was written', r'the one that had audited Theorem~\ref{thm:poly} read Section~\ref{sec:poly}, and the other one read the rest.'),
 ('other reader 3', r'The preprint \cite{Che26} announces that it is false.', r'The preprint \cite{Che26}, which is not refereed and which we did not check, announces that it is false for the defocusing cubic equation on $\T^2$.'),
 ('other reader 4', r'We apply the argument of Section~\ref{subsec:transport} to the solution itself.', r'to the solution itself, after a normal form transformation.'),
 ('other reader 5', r'A second proof, which was not audited', r'A second proof, which is not printed here'),
 ('other reader 6', r'They were not audited.', r'also checked the second proof of this theorem line by line and found no gap. The other proofs were not audited.'),
]
for name, old, nw in items:
    print(f"{name:16s} old text: {'-' if old is None else ('STILL THERE' if old in T else 'gone')}   new text: {'-' if nw is None else ('entered' if nw in T else 'NOT literally there')}")

def sec(t, a, b):
    i = t.index(a); return t[i:t.index(b, i)]
S = [(r'\section{Chains of resonances}', r'\section{The resonant system on a chain}'), (r'\section{The resonant system on a chain}', r'\section{Approximation by the resonant system}'),
     (r'\section{Approximation by the resonant system}', r'\section{Proof of Theorem'), (r'\section{Proof of Theorem', r'\section{A polynomial bound for the time}'),
     (r'\section{A polynomial bound for the time}', r'\section{Remarks and open questions}')]
for a, b in S:
    try: print('identical' if sec(T, a, b) == sec(B, a, b) else 'CHANGED  ', a)
    except ValueError: print('not found', a)

print('\n=== changed lines (word level: [-old-] {+new+})')
A, N = B.split('\n'), T.split('\n')
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, N, autojunk=False).get_opcodes():
    if tag == 'equal': continue
    x, y = re.findall(r'\S+|\n', '\n'.join(A[i1:i2])), re.findall(r'\S+|\n', '\n'.join(N[j1:j2]))
    out = []
    for t, a1, a2, b1, b2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if t == 'equal':
            w = x[a1:a2]; out.append(' '.join(w if len(w) < 14 else w[:6]+['...']+w[-6:]))
        else:
            if a2 > a1: out.append('[-'+' '.join(x[a1:a2])+'-]')
            if b2 > b1: out.append('{+'+' '.join(y[b1:b2])+'+}')
    print(f'--- old {i1+1}-{i2}, new {j1+1}-{j2}:', ' '.join(out))

d = os.path.join(here, 'build', 'final'); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'F.tex'), 'w').write(T)
for _ in range(3):
    r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'F.tex'], cwd=d, capture_output=True, text=True, errors='replace')
log = open(os.path.join(d, 'F.log'), errors='replace').read()
print('\n=== compile: exit', r.returncode, re.findall(r'Output written.*', log))
print('warnings:', [l for l in log.split('\n') if re.search(r'warning|overfull|underfull|undefined|^!', l, re.I) and 'infwarerr' not in l] or 'none')
if len(sys.argv) > 2:
    t1 = subprocess.run(['pdftotext', '-layout', os.path.join(d, 'F.pdf'), '-'], capture_output=True).stdout
    t2 = subprocess.run(['pdftotext', '-layout', sys.argv[2], '-'], capture_output=True).stdout
    print('text of the PDFs identical:', t1 == t2, ' pdf sha256', hashlib.sha256(open(sys.argv[2], 'rb').read()).hexdigest())
