/* Audit: Lyapunov exponents L(E) of A_E(x) = [[E-f(x),-1],[1,0]] over x -> Kx, Lebesgue measure.

   Independent of scripts/crit.c and scripts/lyap.py: FORWARD orbit, integer arithmetic for the orbit
   (x = X/K^m, X an m-digit integer in base K, the shift is exact, a fresh random last digit each step),
   column vectors, other generator (xoshiro256**), error from block means.  No rigour.

   usage: lyap_audit K N seed E0 dE NE mode params...
     mode p a1 b1 a2 b2 ...    f = sum_j a_j cos(2 pi j x) + b_j sin(2 pi j x)
     mode e a1 b1 a2 b2 ...    f = exp(phi(Kx)) + exp(-phi(x)), phi the trigonometric polynomial
     mode s                    f = -1,0,1 on [0,1/4),[1/4,3/4),[3/4,1)   (K = 2)
   prints E, L, standard error; last line: the minimum over the energies                                     */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define MAXE 256
#define MAXD 32
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) {
  uint64_t r = rotl(s[1] * 5, 7) * 9, t = s[1] << 17;
  s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
  return r;
}
static void seed(uint64_t z) {
  for (int i = 0; i < 4; i++) {
    z += 0x9e3779b97f4a7c15ULL;
    uint64_t y = z;
    y = (y ^ (y >> 30)) * 0xbf58476d1ce4e5b9ULL;
    y = (y ^ (y >> 27)) * 0x94d049bb133111ebULL;
    s[i] = y ^ (y >> 31);
  }
}
static int D;
static double a[MAXD], b[MAXD];
static double poly(double x) {
  double c1 = cos(2 * M_PI * x), s1 = sin(2 * M_PI * x), c = 1, t = 0, r = 0;
  for (int j = 0; j < D; j++) {
    double cn = c * c1 - t * s1, tn = c * s1 + t * c1;
    c = cn; t = tn;
    r += a[j] * c + b[j] * t;
  }
  return r;
}
int main(int argc, char **argv) {
  if (argc < 8) return 1;
  int K = atoi(argv[1]);
  long N = (long)atof(argv[2]);
  seed(strtoull(argv[3], 0, 10));
  double E0 = atof(argv[4]), dE = atof(argv[5]);
  int NE = atoi(argv[6]);
  char mode = argv[7][0];
  if (NE > MAXE) return 1;
  for (int i = 8; i < argc; i++) { if ((i - 8) % 2 == 0) a[(i - 8) / 2] = atof(argv[i]); else b[(i - 8) / 2] = atof(argv[i]); }
  D = (argc - 8 + 1) / 2;
  uint64_t M = 1; int m = 0;
  while (M <= (UINT64_C(1) << 63) / K) { M *= K; m++; }
  uint64_t top = M / K, X = 0;
  for (int i = 0; i < m; i++) X = X * K + rnd() % K;
  double scale = 1.0 / (double)M;
  static double v0[MAXE], v1[MAXE], S[MAXE], S2[MAXE], blk[MAXE], E[MAXE];
  for (int i = 0; i < NE; i++) { E[i] = E0 + dE * i; v0[i] = 0.8; v1[i] = -0.6; }
  const long B = 1L << 18; long nb = 0;
  double fnext = 0, phi = 0, phin = 0;
  if (mode == 'e') phi = poly(X * scale);
  for (long n = 1; n <= N; n++) {
    double x = X * scale, f;
    uint64_t Y = (X % top) * K + rnd() % K;
    if (mode == 'p') f = poly(x);
    else if (mode == 'e') { phin = poly(Y * scale); f = exp(phin) + exp(-phi); phi = phin; }
    else f = x < 0.25 ? -1 : (x < 0.75 ? 0 : 1);
    X = Y;
    for (int i = 0; i < NE; i++) { double w = (E[i] - f) * v0[i] - v1[i]; v1[i] = v0[i]; v0[i] = w; }
    if (n % 16 == 0) for (int i = 0; i < NE; i++) {
      double r2 = v0[i] * v0[i] + v1[i] * v1[i], r = 1 / sqrt(r2);
      blk[i] += 0.5 * log(r2); v0[i] *= r; v1[i] *= r;
    }
    if (n % B == 0) { nb++; for (int i = 0; i < NE; i++) { double l = blk[i] / B; S[i] += l; S2[i] += l * l; blk[i] = 0; } }
  }
  (void)fnext;
  int im = 0; double Lm = 1e9, em = 0;
  for (int i = 0; i < NE; i++) {
    double L = S[i] / nb, sd = sqrt((S2[i] / nb - L * L) / (nb - 1));
    printf("E=%.5f L=%.7f +- %.7f\n", E[i], L, sd);
    if (L < Lm) { Lm = L; im = i; em = sd; }
  }
  printf("min over E: L=%.7f +- %.7f at E=%.5f   (L=%.3e +- %.1e)\n", Lm, em, E[im], Lm, em);
  return 0;
}
