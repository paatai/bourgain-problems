/* library for search_small.py: L for one f and one E, fixed seed (common random numbers), forward orbit */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
static uint64_t st;
static inline uint64_t rnd(void) { uint64_t y = (st += 0x9e3779b97f4a7c15ULL); y = (y ^ (y >> 30)) * 0xbf58476d1ce4e5b9ULL;
  y = (y ^ (y >> 27)) * 0x94d049bb133111ebULL; return y ^ (y >> 31); }
/* tables of cos, sin along the orbit are kept between calls */
static double *C = 0, *S = 0; static long NN = 0;
void prepare(int K, long N, uint64_t seed) {
  C = realloc(C, N * sizeof(double)); S = realloc(S, N * sizeof(double)); NN = N; st = seed;
  uint64_t M = 1; while (M <= (UINT64_C(1) << 63) / K) M *= K;
  uint64_t top = M / K, X = rnd() % M; double sc = 1.0 / (double)M;
  for (long n = 0; n < N; n++) { double x = X * sc; C[n] = cos(2 * M_PI * x); S[n] = sin(2 * M_PI * x); X = (X % top) * K + rnd() % K; }
}
double lyap(int D, const double *a, const double *b, double E) {
  double p = 0.8, q = -0.6, T = 0;
  for (long n = 0; n < NN; n++) {
    double c1 = C[n], s1 = S[n], c = 1, t = 0, f = 0;
    for (int j = 0; j < D; j++) { double cn = c * c1 - t * s1; t = c * s1 + t * c1; c = cn; f += a[j] * c + b[j] * t; }
    double w = (E - f) * p - q; q = p; p = w;
    if ((n & 15) == 15) { double r2 = p * p + q * q, r = 1 / sqrt(r2); T += 0.5 * log(r2); p *= r; q *= r; }
  }
  return T / NN;
}
