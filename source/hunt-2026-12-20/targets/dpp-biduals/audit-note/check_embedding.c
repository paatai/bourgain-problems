/* Theorem 21 / Theorem 19 of the note, discrete version, Monte Carlo.
 *
 * A simple binary tree with probabilities p = a/n is embedded into random walks
 * on (1/n)Z instead of Brownian motions: from the node Q the walk starts at 0
 * and stops at (n-a)/n (child Q', probability a/n) or at -a/n (child Q'').  All
 * steps of the x_i are at most 2/n.  Along the walk we run the strategy of
 * Section 3.3 of the note (real scalars, C_0 = 1, rules (cl), (a), (b), (c)
 * literally).  In the runs of type A the stakes have the total size eps = 1/8 as in
 * the note; in the runs of type B they have the total size 2, so that the strategy
 * often returns to b = 1 (here only (2) is claimed, not the bound C).
 *
 * Tested: (1) |Phi| <= C = 11 at every time of every path;
 *         (2) E[Phi g_Q(Z)] = 0, that is E[Phi | Q'] = E[Phi | Q''] for all nodes
 *             with W_Q = {0} (difference divided by its standard error);
 *         (3) controls: (a) the same rules on the tree without embedding give an
 *             element of M(T,W) that is not bounded by C; (b) the sum S truncated
 *             to [-2,2] at the leaves violates W_Q = {0}.
 *
 * gcc -O2 -o check_embedding check_embedding.c -lm && ./check_embedding 1000000 12
 * Other generator and seed: gcc -O2 -DSEED=101ULL ...
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define DEPTH 4
#define NN (1 << (DEPTH + 1))
#define MAXL 40
#define GRID 40
#define EPS 0.125

#ifdef SEED                               /* second generator: splitmix64 */
static uint64_t sm64 = SEED;
static inline uint64_t rnd(void) {
    uint64_t z = (sm64 += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}
#else
static uint64_t s0 = 88172645463325252ULL, s1 = 1181783497276652981ULL;
static inline uint64_t rnd(void) {
    uint64_t x = s0, y = s1;
    s0 = y;
    x ^= x << 23;
    s1 = x ^ y ^ (x >> 17) ^ (y >> 26);
    return s1 + y;
}
#endif
static double U(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static int q, nl;                        /* labels 0..q-1 are J, q..nl-1 are not chosen */
static double X[NN][MAXL], lam[MAXL], kap[MAXL];
static int A[NN], full[NN];
static double Z[NN][GRID + 1][MAXL], Sg[NN][GRID + 1];

static double maxphi, nstop, nopen, nresume;
typedef struct { int b; double R; int o[MAXL]; double c[MAXL]; int no; } St;

static double Pval(const St *s, const double *z) {
    double p = 0;
    for (int k = 0; k < s->no; k++) p += s->c[k] * z[s->o[k]];
    return p;
}
static void revise(St *s, const double *z, double S) {
    for (int k = 0; k < s->no;) {
        int i = s->o[k];
        if (fabs(z[i]) <= kap[i] / 2) {
            s->R += s->c[k] * z[i];
            s->no--;
            s->o[k] = s->o[s->no];
            s->c[k] = s->c[s->no];
        } else k++;
    }
    for (;;) {
        double V = s->R - S;
        if (s->b && (fabs(S) > 2 || fabs(V) > 4)) { s->b = 0; nstop++; continue; }
        if (!s->b && fabs(S) <= 2 && fabs(s->R) <= 1) { s->b = 1; nresume++; continue; }
        double D = s->b ? V : s->R, th = s->b ? EPS : 1.0;
        if (fabs(D) > th) {
            int i;
            for (i = q; i < nl; i++) {
                if (fabs(z[i]) < kap[i]) continue;
                int in = 0;
                for (int k = 0; k < s->no; k++) in |= (s->o[k] == i);
                if (!in) break;
            }
            if (i < nl) {
                double c = lam[i] * (D > 0 ? 1 : -1) * (z[i] > 0 ? 1 : -1);
                s->o[s->no] = i;
                s->c[s->no++] = c;
                s->R -= c * z[i];
                nopen++;
                continue;
            }
        }
        break;
    }
    double f = fabs(s->R + Pval(s, z));
    if (f > maxphi) maxphi = f;
}
static void start(St *s, const double *z, double S) {
    (void)z;
    s->no = 0;
    if (fabs(S) <= 2) { s->b = 1; s->R = S; } else { s->b = 0; s->R = 0; }
}

static void assign(int v) {
    if (v >= NN / 2) return;
    double p = (double)A[v] / GRID, common = U();
    for (int i = 0; i < nl; i++) {
        double x = X[v][i];
        if (!full[v]) { X[2 * v][i] = X[2 * v + 1][i] = x; continue; }
        double lo = fmax((-1 - x) / (1 - p), (x - 1) / p), hi = fmin((1 - x) / (1 - p), (x + 1) / p);
        double t = (i < q && U() < 0.85) ? common : U();
        t = fmin(1, fmax(0, 1.6 * t - 0.3));
        double w = lo + (hi - lo) * t;
        X[2 * v][i] = x + w * (1 - p);
        X[2 * v + 1][i] = x - w * p;
    }
    assign(2 * v);
    assign(2 * v + 1);
}

static double treeval[NN];
static double tree(int v, St s) {
    double S = 0;
    for (int i = 0; i < q; i++) S += X[v][i];
    if (v >= NN / 2) { treeval[v] = s.R + Pval(&s, X[v]); return fabs(treeval[v]); }
    double keep = maxphi, k2 = nstop, k3 = nopen, k4 = nresume;
    revise(&s, X[v], S);
    maxphi = keep; nstop = k2; nopen = k3; nresume = k4;
    double m = 0;
    for (int c = 2 * v; c <= 2 * v + 1; c++) {
        double S2 = 0;
        for (int i = 0; i < q; i++) S2 += X[c][i];
        St t = s;
        t.R += s.b * (S2 - S);
        m = fmax(m, tree(c, t));
    }
    return m;
}
static double ext(const double *val, int v, double *viol) {
    if (v >= NN / 2) return val[v];
    double a = ext(val, 2 * v, viol), b = ext(val, 2 * v + 1, viol), p = (double)A[v] / GRID;
    if (!full[v]) *viol = fmax(*viol, fabs(a - b));
    return p * a + (1 - p) * b;
}

int main(int argc, char **argv) {
    long paths = argc > 1 ? atol(argv[1]) : 400000;
    int trees = argc > 2 ? atoi(argv[2]) : 12;
    double gmax = 0, gmaxB = 0, retA = 0, retB = 0, chi = 0, zmax = 0, czmax = 0, treemax = 0, treeviol = 0, clipviol = 0, absmax = 0;
    int nz = 0;
    double tot = 0, bigS = 0;
    for (int T = 0; T < trees; T++) {
        q = (T % 3 == 0) ? 14 : (T % 3 == 1) ? 20 : 30;
        nl = q + 6;
        int as[8] = {1, 2, 4, 20, 20, 36, 38, 39};
        for (int v = 1; v < NN / 2; v++) { A[v] = as[rnd() % 8]; full[v] = v == 1 || U() < 0.6; }
        for (int i = 0; i < nl; i++) {
            X[1][i] = 0.2 * (U() - 0.5);
            kap[i] = 0.2;
            lam[i] = i < q ? 0 : ((T & 1) ? 2.0 : EPS) / (nl - q);
        }
        assign(1);
        for (int v = 1; v < NN / 2; v++)
            for (int k = 0; k <= GRID; k++) {
                Sg[v][k] = 0;
                for (int i = 0; i < nl; i++) {
                    Z[v][k][i] = X[v][i] + (X[2 * v][i] - X[2 * v + 1][i]) * (k - A[v]) / GRID;
                    if (i < q) Sg[v][k] += Z[v][k][i];
                }
            }
        static double sm[NN], sq[NN], cs[NN], cq[NN];
        static long cnt[NN];
        memset(sm, 0, sizeof sm); memset(sq, 0, sizeof sq); memset(cs, 0, sizeof cs); memset(cq, 0, sizeof cq);
        memset(cnt, 0, sizeof cnt);
        maxphi = 0;
        double r0 = nresume;
        for (long w = 0; w < paths; w++) {
            St s;
            double S = 0;
            for (int i = 0; i < q; i++) S += X[1][i];
            start(&s, X[1], S);
            int v = 1;
            while (v < NN / 2) {
                int k = A[v];
                if (!full[v]) {
                    revise(&s, Z[v][k], Sg[v][k]);
                    v = 2 * v + (U() * GRID < A[v] ? 0 : 1);
                    continue;
                }
                uint64_t bits = 0;
                int nb = 0;
                while (k > 0 && k < GRID) {
                    revise(&s, Z[v][k], Sg[v][k]);
                    if (!nb) { bits = rnd(); nb = 64; }
                    int k2 = (bits & 1) ? k + 1 : k - 1;
                    bits >>= 1; nb--;
                    if (s.b) s.R += Sg[v][k2] - Sg[v][k];
                    k = k2;
                }
                v = 2 * v + (k == GRID ? 0 : 1);
            }
            double phi = s.R + Pval(&s, X[v]), SS = 0;
            if (fabs(phi) > maxphi) maxphi = fabs(phi);
            for (int i = 0; i < q; i++) SS += X[v][i];
            if (fabs(SS) > 2) bigS++;
            double cl = fmax(-2, fmin(2, SS));
            for (int u = v; u >= 1; u /= 2) { cnt[u]++; sm[u] += phi; sq[u] += phi * phi; cs[u] += cl; cq[u] += cl * cl; }
            tot++;
        }
        if (T & 1) { gmaxB = fmax(gmaxB, maxphi); retB += nresume - r0; }
        else { gmax = fmax(gmax, maxphi); retA += nresume - r0; }
        for (int v = 1; v < NN / 2; v++) {
            if (full[v] || cnt[2 * v] < 1000 || cnt[2 * v + 1] < 1000) continue;
            double m[2], se = 0, cm[2], cse = 0;
            for (int j = 0; j < 2; j++) {
                int u = 2 * v + j;
                m[j] = sm[u] / cnt[u];
                se += (sq[u] / cnt[u] - m[j] * m[j]) / cnt[u];
                cm[j] = cs[u] / cnt[u];
                cse += (cq[u] / cnt[u] - cm[j] * cm[j]) / cnt[u];
            }
            double z = fabs(m[0] - m[1]) / sqrt(se + 1e-18), cz = fabs(cm[0] - cm[1]) / sqrt(cse + 1e-18);
            if (se < 1e-14) continue;       /* Phi constant below this node */
            nz++;
            chi += z * z;
            zmax = fmax(zmax, z);
            absmax = fmax(absmax, fabs(m[0] - m[1]));
            czmax = fmax(czmax, cz);
        }
        St s;
        double S = 0, viol = 0, clip[NN];
        for (int i = 0; i < q; i++) S += X[1][i];
        start(&s, X[1], S);
        treemax = fmax(treemax, tree(1, s));
        ext(treeval, 1, &viol);
        treeviol = fmax(treeviol, viol);
        for (int v = NN / 2; v < NN; v++) {
            double SS = 0;
            for (int i = 0; i < q; i++) SS += X[v][i];
            clip[v] = fmax(-2, fmin(2, SS));
        }
        viol = 0;
        ext(clip, 1, &viol);
        clipviol = fmax(clipviol, viol);
    }
    printf("%d trees of depth %d, p between 1/40 and 39/40, 14, 20 or 30 chosen labels, %.2g paths\n", trees, DEPTH, tot);
    printf("|S| > 2 at the leaf on %.0f%% of the paths; per path %.2f stops, %.1f opened bets; returns to b=1 per path: %.3f (A), %.3f (B)\n",
           100 * bigS / tot, nstop / tot, nopen / tot, 2 * retA / tot, 2 * retB / tot);
    printf("(1) max |Phi| over all times and paths = %.3f in the runs A (bound C = 11), %.3f in the runs B\n", gmax, gmaxB);
    printf("(2) %d nodes with W_Q = {0}: max |E[Phi|Q']-E[Phi|Q'']| = %.4f, max z-score = %.2f, mean z^2 = %.2f\n",
           nz, absmax, zmax, chi / nz);
    printf("(3a) rules on the tree without embedding: max |Phi| = %.2f, violation of W_Q = {0}: %.1e\n", treemax, treeviol);
    printf("(3b) S truncated to [-2,2] at the leaves: violation of W_Q = {0}: %.3f, max z-score in the same samples %.0f\n",
           clipviol, czmax);
    int ok = gmax <= 11 && zmax < 4.5 && treemax > 11 && treeviol < 1e-9 && clipviol > 0.05;
    printf(ok ? "ALL CHECKS PASSED\n" : "SOME CHECK FAILED\n");
    return !ok;
}
