/* Audit script a6: direct integration of  i u_t + u_xx = s |u|^4 u  on the circle.  Own code.
 * With the environment variable C7 set:  i u_t + u_xx = (s |u|^4 + C7 |u|^6) u  (test of the part W in section 3).
 * scheme 2: Strang splitting; scheme 4: Yoshida composition (order 4); scheme 9: Lawson (integrating factor) RK4.
 * stdin:  N scheme h T nout s shift nm   then nm lines:  mode re im      (mode = physical frequency n)
 * The computation is done for v with v_{n-shift} = u_n (Galilean invariance), so |v_{n-shift}(t)| = |u_n(t)|.
 * stdout: lines  t  |u_{n_1}| ... |u_{n_nm}|  l1norm_of_all_other_modes  mass  H^2 H^4 H^6 H^8 H^10 norms (physical n)
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
static int N, LG; static cd *tw, *twi; static int *rev;
static void fftinit(void) {
  tw = malloc(sizeof(cd) * N); twi = malloc(sizeof(cd) * N); rev = malloc(sizeof(int) * N);
  for (LG = 0; (1 << LG) < N; LG++);
  for (int i = 0; i < N; i++) { int r = 0; for (int b = 0; b < LG; b++) if (i >> b & 1) r |= 1 << (LG - 1 - b); rev[i] = r; }
  int o = 0; for (int len = 2; len <= N; len <<= 1) for (int k = 0; k < len / 2; k++) { tw[o] = cexp(-2 * M_PI * I * k / len); twi[o] = conj(tw[o]); o++; }
}
static void fft(cd *a, int inv) {
  for (int i = 0; i < N; i++) if (rev[i] > i) { cd t = a[i]; a[i] = a[rev[i]]; a[rev[i]] = t; }
  const cd *w = inv ? twi : tw; int o = 0;
  for (int len = 2; len <= N; len <<= 1) { int h = len / 2;
    for (int i = 0; i < N; i += len) for (int k = 0; k < h; k++) {
      double wr = creal(w[o + k]), wi = cimag(w[o + k]); double xr = creal(a[i + k + h]), xi = cimag(a[i + k + h]);
      double tr = wr * xr - wi * xi, ti = wr * xi + wi * xr; double ur = creal(a[i + k]), ui = cimag(a[i + k]);
      a[i + k] = (ur + tr) + I * (ui + ti); a[i + k + h] = (ur - tr) + I * (ui - ti); }
    o += h; }
}
static double s, c7 = 0;
static void nlphase(cd *x, double h) { /* u -> u exp(-i s |u|^4 h) */
  for (int j = 0; j < N; j++) { double r = creal(x[j]), q = cimag(x[j]); double p = r * r + q * q; double th = -(s + c7 * p) * p * p * h;
    double c, sn; if (fabs(th) < 0.01) { double t2 = th * th; c = 1 - t2 / 2 * (1 - t2 / 12 * (1 - t2 / 30)); sn = th * (1 - t2 / 6 * (1 - t2 / 20 * (1 - t2 / 42))); } else { c = cos(th); sn = sin(th); }
    x[j] = (r * c - q * sn) + I * (r * sn + q * c); }
}
int main(void) {
  int scheme, nout, nm, shift; double h, T;
  if (scanf("%d %d %lf %lf %d %lf %d %d", &N, &scheme, &h, &T, &nout, &s, &shift, &nm) != 8) return 1;
  if (getenv("C7")) c7 = atof(getenv("C7"));
  fftinit(); int *md = malloc(sizeof(int) * nm); cd *v = calloc(N, sizeof(cd));
  double *k2 = malloc(sizeof(double) * N); int *fr = malloc(sizeof(int) * N);
  for (int j = 0; j < N; j++) { fr[j] = j < N / 2 ? j : j - N; k2[j] = (double)fr[j] * fr[j]; }
  char *isin = calloc(N, 1);
  for (int i = 0; i < nm; i++) { double a, b; if (scanf("%d %lf %lf", &md[i], &a, &b) != 3) return 1; int j = ((md[i] - shift) % N + N) % N; v[j] = a + I * b; isin[j] = 1; }
  long nst = (long)ceil(T / h); h = T / nst; long every = nst / nout; if (every < 1) every = 1; nst = every * nout; h = T / nst;
  int ns = scheme == 4 ? 3 : 1; double g1 = 1 / (2 - cbrt(2.0)), g0 = 1 - 2 * g1; double gam[3] = {g1, g0, g1}; if (scheme == 2) gam[0] = 1;
  /* v: Fourier coefficients */
  cd *E[4]; for (int q = 0; q < 4; q++) E[q] = malloc(sizeof(cd) * N);
  for (int j = 0; j < N; j++) { /* linear half steps merged */
    if (scheme == 2) { E[0][j] = cexp(-I * k2[j] * h / 2); E[1][j] = cexp(-I * k2[j] * h); }
    if (scheme == 4) { E[0][j] = cexp(-I * k2[j] * h * gam[0] / 2); E[1][j] = cexp(-I * k2[j] * h * (gam[0] + gam[1]) / 2); E[2][j] = cexp(-I * k2[j] * h * gam[0]); }
    if (scheme == 9) { E[0][j] = cexp(-I * k2[j] * h / 2); E[1][j] = cexp(-I * k2[j] * h); } }
  cd *x = malloc(sizeof(cd) * N), *k[4], *y = malloc(sizeof(cd) * N); for (int q = 0; q < 4; q++) k[q] = malloc(sizeof(cd) * N);
  for (long st = 0;; st++) {
    if (st % every == 0) {
      printf("%.10g", st * h); for (int i = 0; i < nm; i++) printf(" %.12g", cabs(v[((md[i] - shift) % N + N) % N]));
      double oth = 0, mass = 0, H[5] = {0}; for (int j = 0; j < N; j++) { double a = cabs(v[j]); if (!isin[j]) oth += a; mass += a * a; double w = 1 + pow((double)(fr[j] + shift), 2); for (int q = 0; q < 5; q++) H[q] += pow(w, 2 * (q + 1)) * a * a; }
      printf(" %.6g %.15g", oth, mass); for (int q = 0; q < 5; q++) printf(" %.10g", sqrt(H[q])); printf("\n"); fflush(stdout); }
    if (st == nst) break;
    if (scheme == 2 || scheme == 4) {
      for (int j = 0; j < N; j++) v[j] *= E[0][j];
      for (int q = 0; q < ns; q++) { for (int j = 0; j < N; j++) x[j] = v[j]; fft(x, 1); nlphase(x, gam[q] * h); fft(x, 0);
        cd *e = (scheme == 2 || q == 2) ? E[0] : E[1]; double in = 1.0 / N; for (int j = 0; j < N; j++) v[j] = x[j] * in * e[j]; }
    } else { /* Lawson RK4 for w = e^{i k2 t} v on one step; f(v) = -i s |v|^4 v */
      #define F(src, dst) do { for (int j = 0; j < N; j++) x[j] = (src)[j]; fft(x, 1); for (int j = 0; j < N; j++) { double p = creal(x[j]) * creal(x[j]) + cimag(x[j]) * cimag(x[j]); x[j] *= -I * (s + c7 * p) * p * p; } fft(x, 0); for (int j = 0; j < N; j++) (dst)[j] = x[j] / N; } while (0)
      F(v, k[0]); for (int j = 0; j < N; j++) y[j] = E[0][j] * (v[j] + h / 2 * k[0][j]);
      F(y, k[1]); for (int j = 0; j < N; j++) y[j] = E[0][j] * v[j] + h / 2 * k[1][j];
      F(y, k[2]); for (int j = 0; j < N; j++) y[j] = E[1][j] * v[j] + h * E[0][j] * k[2][j];
      F(y, k[3]); for (int j = 0; j < N; j++) v[j] = E[1][j] * v[j] + h / 6 * (E[1][j] * k[0][j] + 2 * E[0][j] * (k[1][j] + k[2][j]) + k[3][j]);
    }
  }
  return 0;
}
