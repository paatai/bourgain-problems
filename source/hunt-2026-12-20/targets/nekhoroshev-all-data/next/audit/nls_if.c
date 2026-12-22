/* Audit: direct simulation of i u_t + u_xx = (lam |u|^2 + mu |u|^(2q)) u on R/2piZ.
 *
 * Galerkin truncation to |n| <= K, products on a grid of G points with G > (2q+2) K (no aliasing at all),
 * integrating-factor Runge-Kutta method of order 4.  Not a splitting method; shares no code with nls_q.c.
 *
 * Data: u(0) = Z + lam B(Z), B_n(Z) = - sum_{a-b+c=n, a,c != n} Z_a conj(Z_b) Z_c / (2 (n-a)(n-c)),
 * the first-order inverse Birkhoff map, as U(0) = Psi_k(Z^0) in Proposition 10 (switch prep = 0/1).
 *
 * Usage: nls_if q lam mu K G dt T nout prep  n1 re1 im1  n2 re2 im2 ...  -- t1 t2 ...   (t: modes to print)
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
typedef double complex cd;

static int G, lg, K, q;
static double lam, mu;
static cd *tw; static int *rev;

static void fft_init(int n) {
    G = n; lg = 0; while ((1 << lg) < n) lg++;
    tw = malloc(sizeof(cd) * n / 2); rev = malloc(sizeof(int) * n);
    for (int i = 0; i < n / 2; i++) tw[i] = cexp(-2 * M_PI * I * i / n);
    for (int i = 0; i < n; i++) { int r = 0; for (int b = 0; b < lg; b++) if (i >> b & 1) r |= 1 << (lg - 1 - b); rev[i] = r; }
}
static void fft(cd *a, int inv) {
    for (int i = 0; i < G; i++) if (i < rev[i]) { cd t = a[i]; a[i] = a[rev[i]]; a[rev[i]] = t; }
    for (int len = 1; len < G; len <<= 1) {
        int st = G / (2 * len);
        for (int i = 0; i < G; i += 2 * len)
            for (int j = 0; j < len; j++) {
                double wr = creal(tw[j * st]), wi = inv ? -cimag(tw[j * st]) : cimag(tw[j * st]);
                double xr = creal(a[i + j + len]), xi = cimag(a[i + j + len]);
                double yr = wr * xr - wi * xi, yi = wr * xi + wi * xr;
                double ur = creal(a[i + j]), ui = cimag(a[i + j]);
                a[i + j] = CMPLX(ur + yr, ui + yi); a[i + j + len] = CMPLX(ur - yr, ui - yi);
            }
    }
}
static cd *buf;
#define IX(n) ((n) >= 0 ? (n) : (n) + G)
static double phi(double y) { double p = 1; for (int i = 0; i < q; i++) p *= y; return lam * y + mu * p; }
static double Phi(double y) { double p = 1; for (int i = 0; i < q; i++) p *= y; return lam * y * y / 2 + mu * p * y / (q + 1); }
/* r = -i * (phi(|u|^2) u)^  ; arrays indexed by n+K */
static void rhs(const cd *u, cd *r) {
    memset(buf, 0, sizeof(cd) * G);
    for (int n = -K; n <= K; n++) buf[IX(n)] = u[n + K];
    fft(buf, 1);
    for (int i = 0; i < G; i++) { double y = creal(buf[i]) * creal(buf[i]) + cimag(buf[i]) * cimag(buf[i]); buf[i] *= phi(y); }
    fft(buf, 0);
    for (int n = -K; n <= K; n++) { cd v = buf[IX(n)] / G; r[n + K] = CMPLX(cimag(v), -creal(v)); }
}
static double mass(const cd *u) { double s = 0; for (int i = 0; i <= 2 * K; i++) s += creal(u[i] * conj(u[i])); return s; }
static double energy(const cd *u) {
    double s = 0;
    for (int n = -K; n <= K; n++) s += (double)n * n * creal(u[n + K] * conj(u[n + K]));
    memset(buf, 0, sizeof(cd) * G);
    for (int n = -K; n <= K; n++) buf[IX(n)] = u[n + K];
    fft(buf, 1);
    double p = 0;
    for (int i = 0; i < G; i++) p += Phi(creal(buf[i] * conj(buf[i])));
    return s + p / G;
}

int main(int argc, char **argv) {
    if (argc < 11) return 1;
    q = atoi(argv[1]); lam = atof(argv[2]); mu = atof(argv[3]); K = atoi(argv[4]);
    fft_init(atoi(argv[5]));
    double dt = atof(argv[6]), T = atof(argv[7]); int nout = atoi(argv[8]), prep = atoi(argv[9]);
    if (G <= (2 * q + 2) * K) { printf("grid too small\n"); return 1; }
    int N = 2 * K + 1;
    buf = malloc(sizeof(cd) * G);
    cd *u = calloc(N, sizeof(cd)), *k1 = calloc(N, sizeof(cd)), *k2 = calloc(N, sizeof(cd)), *k3 = calloc(N, sizeof(cd)), *k4 = calloc(N, sizeof(cd)), *w = calloc(N, sizeof(cd)), *E = calloc(N, sizeof(cd)), *E2 = calloc(N, sizeof(cd));
    int i = 10, nm = 0; int md[64]; cd z[64];
    while (i < argc && strcmp(argv[i], "--")) { md[nm] = atoi(argv[i]); z[nm] = CMPLX(atof(argv[i + 1]), atof(argv[i + 2])); nm++; i += 3; }
    i++; int nt = 0, tg[64]; while (i < argc) tg[nt++] = atoi(argv[i++]);
    for (int a = 0; a < nm; a++) u[md[a] + K] += z[a];
    if (prep) for (int a = 0; a < nm; a++) for (int b = 0; b < nm; b++) for (int c = 0; c < nm; c++) {
        int n = md[a] - md[b] + md[c];
        if (n == md[a] || n == md[c] || abs(n) > K) continue;
        u[n + K] -= lam * z[a] * conj(z[b]) * z[c] / (2.0 * (n - md[a]) * (n - md[c]));
    }
    for (int n = -K; n <= K; n++) { E[n + K] = cexp(-I * (double)n * n * dt / 2); E2[n + K] = E[n + K] * E[n + K]; }
    double m0 = mass(u), e0 = energy(u);
    long steps = lround(T / dt), every = steps / nout; if (every < 1) every = 1;
    printf("# q=%d lam=%g mu=%g K=%d G=%d dt=%g T=%g prep=%d mass=%.8g energy=%.8g\n# data:", q, lam, mu, K, G, dt, T, prep, m0, e0);
    for (int a = 0; a < nm; a++) printf(" %d:%.8g%+.3gi", md[a], creal(z[a]), cimag(z[a]));
    printf("\n# t"); for (int a = 0; a < nt; a++) printf(" |u_%d|", tg[a]); printf("\n");
    double mx[64] = {0}, mt[64] = {0};
    for (long s = 0; s <= steps; s++) {
        if (s % 16 == 0 || s % every == 0) for (int a = 0; a < nt; a++) { double v = cabs(u[tg[a] + K]); if (v > mx[a]) { mx[a] = v; mt[a] = s * dt; } }
        if (s % every == 0) { printf("%.6g", s * dt); for (int a = 0; a < nt; a++) printf(" %.8e", cabs(u[tg[a] + K])); printf("\n"); fflush(stdout); }
        if (s == steps) break;
        rhs(u, k1);
        for (int j = 0; j < N; j++) w[j] = E[j] * (u[j] + dt / 2 * k1[j]);
        rhs(w, k2);
        for (int j = 0; j < N; j++) w[j] = E[j] * u[j] + dt / 2 * k2[j];
        rhs(w, k3);
        for (int j = 0; j < N; j++) w[j] = E2[j] * u[j] + dt * E[j] * k3[j];
        rhs(w, k4);
        for (int j = 0; j < N; j++) u[j] = E2[j] * u[j] + dt / 6 * (E2[j] * k1[j] + 2 * E[j] * (k2[j] + k3[j]) + k4[j]);
    }
    printf("# max:"); for (int a = 0; a < nt; a++) printf(" |u_%d|=%.6e at t=%.6g;", tg[a], mx[a], mt[a]);
    printf("\n# relative drift: mass %.2e energy %.2e\n", mass(u) / m0 - 1, energy(u) / e0 - 1);
    return 0;
}
