/* Original operator, exact phases mod 2^-64.  gcc -O3 -march=native -ffast-math -o x5_operator x5_operator.c -lm
   psi(n+1) = (E - lam cos(2 pi theta_n + i tau)) psi(n) - psi(n-1), theta_n = y + n x + n(n-1)/2 alpha.
   mode "grow": growth of a vector over Ncell cells, mean over NY equidistant y at fixed x (first cell discarded).
   mode "cell": matrix of the cell C_K in the interaction picture for NY values of y; prints log|entries|, args.      */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define NY 16
typedef uint64_t u64; typedef __int128 i128; typedef unsigned __int128 u128;
static double TC[4096], TS[4096];
static const double TWO64 = 18446744073709551616.0;
static inline void sc(u64 t, double *c, double *s) {           /* cos, sin of 2 pi t/2^64 */
  unsigned k = (unsigned)(t >> 52); double r = (double)(t & 0xFFFFFFFFFFFFFULL) * (2 * M_PI / TWO64), r2 = r * r;
  double cr = 1 - r2 * (0.5 - r2 * (1. / 24 - r2 / 720)), sr = r * (1 - r2 * (1. / 6 - r2 * (1. / 120 - r2 / 5040)));
  *c = TC[k] * cr - TS[k] * sr; *s = TS[k] * cr + TC[k] * sr; }
static u64 frac64(long double v) { v -= floorl(v); return (u64)(v * 18446744073709551616.0L); }
int main(int ac, char **av) {
  if (ac < 11) { fprintf(stderr, "mode q p eps kap_frac A tau x0 Ncell seed\n"); return 1; }
  for (int k = 0; k < 4096; k++) { TC[k] = cos(2 * M_PI * k / 4096); TS[k] = sin(2 * M_PI * k / 4096); }
  int cellmode = !strcmp(av[1], "cell"); u64 q = strtoull(av[2], 0, 10), p = strtoull(av[3], 0, 10); long double eps = strtold(av[4], 0);
  long double kf = strtold(av[5], 0);                 /* kappa/(2 pi) in (0,1/2) */
  double A = atof(av[6]), tau = atof(av[7]); long double x0 = strtold(av[8], 0); int Ncell = atoi(av[9]); srand48(atoi(av[10]));
  /* alpha = p/q + eps rounded to 2^-64; true eps recomputed from the rounded alpha */
  u64 pq = (u64)(((u128)p << 64) / q), al = pq + (u64)(eps * 18446744073709551616.0L);
  long double epst = ((long double)(al - pq) - (long double)((((u128)p << 64) % q)) / q) / 18446744073709551616.0L;
  u64 ki = frac64(kf), xi = frac64(x0); double kap = 2 * M_PI * (double)ki / TWO64, E = 2 * cos(kap);
  double lam = A * sqrt((double)(q * epst)), s = A / (2 * sin(kap)); long double ell = 1.0L / (q * epst);
  /* cells: c_K = 1/2 - (xi+K)/(q eps), xi = q x + (q-1)p/2 */
  long double XI = (long double)q * ((long double)xi / 18446744073709551616.0L) + (long double)((q - 1) * p) / 2;
  long K0 = cellmode ? Ncell : (long)floorl(-XI) ; long double cK = 0.5L - (XI + K0) / (q * epst);
  int64_t n0 = (int64_t)floorl(cK - ell / 2) + 1, n1;   /* first integer in (c-ell/2, c+ell/2] */
  n1 = cellmode ? (int64_t)floorl(cK + ell / 2) : (int64_t)floorl(cK + ell / 2 + (Ncell - 1) * ell);
  double yo = drand48(), cy[NY], sy[NY], ch = cosh(tau), sh = sinh(tau);
  for (int j = 0; j < NY; j++) { double y = (j + yo) / NY; cy[j] = cos(2 * M_PI * y); sy[j] = sin(2 * M_PI * y); }
  int nv = cellmode ? 2 : 1; static double ar[2][NY], ai[2][NY], br[2][NY], bi[2][NY], lg[2][NY], tot[NY]; double first = 0;
  /* start at m = n0-1, n0 : u_{n0-1} = e_v,  psi(m) = e^{+-i kap m} */
  for (int v = 0; v < nv; v++) for (int j = 0; j < NY; j++) { double c, S; sc((u64)(n0 - 1) * ki, &c, &S); br[v][j] = c; bi[v][j] = v ? -S : S;
    sc((u64)n0 * ki, &c, &S); ar[v][j] = c; ai[v][j] = v ? -S : S; lg[v][j] = 0; }
  /* theta_n at n0 */
  u128 nn = (i128)n0 * (n0 - 1) / 2; u64 th = (u64)n0 * xi + (u64)nn * al, dth = xi + (u64)n0 * al; int64_t cellend = (int64_t)floorl(cK + ell / 2); int cellno = 0;
  double sumfirst[NY] = {0};
  for (int64_t n = n0; n <= n1; n++) {
    double c, S; sc(th, &c, &S); th += dth; dth += al;
    double vr[NY], vi[NY];
    for (int j = 0; j < NY; j++) { double C = c * cy[j] - S * sy[j], Z = S * cy[j] + c * sy[j]; vr[j] = E - lam * C * ch; vi[j] = lam * Z * sh; }
    for (int v = 0; v < nv; v++) for (int j = 0; j < NY; j++) { double r = vr[j] * ar[v][j] - vi[j] * ai[v][j] - br[v][j], i = vr[j] * ai[v][j] + vi[j] * ar[v][j] - bi[v][j];
      br[v][j] = ar[v][j]; bi[v][j] = ai[v][j]; ar[v][j] = r; ai[v][j] = i; }
    if ((n & 0x3FFF) == 0 || n == n1 || n == cellend) for (int v = 0; v < nv; v++) for (int j = 0; j < NY; j++) {
      double f = sqrt(ar[v][j] * ar[v][j] + ai[v][j] * ai[v][j] + br[v][j] * br[v][j] + bi[v][j] * bi[v][j]);
      ar[v][j] /= f; ai[v][j] /= f; br[v][j] /= f; bi[v][j] /= f; lg[v][j] += log(f); }
    if (n == cellend) { if (cellno == 0) for (int j = 0; j < NY; j++) sumfirst[j] = lg[0][j]; cellno++; cellend = (int64_t)floorl(cK + ell / 2 + cellno * ell); } }
  if (!cellmode) { double m = 0, m2 = 0; for (int j = 0; j < NY; j++) { double g = (lg[0][j] - sumfirst[j]) / (Ncell - 1); m += g; m2 += g * g; } m /= NY; m2 = m2 / NY - m * m;
    printf("%.10f %.10f %.6e %.6f %.6f %.4f %.4f\n", E, s, (double)epst, m, m - s * s / 4, sqrt(m2 / (NY - 1)), s * s * sqrt((double)(q * epst))); }
  else { printf("# E s eps ell c_K: %.12f %.10f %.17e %.6f %.9f\n", E, s, (double)epst, (double)ell, (double)cK);
    for (int j = 0; j < NY; j++) { /* psi(n1+1)=a, psi(n1)=b -> (A,B): psi(m)=A e^{i kap m}+B e^{-i kap m} */
      printf("%.12f", (j + yo) / NY); for (int v = 0; v < 2; v++) { double c1, s1, c0, s0; sc((u64)(n1 + 1) * ki, &c1, &s1); sc((u64)n1 * ki, &c0, &s0);
        /* A = (a e^{-i k n1} - b e^{-i k (n1+1)})/(2i sin k), B = -(a e^{i k n1} - b e^{i k (n1+1)})/(2 i sin k) */
        double a_r = ar[v][j], a_i = ai[v][j], b_r = br[v][j], b_i = bi[v][j];
        double nr = a_r * c0 + a_i * s0 - b_r * c1 - b_i * s1, ni = a_i * c0 - a_r * s0 - b_i * c1 + b_r * s1; double d = 2 * sin(kap);
        double Ar = ni / d, Ai = -nr / d; double mr = a_r * c0 - a_i * s0 - b_r * c1 + b_i * s1, mi = a_i * c0 + a_r * s0 - b_i * c1 - b_r * s1; double Br = -mi / d, Bi = mr / d;
        printf(" %.8f %.8f %.8f %.8f", lg[v][j] + .5 * log(Ar * Ar + Ai * Ai), atan2(Ai, Ar), lg[v][j] + .5 * log(Br * Br + Bi * Bi), atan2(Bi, Br)); }
      printf("\n"); } }
  return 0; }
