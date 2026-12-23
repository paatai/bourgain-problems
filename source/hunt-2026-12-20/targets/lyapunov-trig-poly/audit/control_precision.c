/* Audit: positive control v = g(Tx) + 1/g(x), g = exp(cos 2 pi x), T x = 2x, where L(0) = 0 exactly
   (Bjerkloev, CMP 379 (2020), p. 354).  In double precision a direct computation at E = 0 returns about 0.026.
   This program shows that the value is a rounding effect of size const/log(1/eps): it repeats the computation in
   double, long double and __float128 with the same orbit, and at E = -10^-k.
   build: gcc -O2 control_precision.c -lm        usage: ./a.out N                                          */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t st;
static uint64_t rnd(void) { uint64_t y = (st += 0x9e3779b97f4a7c15ULL); y = (y ^ (y >> 30)) * 0xbf58476d1ce4e5b9ULL;
  y = (y ^ (y >> 27)) * 0x94d049bb133111ebULL; return y ^ (y >> 31); }
#define RUN(NAME, REAL) \
static double NAME(long N, double E) { \
  st = 4711; uint64_t X = rnd(); REAL p = 0.8, q = -0.6; double S = 0; \
  double g = exp(cos(2 * M_PI * ldexp((double)X, -64))); \
  for (long n = 1; n <= N; n++) { \
    X = (X << 1) | (rnd() >> 63); double h = exp(cos(2 * M_PI * ldexp((double)X, -64))); \
    REAL v = (REAL)h + (REAL)1 / (REAL)g; REAL w = ((REAL)E - v) * p - q; q = p; p = w; g = h; \
    if (n % 16 == 0) { double r = sqrt((double)(p * p + q * q)); S += log(r); p /= r; q /= r; } } \
  return S / N; }
RUN(run_d, double)
RUN(run_l, long double)
RUN(run_q, __float128)
int main(int c, char **v) {
  long N = (long)atof(v[1]);
  double a = run_d(N, 0), b = run_l(N, 0), d = run_q(N, 0);
  printf("E = 0, N = %ld\n double      L = %.5f   L*log(1/eps) = %.3f   (eps = 2^-53)\n", N, a, a * 53 * M_LN2);
  printf(" long double L = %.5f   L*log(1/eps) = %.3f   (eps = 2^-64)\n", b, b * 64 * M_LN2);
  printf(" __float128  L = %.5f   L*log(1/eps) = %.3f   (eps = 2^-113)\n", d, d * 113 * M_LN2);
  for (int k = 2; k <= 28; k += (k < 12 ? 2 : 4)) { double L = run_q(N / 2, -pow(10, -k)); printf(" __float128  E = -1e-%02d  L = %.5f   L*log(1/|E|) = %.3f\n", k, L, L * k * M_LN10); }
}
