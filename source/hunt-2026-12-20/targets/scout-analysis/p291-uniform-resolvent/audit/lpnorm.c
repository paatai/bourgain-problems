/* Auditor's own code.  Direct computation of || K_k ||_{L^p(T^n)} for the kernel K_k(x) = sum_{|m|^2 = k} e(m.x), by quadrature on
 * the full grid x in ( (Z + theta/2)/G )^n, theta = 0 or 1.
 *
 * K_k(x) = [q^k] prod_i ( 1 + 2 sum_{m>=1} cos(2 pi m x_i) q^{m^2} ).   K_k is invariant under signed permutations of the
 * coordinates, so only sorted tuples of representatives of Z/G modulo +-1 are visited, with weights.
 *
 * The quadrature is EXACT for p = 2 if G > 2 sqrt k, for p = 4 if G > 4 sqrt k, for p = 6 if G > 6 sqrt k (trigonometric polynomials).
 * For p = 3 it is not exact; compare theta = 0 with theta = 1 and different G.
 *
 * usage: lpnorm n G theta p k1 k2 ...
 * output: one line per k:  k  ||K||_2^2 (must be r_n(k))  ||K||_p^p  max|K| on the grid
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

#define MAXN 8
static int n, G, theta, nk, kmax, mmax, R, *ks, *mk;
static double p, *w, **C, *A[MAXN + 1], *S2, *Sp, *Mx, fact[MAXN + 1], *acc, *W;
static int fullprev;

static void last(int idx, int run, double base) {
    /* prefix has n-1 coordinates; last chosen index idx with current run length run; base = n! prod w / prod(completed runs)! */
    const double *P = A[n - 1];
    double W1 = base / fact[run + 1], W2 = base / fact[run];
    for (int x = idx; x < R; x++) W[x] = (x == idx ? W1 : W2) * w[x];
    for (int t = 0; t < nk; t++) {
        int k = ks[t];
        double b0 = P[k];
        for (int x = idx; x < R; x++) acc[x] = b0;
        for (int m = 1; m <= mk[t]; m++) {
            double b = P[k - m * m];
            const double *c = C[m];
            for (int x = idx; x < R; x++) acc[x] += b * c[x];
        }
        double s2 = 0, sp = 0, mx = 0;
        if (p == 3.0)
            for (int x = idx; x < R; x++) { double v = fabs(acc[x]), v2 = v * v; s2 += W[x] * v2; sp += W[x] * v2 * v; mx = v > mx ? v : mx; }
        else if (p == 4.0)
            for (int x = idx; x < R; x++) { double v = fabs(acc[x]), v2 = v * v; s2 += W[x] * v2; sp += W[x] * v2 * v2; mx = v > mx ? v : mx; }
        else if (p == 6.0)
            for (int x = idx; x < R; x++) { double v = fabs(acc[x]), v2 = v * v; s2 += W[x] * v2; sp += W[x] * v2 * v2 * v2; mx = v > mx ? v : mx; }
        else
            for (int x = idx; x < R; x++) { double v = fabs(acc[x]); s2 += W[x] * v * v; sp += W[x] * pow(v, p); mx = v > mx ? v : mx; }
        S2[t] += s2; Sp[t] += sp; if (mx > Mx[t]) Mx[t] = mx;
    }
}

static void rec(int j, int idx, int run, double base) {
    /* A[j] = product of the first j factors */
    if (j == n - 1) { last(idx, run, base); return; }
    for (int x = idx; x < R; x++) {
        double *E = A[j + 1];
        const double *D = A[j];
        if (j + 1 < n - 1 || fullprev) {
            memcpy(E, D, sizeof(double) * (kmax + 1));
            for (int m = 1; m <= mmax; m++) {
                double c = C[m][x];
                int m2 = m * m;
                for (int k = m2; k <= kmax; k++) E[k] += c * D[k - m2];
            }
        } else {
            for (int t = 0; t < nk; t++)
                for (int m = 0; m <= mk[t]; m++) {
                    int k = ks[t] - m * m;
                    double s = D[k];
                    for (int h = 1; h * h <= k; h++) s += C[h][x] * D[k - h * h];
                    E[k] = s;
                }
        }
        if (j > 0 && x == idx) rec(j + 1, x, run + 1, base * w[x]);
        else rec(j + 1, x, 1, base * w[x] / fact[j > 0 ? run : 0]);
    }
}

int main(int argc, char **argv) {
    n = atoi(argv[1]); G = atoi(argv[2]); theta = atoi(argv[3]); p = atof(argv[4]);
    nk = argc - 5;
    ks = malloc(sizeof(int) * nk); mk = malloc(sizeof(int) * nk);
    long sumk = 0;
    for (int t = 0; t < nk; t++) {
        ks[t] = atoi(argv[5 + t]);
        if (ks[t] > kmax) kmax = ks[t];
        mk[t] = 0; while ((mk[t] + 1) * (mk[t] + 1) <= ks[t]) mk[t]++;
        sumk += (long)mk[t] * mk[t];
    }
    while ((mmax + 1) * (mmax + 1) <= kmax) mmax++;
    fullprev = sumk > (long)kmax * mmax;
    fact[0] = 1; for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i;
    /* representatives of (Z + theta/2)/G modulo +-1 */
    R = theta ? (G + 1) / 2 : G / 2 + 1;
    w = malloc(sizeof(double) * R); acc = malloc(sizeof(double) * (R + 8)); W = malloc(sizeof(double) * (R + 8));
    double *X = malloc(sizeof(double) * R);
    double tot = 0;
    for (int i = 0; i < R; i++) {
        int num = 2 * i + theta;            /* x = num/(2G) */
        X[i] = num;
        w[i] = (num == 0 || num == G) ? 1 : 2;
        tot += w[i];
    }
    if (fabs(tot - G) > 1e-9) { fprintf(stderr, "bad representatives\n"); return 1; }
    C = malloc(sizeof(double *) * (mmax + 1));
    for (int m = 0; m <= mmax; m++) {
        C[m] = malloc(sizeof(double) * (R + 8));
        for (int i = 0; i < R; i++) C[m][i] = 2 * cos(M_PI * fmod((double)m * X[i], 2.0 * G) / G);
    }
    for (int j = 0; j <= n; j++) A[j] = calloc(kmax + 1, sizeof(double));
    A[0][0] = 1;
    S2 = calloc(nk, sizeof(double)); Sp = calloc(nk, sizeof(double)); Mx = calloc(nk, sizeof(double));
    rec(0, 0, 0, fact[n]);
    double vol = pow(G, n);
    for (int t = 0; t < nk; t++) printf("%d %.10g %.16g %.10g\n", ks[t], S2[t] / vol, Sp[t] / vol, Mx[t]);
    return 0;
}
