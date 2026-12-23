"""Check of one sentence of Section 10.1: the 16 tree configurations with n <= 32, long double against quadruple precision.  AI-generated (Grok Build).
Uses the author's generator and tracer (rerun/run_families.py, binaries compiled from scripts/trace.c)."""
import run_families as R
it = [x for x in R.fam_tree() if x[0] <= 32]; pr = [R.problem(z, lam, th, zb) for _, z, lam, th, zb in it]
a = R.run(pr, "/tmp/aud257/bin/trace_ld"); b = R.run(pr, "/tmp/aud257/bin/trace")
print(len(it), "configurations;  arcs", [int(x[3]) for x in a], [int(x[3]) for x in b]); print("max relative difference of K: %.2e" % max(abs(x[4]/y[4] - 1) for x, y in zip(a, b)))
