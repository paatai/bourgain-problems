# Blind reconstruction protocol, hunt of 20-21 December 2026

You reconstruct a result independently. You see only the statement, not the proof.
Do not open any file under source/hunt-2026-12-20/targets/ except the BLIND.md you write,
and do not open /home/ubuntu/work/bourgain72/targets/. No git.

## Inputs (given in your kickoff message)
- The exact theorem statement to prove (or the counterexample to verify from its definition).
- Optionally, a one-line hint about the method, if the coordinator gives one.

## Task
1. First save the statement you were given, verbatim, at the top of BLIND.md, with the time.
2. Prove it (or verify it) yourself, in full, from standard results. Cite only results you
   have read. If it is a computation, write your own code from the statement.
3. If you cannot prove it, say where you got stuck. If you find the statement false, give
   the counterexample.

## Output
BLIND.md: statement (verbatim, timestamped), your full proof or verification, and a verdict:
RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE.
Final message: the verdict and a short summary of your route.

## Downloads
Keep downloaded papers, arXiv sources and text extracts only in a `refs/` subfolder of your own folder
(for literature workers: `lit/refs/`). They are not committed (see `.gitignore`).
