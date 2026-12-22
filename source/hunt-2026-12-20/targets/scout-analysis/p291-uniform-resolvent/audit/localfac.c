/* Auditor's own code.  Local factor of the L^p norm of ONE kernel K_k (not of an average):
 *
 *     A_M(k) = sum_{l mod M} | S_M(l;k) / S_M(0;k) |^p ,   S_M(l;k) = sum_{b mod M, |b|^2 = k mod M} e(l.b/M),   M = s^j .
 *
 * S_M(l;k) = (1/M) sum_{a mod M} e(-ak/M) prod_i G(a,l_i),  G(a,l) = sum_{x mod M} e((a x^2 + l x)/M)   (floating point).
 * For k = 0 mod M this is the first factor of Lambda(M) in the claim, which exact_sums.c computes by exact counting.
 * usage: localfac n p M k1 k2 ...      output: "k M A_M(k) N_M(k)/M^{n-1}"
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MAXN 8
#define MAXK 512
static int n, M, R, nk, ks[MAXK];
static double p, *Gr, *Gi, *Pr[MAXN + 1], *Pi[MAXN + 1], *Er, *Ei, S0[MAXK], sum[MAXK], fact[MAXN + 1];

static void rec(int j, int idx, int run, double base) {
    if (j == n) {
        double W = base / fact[run];
        for (int t = 0; t < nk; t++) {
            const double *er = Er + (size_t)t * M, *ei = Ei + (size_t)t * M;
            double s = 0;
            for (int a = 0; a < M; a++) s += Pr[n][a] * er[a] - Pi[n][a] * ei[a];
            s /= M;
            if (idx == 0 && run == n) S0[t] = s; /* l = 0, visited first */
            sum[t] += W * pow(fabs(s / S0[t]), p);
        }
        return;
    }
    for (int x = idx; x < R; x++) {
        const double *gr = Gr + (size_t)x * M, *gi = Gi + (size_t)x * M;
        for (int a = 0; a < M; a++) {
            Pr[j + 1][a] = Pr[j][a] * gr[a] - Pi[j][a] * gi[a];
            Pi[j + 1][a] = Pr[j][a] * gi[a] + Pi[j][a] * gr[a];
        }
        double w = (2 * x) % M ? 2 : 1;
        if (j > 0 && x == idx) rec(j + 1, x, run + 1, base * w);
        else rec(j + 1, x, 1, base * w / fact[j > 0 ? run : 0]);
    }
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); p = atof(argv[2]); M = atoi(argv[3]);
    nk = argc - 4; for (int t = 0; t < nk; t++) ks[t] = atoi(argv[4 + t]);
    R = M / 2 + 1;
    fact[0] = 1; for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i;
    double *c = malloc(sizeof(double) * M), *s = malloc(sizeof(double) * M);
    for (int t = 0; t < M; t++) { c[t] = cos(2 * M_PI * t / M); s[t] = sin(2 * M_PI * t / M); }
    Gr = calloc((size_t)R * M, sizeof(double)); Gi = calloc((size_t)R * M, sizeof(double));
    for (int l = 0; l < R; l++) for (int a = 0; a < M; a++) for (int x = 0; x < M; x++) {
        int t = (int)(((long)a * x % M * x + (long)l * x) % M);
        Gr[(size_t)l * M + a] += c[t]; Gi[(size_t)l * M + a] += s[t];
    }
    Er = malloc(sizeof(double) * nk * M); Ei = malloc(sizeof(double) * nk * M);
    for (int t = 0; t < nk; t++) for (int a = 0; a < M; a++) {
        int u = (int)((M - (long)a * (ks[t] % M) % M) % M);
        Er[(size_t)t * M + a] = c[u]; Ei[(size_t)t * M + a] = s[u];
    }
    for (int j = 0; j <= n; j++) { Pr[j] = malloc(sizeof(double) * M); Pi[j] = malloc(sizeof(double) * M); }
    for (int a = 0; a < M; a++) { Pr[0][a] = 1; Pi[0][a] = 0; }
    rec(0, 0, 0, fact[n]);
    for (int t = 0; t < nk; t++) printf("%d %d %.12g %.12g\n", ks[t], M, sum[t], S0[t] / pow(M, n - 1));
    return 0;
}
