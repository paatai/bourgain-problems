/* Audit: Lyapunov exponents over a hyperbolic toral automorphism, model (1.2) of the source.
   u_{n+1} + u_{n-1} + lambda f(A^n x) u_n = E u_n,  A = [[a,b],[c,d]] in SL_2(Z), f = sum_j c_j cos(2 pi (k_j x_1 + l_j x_2)).
   Orbits are exact: x in (Z/P)^2, P = 2^61 - 1; the program checks that the orbit does not close during the run.
   Independent of the authors' scripts (other prime, C, several energies at once).  No rigour.
   usage: toral_lyap a b c d N seed lambda E0 dE NE  c1 k1 l1  c2 k2 l2 ...
     NE > 0: energies E0 + i dE;   NE < 0: energies E0, E0 +- 10^-1, ..., E0 +- 10^-|NE| (dE ignored)            */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned __int128 u128;
typedef __int128 i128;
static const int64_t P = ((int64_t)1 << 61) - 1;
static uint64_t st;
static uint64_t rnd(void) { uint64_t y = (st += 0x9e3779b97f4a7c15ULL); y = (y ^ (y >> 30)) * 0xbf58476d1ce4e5b9ULL;
  y = (y ^ (y >> 27)) * 0x94d049bb133111ebULL; return y ^ (y >> 31); }
static inline int64_t red(i128 z) { int64_t r = (int64_t)(z % P); return r < 0 ? r + P : r; }
int main(int argc, char **v) {
  if (argc < 14) return 1;
  long A[4]; for (int i = 0; i < 4; i++) A[i] = atol(v[1 + i]);
  if (A[0] * A[3] - A[1] * A[2] != 1 || labs(A[0] + A[3]) < 3) { puts("A is not hyperbolic in SL_2(Z)"); return 1; }
  long N = (long)atof(v[5]); st = strtoull(v[6], 0, 10);
  double lam = atof(v[7]), E0 = atof(v[8]), dE = atof(v[9]); int NE = atoi(v[10]);
  int m = (argc - 11) / 3; double c[2000]; long k[2000], l[2000];
  for (int j = 0; j < m; j++) { c[j] = atof(v[11 + 3 * j]); k[j] = atol(v[12 + 3 * j]); l[j] = atol(v[13 + 3 * j]); }
  double E[128]; int n1 = 0;
  if (NE > 0) for (; n1 < NE; n1++) E[n1] = E0 + n1 * dE;
  else { E[n1++] = E0; for (int i = 1; i <= -NE; i++) { E[n1++] = E0 - pow(10, -i); E[n1++] = E0 + pow(10, -i); } }
  int64_t x = rnd() % P, y = rnd() % P, x0 = x, y0 = y;
  double p[128], q[128], S[128] = {0}, S2[128] = {0}, blk[128] = {0};
  for (int i = 0; i < n1; i++) { p[i] = 0.8; q[i] = -0.6; }
  const long B = 1L << 16; long nb = 0; int closed = 0;
  for (long n = 1; n <= N; n++) {
    double f = 0;
    for (int j = 0; j < m; j++) f += c[j] * cos(2 * M_PI * ((double)red((i128)k[j] * x + (i128)l[j] * y) / (double)P));
    f *= lam;
    for (int i = 0; i < n1; i++) { double w = (E[i] - f) * p[i] - q[i]; q[i] = p[i]; p[i] = w; }
    int64_t xn = red((i128)A[0] * x + (i128)A[1] * y), yn = red((i128)A[2] * x + (i128)A[3] * y);
    x = xn; y = yn; if (x == x0 && y == y0) closed = 1;
    if (n % 8 == 0) for (int i = 0; i < n1; i++) { double r2 = p[i] * p[i] + q[i] * q[i], r = 1 / sqrt(r2); blk[i] += 0.5 * log(r2); p[i] *= r; q[i] *= r; }
    if (n % B == 0) { nb++; for (int i = 0; i < n1; i++) { double L = blk[i] / B; S[i] += L; S2[i] += L * L; blk[i] = 0; } }
  }
  if (closed) puts("WARNING: the orbit closed");
  for (int i = 0; i < n1; i++) { double L = S[i] / nb, sd = sqrt((S2[i] / nb - L * L) / (nb - 1)); printf("  E=%.8f L=%.6f +- %.6f\n", E[i], L, sd); }
  return 0;
}
