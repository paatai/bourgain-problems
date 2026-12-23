# F10: the entry p/q = 0/1, A = 70, E = 1.414 of Table 1 with the writer's own program (a30.c, unchanged) and other starting points.
# The starting point is chosen BEFORE the run, by its phases only: the first of the seeds 141, 142, ... with W_1, ..., W_8 < .1 (see y14_orbits.py).
import subprocess, sys, time
src = open('y14_orbits.py').read().split("if __name__ == '__main__':")[0]; exec(src)
def phases(seed): libc.srand(seed); X, Y = R64(), R64(); s, W, m, G = orbit(0, 1, 1e-8, 70, 60, X, Y, .25); return X / 2.0**64, W, m
libc.srand(41); R64(); R64(); X, Y = R64(), R64(); s, W, m, G = orbit(0, 1, 1e-8, 70, 60, X, Y, .25)      # second row of the writer's run with seed 41
print('seed  41 (printed value 613.06): x = %.12f, x/eps mod 1 = %.5f, W =' % (X / 2.0**64, float((mpf(X) / mpf(2)**64 * 10**8) % 1)), ' '.join('%.2f' % v for v in W), '| model for this orbit %+.3f' % m)
u = np.unwrap(G) / (2 * pi); d = np.diff(u); print('          the phase moves by %.5f to %.5f turns per cell; all cells lie on an arc of %.3f of the circle' % (abs(d[0]), abs(d[-1]), u.max() - u.min()))
good = []
for seed in range(141, 149):
    x, W, m = phases(seed); ok = max(W) < .1; good += [seed] if ok else []
    print('seed %d: x = %.12f, W =' % (seed, x), ' '.join('%.2f' % v for v in W), '| model for this orbit %+.3f' % m, '| generic' if ok else '| not generic')
print('order of the runs:', good[:4]); sys.stdout.flush()
if len(sys.argv) > 1:
    subprocess.run(['gcc', '-O3', '-o', '/tmp/rot/a30', 'num_frozen/a30.c', '-lm']); t0 = time.time()
    for seed in good[:int(sys.argv[1])]:
        o = subprocess.run(['/tmp/rot/a30', '0', '1', '1e-8', '70', '60', str(seed), '0.25'], capture_output=True, text=True).stdout.strip(); print('seed %d: %s   %.0f s' % (seed, o, time.time() - t0)); sys.stdout.flush()
    print('done')
