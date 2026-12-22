/* Audit: i u_t + u_xx = (lam |u|^2 + mu |u|^(2q)) u on R/2piZ by a splitting method of order 4 with 6 stages
 * (Blanes & Moan 2002, S6).  Both flows are exact, so the mass is conserved up to rounding.
 * G grid points, modes -G/2..G/2-1.  Data as in nls_if.c: u(0) = Z + lam B(Z) (first order inverse Birkhoff map).
 * Usage: nls_split q lam mu G dt T nout  n1 a1  n2 a2 ... -- t1 t2 ...      (real amplitudes)
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int G, lg, q; static double lam, mu;
static double *cr, *ci; static int *rev;
static void init(int n) {
    G = n; lg = 0; while ((1 << lg) < n) lg++;
    cr = malloc(sizeof(double) * n); ci = malloc(sizeof(double) * n); rev = malloc(sizeof(int) * n);
    for (int len = 1, o = 0; len < n; o += len, len <<= 1)
        for (int j = 0; j < len; j++) { cr[o + j] = cos(M_PI * j / len); ci[o + j] = -sin(M_PI * j / len); }
    for (int i = 0; i < n; i++) { int r = 0; for (int b = 0; b < lg; b++) if (i >> b & 1) r |= 1 << (lg - 1 - b); rev[i] = r; }
}
static void fft(double *restrict x, double *restrict y, int inv) {
    double s = inv ? -1 : 1;
    for (int i = 0; i < G; i++) if (i < rev[i]) { int r = rev[i]; double t = x[i]; x[i] = x[r]; x[r] = t; t = y[i]; y[i] = y[r]; y[r] = t; }
    for (int len = 1, o = 0; len < G; o += len, len <<= 1)
        for (int i = 0; i < G; i += 2 * len) {
            double *restrict a = x + i, *restrict b = y + i, *restrict c = x + i + len, *restrict d = y + i + len;
            const double *restrict wr = cr + o, *restrict wi = ci + o;
            for (int j = 0; j < len; j++) {
                double p = wr[j] * c[j] - s * wi[j] * d[j], r = wr[j] * d[j] + s * wi[j] * c[j];
                c[j] = a[j] - p; d[j] = b[j] - r; a[j] += p; b[j] += r;
            }
        }
}
static double *ur, *ui; static int *md;
#define IX(n) (((n) % G + G) % G)
static void nonlin(double h) {
    fft(ur, ui, 1);
    for (int i = 0; i < G; i++) {
        double y = ur[i] * ur[i] + ui[i] * ui[i], p = 1; for (int k = 0; k < q; k++) p *= y;
        double th = -h * (lam * y + mu * p), c = cos(th), s = sin(th), a = ur[i], b = ui[i];
        ur[i] = (a * c - b * s) / G; ui[i] = (a * s + b * c) / G;
    }
    fft(ur, ui, 0);
}
static void phase(const double *c, const double *s) {
    for (int i = 0; i < G; i++) { double a = ur[i], b = ui[i]; ur[i] = a * c[i] - b * s[i]; ui[i] = a * s[i] + b * c[i]; }
}
int main(int argc, char **argv) {
    q = atoi(argv[1]); lam = atof(argv[2]); mu = atof(argv[3]); init(atoi(argv[4]));
    double dt = atof(argv[5]), T = atof(argv[6]); int nout = atoi(argv[7]);
    ur = calloc(G, sizeof(double)); ui = calloc(G, sizeof(double));
    int nd = 0, dn[64], nt = 0, tn[64]; double da[64]; int i = 8;
    for (; i < argc && strcmp(argv[i], "--"); i += 2) { dn[nd] = atoi(argv[i]); da[nd++] = atof(argv[i + 1]); }
    for (i++; i < argc; i++) tn[nt++] = atoi(argv[i]);
    for (int a = 0; a < nd; a++) ur[IX(dn[a])] += da[a];
    for (int a = 0; a < nd; a++) for (int b = 0; b < nd; b++) for (int c = 0; c < nd; c++) {
        int n = dn[a] - dn[b] + dn[c]; if (n == dn[a] || n == dn[c]) continue;
        ur[IX(n)] -= lam * da[a] * da[b] * da[c] / (2.0 * (n - dn[a]) * (n - dn[c]));
    }
    double A[4] = {0.0792036964311957, 0.353172906049774, -0.0420650803577195, 0}, B[3] = {0.209515106613362, -0.143851773179818, 0};
    A[3] = 1 - 2 * (A[0] + A[1] + A[2]); B[2] = 0.5 - B[0] - B[1];
    double *C[5], *S[5]; double w[5] = {2 * A[0], A[1], A[2], A[3], A[0]};
    for (int k = 0; k < 5; k++) { C[k] = malloc(sizeof(double) * G); S[k] = malloc(sizeof(double) * G);
        for (int j = 0; j < G; j++) { double n = j < G / 2 ? j : j - G; double th = -fmod(n * n * w[k] * dt, 2 * M_PI); C[k][j] = cos(th); S[k][j] = sin(th); } }
    long N = lround(T / dt), every = N / nout; if (every < 1) every = 1;
    long probe = lround(0.05 / dt); if (probe < 1) probe = 1;
    double mx[64] = {0}, mt[64] = {0}, m0 = 0; for (int j = 0; j < G; j++) m0 += ur[j] * ur[j] + ui[j] * ui[j];
    printf("# splitting q=%d lam=%g mu=%g G=%d dt=%g T=%g\n# t", q, lam, mu, G, dt, T); for (int k = 0; k < nt; k++) printf(" |u_%d|", tn[k]); printf("\n");
    for (int k = 0; k < nt; k++) { int j = IX(tn[k]); mx[k] = hypot(ur[j], ui[j]); }
    phase(C[4], S[4]);
    for (long n = 1; n <= N; n++) {
        nonlin(B[0] * dt); phase(C[1], S[1]); nonlin(B[1] * dt); phase(C[2], S[2]); nonlin(B[2] * dt); phase(C[3], S[3]);
        nonlin(B[2] * dt); phase(C[2], S[2]); nonlin(B[1] * dt); phase(C[1], S[1]); nonlin(B[0] * dt);
        int out = n % every == 0 || n == N;
        if (out || n % probe == 0)                 /* moduli do not feel the last linear flow */
            for (int k = 0; k < nt; k++) { int j = IX(tn[k]); double v = hypot(ur[j], ui[j]); if (v > mx[k]) { mx[k] = v; mt[k] = n * dt; } }
        if (out) { printf("%.6g", n * dt); for (int k = 0; k < nt; k++) { int j = IX(tn[k]); printf(" %.8e", hypot(ur[j], ui[j])); } printf("\n"); fflush(stdout); }
        phase(C[0], S[0]);
    }
    double m1 = 0; for (int j = 0; j < G; j++) m1 += ur[j] * ur[j] + ui[j] * ui[j];
    printf("# max:"); for (int k = 0; k < nt; k++) printf(" |u_%d|=%.6e at t=%g;", tn[k], mx[k], mt[k]); printf("\n# relative drift of the mass %.2e\n", m1 / m0 - 1);
    return 0;
}
