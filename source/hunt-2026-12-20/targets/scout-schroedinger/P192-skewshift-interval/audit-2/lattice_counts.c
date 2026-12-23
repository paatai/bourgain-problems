/* Audit 2 of P192 (many gaps): the program audit/lattice_ids.c of the first audit, only the output format is changed. Compile with -DMU=4.0 or -DMU=4.5.
   Floating point test of the full operator  H = psi(n+1)+psi(n-1)+lam cos(2 pi (y+n x+n(n-1) alpha/2)) psi(n)  on a box
   of N sites (Dirichlet), N up to 1e9.  Own code, unrelated to the author's dense matrices.
   All phases are computed exactly mod 1 in 64-bit integers: alpha = p/q + eps rounded to a multiple of 2^-64, so alpha is a dyadic
   rational with denominator ~ 2^63 and behaves as an irrational number on the box; the orbit visits all (x,y).
   Number of eigenvalues below E = number of negative pivots d_n = V_n - E - 1/d_{n-1} (Sturm).
   With E = -2 + pi eps e the theorem predicts that the count is constant for e in [-0.077,-0.073] (up to 2 states at the box ends)
   and the gap labelling predicts count/N = 2 q eps there.
   usage: lattice_ids p q eta N x0 y0 e1 e2 ...        eps = eta/q^2 (sign allowed), lam = MU pi sqrt(q) |eps|, MU = 9/2 by default  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
#define TB 16
#ifndef MU
#define MU 4.5      /* mu = lam/(pi sqrt(q) |eps|); 9/2 in Theorem 1; other values with -DMU=... */
#endif
static double tabc[1 << TB], tabs[1 << TB];
int main(int argc, char **argv) {
  long p = atol(argv[1]), q = atol(argv[2]); double eta = atof(argv[3]); double N = atof(argv[4]);
  double x0 = atof(argv[5]), y0 = atof(argv[6]); int ne = argc - 7, k; double e[64], E[64], d[64]; long cnt[64];
  double eps = eta / ((double)q * q); const double PI = 3.14159265358979323846;
  u128 one = (u128)1 << 64; uint64_t aq = (uint64_t)((one * (u128)p + q / 2) / q);            /* p/q in units 2^-64, error 2^-65 */
  int64_t ae = (int64_t)llround(ldexp(eps, 64) * 1.0); uint64_t a = aq + (uint64_t)ae;
  double epsr = (double)(int64_t)(a - aq) * 0x1p-64, ab = fabs(epsr), lam = MU * PI * sqrt((double)q) * ab;
  uint64_t x = (uint64_t)(x0 * 18446744073709551616.0), y = (uint64_t)(y0 * 18446744073709551616.0); long n, i, L = (long)N;
  for (i = 0; i < (1 << TB); i++) { double t = 2 * PI * i / (1 << TB); tabc[i] = cos(t); tabs[i] = sin(t); }
  for (k = 0; k < ne; k++) { e[k] = atof(argv[7 + k]); E[k] = PI * ab * e[k]; cnt[k] = 0; d[k] = 1e300; }     /* E measured from -2 */
  /* phase at site n: y_n = y + n x + n(n-1)a/2:  y_{n+1} = y_n + x_n , x_{n+1} = x_n + a  (mod 1, exact) */
  for (n = 0; n < L; n++) {
    double dt = (double)(y & (((uint64_t)1 << (64 - TB)) - 1)) * 0x1p-64 * 2 * PI; uint32_t ix = y >> (64 - TB);
    double c = 1 - dt * dt * 0.5, s = dt - dt * dt * dt / 6, V = lam * (tabc[ix] * c - tabs[ix] * s);
    for (k = 0; k < ne; k++) { double v = V - E[k] + 2 - 1 / d[k]; if (v == 0) v = 1e-300; cnt[k] += v < 0; d[k] = v; }
    y += x; x += a;
  }
  printf("p/q=%ld/%ld eta=%.3g eps=%.6e lam=%.6e N=%.3g passages N q eps=%.1f  MU=%.3g\n", p, q, eta, epsr, lam, N, N * q * ab, (double)MU);
  for (k = 0; k < ne; k++) printf("   e=%.4e count=%ld  count/(q eps N)=%.6f\n", e[k], cnt[k], cnt[k] / (q * ab * N));
  return 0;
}
