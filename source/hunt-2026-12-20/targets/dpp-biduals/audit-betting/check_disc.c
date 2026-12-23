/* Audit of DISC, Theorem 1 (disc): E[F_J g(Z)] = 0 for g = xi^k, k >= 1.
 * Brownian motion in the disc is sampled exactly at successive hitting times of circles (centre: current point, radius r(z)):
 * the exit point of a circle is uniform, so f(z') has mean f(z) for holomorphic f (martingale at these stopping times).
 * x_i(z) = z^i, i = 1..N; J = {1,2,3} (|S| > 2 occurs near z = 1), the labels 4..N are used for bets.
 * Rules of MODEL-2, Section 4, with all children good (the steps are small). kappa_i = 1/2.
 * Control: the same average for a function of Z that is not analytic.
 */
#include <complex.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#define N 10
typedef double complex cd;
static unsigned long long st = 12345; /* second argument: seed */
static double U(void) {
    unsigned long long z = (st += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return (double)((z ^ (z >> 31)) >> 11) / 9007199254740992.0;
}
int main(int argc, char **argv) {
    long runs = atol(argv[1]); if (argc > 2) st = strtoull(argv[2], 0, 10);
    double eps = 0.125, s = eps / (N - 3), kap = 0.5;
    cd m[2 * 6 + 1] = {0}, ctl = 0, mS[7] = {0}; double maxF = 0, dist = 0; long steps = 0, sw = 0, op = 0, cl = 0, big = 0;
    double v2 = 0;
    for (long r = 0; r < runs; r++) {
        cd z = 0, x[N + 1], c[N + 1]; int o[N + 1];
        for (int i = 0; i <= N; i++) { x[i] = 0; o[i] = 0; c[i] = 0; }
        cd F = 0; int b = 1;
        while (1 - cabs(z) > 1e-7) {
            double d = 1 - cabs(z), rad = 0.5 * d; if (rad > 0.05) rad = 0.05; /* sum_{i in J} |dx_i| <= 6*rad*... <= 3 */
            z += rad * cexp(2 * M_PI * I * U()); steps++;
            cd y = 1, S = 0, P = 0, dF = 0;
            for (int i = 1; i <= N; i++) {
                y *= z; cd dx = y - x[i];
                if (i <= 3) { dF += b * dx; S += y; } else if (o[i]) dF += c[i] * dx;
                x[i] = y;
            }
            F += dF;
            if (cabs(F) > maxF) maxF = cabs(F);
            for (int i = 4; i <= N; i++) if (o[i] && cabs(x[i]) <= kap / 2) { o[i] = 0; cl++; }
            for (int i = 4; i <= N; i++) if (o[i]) P += c[i] * x[i];
            for (;;) {
                cd G = F - P, V = G - S;
                if (b == 1 && (cabs(S) > 2 || cabs(V) > 4)) { b = 0; sw++; continue; }
                if (b == 0 && cabs(S) <= 2 && cabs(G) <= 1) { b = 1; sw++; continue; }
                cd D = b ? V : G; int f = 0;
                if (cabs(D) > (b ? eps : 1.0))
                    for (int i = 4; i <= N; i++) if (!o[i] && cabs(x[i]) >= kap) {
                        o[i] = 1; op++; c[i] = s * D / cabs(D) * conj(x[i]) / cabs(x[i]); P += c[i] * x[i]; f = 1; break; }
                if (!f) break;
            }
        }
        cd w = z / cabs(z), p = 1; cd S = w + w * w + w * w * w;
        if (cabs(S) > 2) big++;
        dist += cabs(F - S); v2 += creal(F * conj(F));
        for (int k = 0; k <= 6; k++) { m[k] += F * p; if (k) m[6 + k] += F * conj(p); mS[k] += S * conj(p); p *= w; }
        ctl += (cabs(S) > 2 ? 2 * S / cabs(S) : S) * w;
    }
    printf("paths %ld, steps per path %.0f, mode changes %.2f, openings %.2f, closings %.2f per path, |S(Z)|>2: %.3f, E|F_J-S(Z)| %.3f, max|F| %.3f (C=11)\n",
           runs, (double)steps / runs, (double)sw / runs, (double)op / runs, (double)cl / runs, (double)big / runs, dist / runs, maxF);
    double se = sqrt(v2 / runs / runs);
    printf("standard error about %.4f\n", se);
    for (int k = 0; k <= 6; k++) printf("  |E F_J Z^%d| = %.4f%s\n", k, cabs(m[k]) / runs, k ? "   (claim: 0)" : "   (= F(0) = 0)");
    for (int k = 1; k <= 6; k++) printf("  Fourier coefficient %d of u_J: %+.4f %+.4fi   (of S: %.4f)\n", k, creal(m[6 + k]) / runs, cimag(m[6 + k]) / runs, creal(mS[k]) / runs);
    printf("control, truncation of S to modulus 2 (not analytic): |E[u Z]| = %.4f\n", cabs(ctl) / runs);
    return 0;
}
