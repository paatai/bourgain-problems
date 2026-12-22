/* Audit of P192, floating point (no proof value).  Band edges of the full operator H for alpha = P/N, J = |P q - p N| >= 1 (J wells in
   one period), and the x for which H is N-periodic.  Independent check of Table 1 of the paper.  No eigenvalue solver: transfer matrix over one period.
   For L+V:  psi(n+1) = (2 + V(n) - E) psi(n) - psi(n-1).   D(E) = trace over one period, c(E) = number of sign changes of the solution
   with psi(0) = 0, psi(1) = 1 in one period (= number of Dirichlet eigenvalues of the sites 1..N-1 below E).
   |D| <= 2: E is in band 2c'+... , more exactly the index
       idx = 2c+1 if |D| <= 2,   4*round(c/2 up to pairs {1,2},{3,4}) if D > 2,   2 + 4*(c/2) if D < -2
   is the number of passed band edges.  Top of band 2J = sup{idx <= 4J-1}, bottom of band 2J+1 = inf{idx >= 4J+1}; found by bisection for
   each y.  Printed: t2 = maximum over y of the top of band 2J, b3 = minimum over y of the bottom of band 2J+1, in units of pi eps.
   gcc -O3 -march=native -o /tmp/p192_bands lattice_bands.c -lm ;  usage: p192_bands P N p q mu Ny                                     */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static long N; static double *V;
static int idx(double E) {
  double a0 = 1, a1 = 0, b0 = 0, b1 = 1, D; long n, c = 0;      /* a: (psi(0),psi(1)) = (1,0);  b: (0,1) */
  for (n = 1; n <= N; n++) {
    double w = 2 + V[n % N] - E, a2 = w * a1 - a0, b2 = w * b1 - b0;
    if (n < N) c += (b2 < 0) != (b1 < 0);
    a0 = a1; a1 = a2; b0 = b1; b1 = b2;
  }
  D = a0 + b1;                                                   /* (psi(N),psi(N+1)) = M (psi(0),psi(1)), trace = a0 + b1 */
  if (fabs(D) <= 2) return 2 * c + 1;
  if (D > 2) return 4 * ((c + 1) / 2);
  return 2 + 4 * (c / 2);
}
int main(int argc, char **argv) {
  long P = atol(argv[1]), p = atol(argv[3]), q = atol(argv[4]); N = atol(argv[2]);
  double mu = atof(argv[5]); int Ny = atoi(argv[6]), i, k; long n;
  long J = labs(P * q - p * N); if (J < 1) return 1;
  double eps = (double)J / ((double)q * N), pe = M_PI * eps, lam = M_PI * mu * sqrt((double)q) * eps, top = -1e9, bot = 1e9;
  V = malloc(N * sizeof(double)); double *ph = malloc(N * sizeof(double));
  /* theta_n = y + n x + n(n-1)P/(2N); N-periodic iff N x + N(N-1)P/(2N) is an integer:  x = -(N-1)P/(2N) */
  for (n = 0; n < N; n++) { /* n x + n(n-1)P/(2N) = n (n-N) P/(2N) */
    __int128 a = (__int128)n * (n - N) * P, m = 2 * N; long r = (long)(((a % m) + m) % m); ph[n] = (double)r / (double)m; }
  double ytop = 0, ybot = 0;
  for (i = 0; i < Ny; i++) {
    double y = (i + 0.5) / Ny, lo, hi;
    for (n = 0; n < N; n++) V[n] = lam * cos(2 * M_PI * (y + ph[n]));
    lo = -6; hi = 0; for (k = 0; k < 34; k++) { double m = (lo + hi) / 2; if (idx(m * pe) <= 4 * J - 1) lo = m; else hi = m; } if (lo > top) { top = lo; ytop = y; }
    lo = -6; hi = 0.5; for (k = 0; k < 34; k++) { double m = (lo + hi) / 2; if (idx(m * pe) >= 4 * J + 1) hi = m; else lo = m; } if (hi < bot) { bot = hi; ybot = y; }
  }
  printf("alpha=%ld/%ld p/q=%ld/%ld J=%ld mu=%.3f eta=%.6f lam=%.6f Ny=%d: t2=%.6f (y=%.4f)  b3=%.6f (y=%.4f)  %s\n", P, N, p, q, J, mu, J * (double)q / N, lam, Ny, top, ytop, bot, ybot, top < bot ? "GAP" : "no gap");
  return 0;
}
