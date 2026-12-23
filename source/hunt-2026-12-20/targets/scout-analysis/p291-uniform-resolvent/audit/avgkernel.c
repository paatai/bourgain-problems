/* Auditor's own code.  Direct test of Lemma 3 (limit X -> infinity) for general n, in particular n = 6, p = 3.
 *
 *   K(x) = sum_{k : M | k} phi(k/X) K_k(x),   phi(t) = ((t-1)(2-t))^6 * 4^6 on (1,2).
 *   Q_M(X) = ||K||_p^2 / ( (sum_{M|k} phi(k/X)) K(0) ).
 * The proof of Lemma 3 says Q_M(X) -> Lambda(M)/C_n, C_n = I Phi(0)/||Phi||_p^2, so Q_M(X)/Q_1(X) -> Lambda(M).
 * Also Q_M(X) <= sup_k ||P_k||^2 (Lemma 2), so every value Q_M(X) is a lower bound for sup_k ||P_k||_{2->p}^2.
 *
 * Quadrature on ((Z + theta/2)/G)^n with the symmetry reduction of lpnorm.c.
 * usage: avgkernel n G theta p X M1 M2 ...     output: X M sum_v K(0) ||K||_2^2(exact) ||K||_2^2(grid) ||K||_p^p Q
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXN 8
#define MAXQ 16
static int n, G, theta, nq, kmax, mmax, R, X0, Ms[MAXQ];
static double p, *w, **C, *A[MAXN + 1], *acc, *W, *v[MAXQ], *B[MAXQ], S2[MAXQ], Sp[MAXQ], fact[MAXN + 1];

static void last(int idx, int run, double base) {
    const double *P = A[n - 1];
    double W1 = base / fact[run + 1], W2 = base / fact[run];
    for (int x = idx; x < R; x++) W[x] = (x == idx ? W1 : W2) * w[x];
    for (int q = 0; q < nq; q++) {
        int M = Ms[q];
        int k0 = ((X0 + M) / M) * M;
        for (int m = 0; m <= mmax; m++) {
            double s = 0;
            for (int k = k0; k < 2 * X0; k += M) if (k >= m * m) s += v[q][k] * P[k - m * m];
            B[q][m] = s;
        }
        for (int x = idx; x < R; x++) acc[x] = B[q][0];
        for (int m = 1; m <= mmax; m++) {
            double b = B[q][m];
            const double *c = C[m];
            for (int x = idx; x < R; x++) acc[x] += b * c[x];
        }
        double s2 = 0, sp = 0;
        if (p == 3.0) for (int x = idx; x < R; x++) { double a = fabs(acc[x]), a2 = a * a; s2 += W[x] * a2; sp += W[x] * a2 * a; }
        else if (p == 4.0) for (int x = idx; x < R; x++) { double a2 = acc[x] * acc[x]; s2 += W[x] * a2; sp += W[x] * a2 * a2; }
        else if (p == 6.0) for (int x = idx; x < R; x++) { double a2 = acc[x] * acc[x]; s2 += W[x] * a2; sp += W[x] * a2 * a2 * a2; }
        else for (int x = idx; x < R; x++) { double a = fabs(acc[x]); s2 += W[x] * a * a; sp += W[x] * pow(a, p); }
        S2[q] += s2; Sp[q] += sp;
    }
}
static void rec(int j, int idx, int run, double base) {
    if (j == n - 1) { last(idx, run, base); return; }
    for (int x = idx; x < R; x++) {
        double *E = A[j + 1]; const double *D = A[j];
        memcpy(E, D, sizeof(double) * (kmax + 1));
        for (int m = 1; m <= mmax; m++) {
            double c = C[m][x]; int m2 = m * m;
            for (int k = m2; k <= kmax; k++) E[k] += c * D[k - m2];
        }
        if (j > 0 && x == idx) rec(j + 1, x, run + 1, base * w[x]);
        else rec(j + 1, x, 1, base * w[x] / fact[j > 0 ? run : 0]);
    }
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); G = atoi(argv[2]); theta = atoi(argv[3]); p = atof(argv[4]); X0 = atoi(argv[5]);
    nq = argc - 6; for (int q = 0; q < nq; q++) Ms[q] = atoi(argv[6 + q]);
    kmax = 2 * X0; while ((mmax + 1) * (mmax + 1) < 2 * X0) mmax++;
    fact[0] = 1; for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i;
    R = theta ? (G + 1) / 2 : G / 2 + 1;
    w = malloc(sizeof(double) * R); acc = malloc(sizeof(double) * (R + 8)); W = malloc(sizeof(double) * (R + 8));
    C = malloc(sizeof(double *) * (mmax + 1));
    for (int i = 0; i < R; i++) { int num = 2 * i + theta; w[i] = (num == 0 || num == G) ? 1 : 2; }
    for (int m = 0; m <= mmax; m++) { C[m] = malloc(sizeof(double) * (R + 8)); for (int i = 0; i < R; i++) C[m][i] = 2 * cos(M_PI * fmod((double)m * (2 * i + theta), 2.0 * G) / G); }
    for (int j = 0; j <= n; j++) A[j] = calloc(kmax + 1, sizeof(double));
    A[0][0] = 1;
    /* r_n(k) by convolution */
    double *r = calloc(kmax + 1, sizeof(double)), *r2 = calloc(kmax + 1, sizeof(double)); r[0] = 1;
    for (int i = 0; i < n; i++) { for (int k = 0; k <= kmax; k++) { r2[k] = r[k]; for (int m = 1; m * m <= k; m++) r2[k] += 2 * r[k - m * m]; } double *t = r; r = r2; r2 = t; }
    double sv[MAXQ], K0[MAXQ], L2[MAXQ];
    for (int q = 0; q < nq; q++) {
        v[q] = calloc(kmax + 1, sizeof(double)); B[q] = calloc(mmax + 1, sizeof(double));
        sv[q] = K0[q] = L2[q] = 0;
        for (int k = Ms[q]; k < 2 * X0; k += Ms[q]) if (k > X0) {
            double t = (double)k / X0, f = pow(4 * (t - 1) * (2 - t), 6);
            v[q][k] = f; sv[q] += f; K0[q] += f * r[k]; L2[q] += f * f * r[k];
        }
    }
    rec(0, 0, 0, fact[n]);
    double vol = pow(G, n);
    for (int q = 0; q < nq; q++) {
        double Np = Sp[q] / vol;
        printf("%d %d %.10g %.10g %.10g %.10g %.10g %.8f\n", X0, Ms[q], sv[q], K0[q], L2[q], S2[q] / vol, Np, pow(Np, 2 / p) / (sv[q] * K0[q]));
    }
    return 0;
}
