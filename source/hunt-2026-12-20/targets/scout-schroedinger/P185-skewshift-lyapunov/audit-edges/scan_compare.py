"""Compare the fine scan of energies with the model law
   L/sqrt(pi eps) = k + sqrt(eta/pi) * <log|T(phi,k)|>_phi + O(eta).
   Input: scan_lattice.txt, scan_model.txt (run_scan.sh). No exceptional energy = no dip of L below the law."""
import re, math
model = {}
for line in open('scan_model.txt'):
    m = re.match(r'mu=(\S+) tau=0 k=(\S+): mean log\|T\|=(\S+)', line)
    model[(float(m[1]), round(float(m[2]), 2))] = float(m[3])
cur, data = None, {}
for line in open('scan_lattice.txt'):
    if line.startswith('p/q'):
        m = re.match(r'p/q=(\S+) sign=1 eta=(\S+) mu=(\S+)', line)
        cur = (m[1], float(m[2]), float(m[3]))
        data.setdefault(cur, [])
    else:
        m = re.search(r'k=(\S+)\s+L/sqrt\(pi eps\)=(\S+) \+- (\S+)', line)
        data[cur].append((round(float(m[1]), 2), float(m[2]), float(m[3])))
for (pq, eta, mu), rows in data.items():
    s = math.sqrt(eta / math.pi)
    dev = [(L - k - s * model[(mu, k)], k) for k, L, e in rows]
    low = [((L - k) / s, k) for k, L, e in rows]
    rel = [(L / k, k) for k, L, e in rows if k >= 0.2]
    print('p/q=%-4s eta=%g mu=%g: %d energies, k=%.2f..%.2f, max stat. error %.1e' % (pq, eta, mu, len(rows), rows[0][0], rows[-1][0], max(r[2] for r in rows)))
    print('   L - k - law:    min %+.5f at k=%.2f, max %+.5f at k=%.2f   (eta = %g)' % (*min(dev), *max(dev), eta))
    print('   (L-k)/sqrt(eta/pi): min %+.3f at k=%.2f, max %+.3f at k=%.2f;  smallest L/k for k>=0.2: %.3f at k=%.2f' % (*min(low), *max(low), *min(rel)))
    print('   smallest L/sqrt(pi eps) of all: %.4f at k=%.2f' % min((L, k) for k, L, e in rows))
