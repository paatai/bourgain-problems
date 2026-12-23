/* Audit P192, floating point (no proof value).  Number N(phi,e) of eigenvalues of h_{mu,phi} below e < 0 for small |e|, by the zero count
   (Lemma "count" of the paper): decaying solution integrated from S down to 0 with RK4, N = 2Z + (1 if u(0)u'(0) > 0).
   Prints, for every e of a list, the minimum and the maximum of N over a grid of phases.  min = max = k means: e is in a common gap with
   exactly k eigenvalues below, for all phases of the grid.     usage: float_count mu S nphi e1 e2 ...                                   */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define ME 64
int main(int argc, char **argv) {
  double mu = atof(argv[1]), S = atof(argv[2]); int np = atoi(argv[3]), ne = argc - 4, i, j; double e[ME]; int lo[ME], hi[ME]; double plo[ME], phi_hi[ME];
  if (ne > ME) ne = ME;
  for (j = 0; j < ne; j++) { e[j] = atof(argv[4 + j]); lo[j] = 1000; hi[j] = -1; plo[j] = phi_hi[j] = 0; }
  for (i = 0; i < np; i++) {
    double phi = 2 * M_PI * (i + 0.5) / np, u[ME], p[ME], s = S; int Z[ME];
    for (j = 0; j < ne; j++) { double k = sqrt(-e[j]); u[j] = 1; p[j] = -k + mu / (2 * S) * sin(S * S + phi); Z[j] = 0; }
    while (s > 0) {
      double h = 0.12 / (2 * s + 6); if (h > s) h = s;
      double sm = s - h / 2, s1 = s - h, v0 = mu * cos(s * s + phi), vm = mu * cos(sm * sm + phi), v1 = mu * cos(s1 * s1 + phi);
      for (j = 0; j < ne; j++) {                              /* backwards: d/dt = -d/ds */
        double a0 = v0 - e[j], am = vm - e[j], a1 = v1 - e[j], U = u[j], P = p[j];
        double k1 = -P, l1 = -a0 * U, k2 = -(P + h / 2 * l1), l2 = -am * (U + h / 2 * k1), k3 = -(P + h / 2 * l2), l3 = -am * (U + h / 2 * k2);
        double k4 = -(P + h * l3), l4 = -a1 * (U + h * k3);
        double Un = U + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); P += h / 6 * (l1 + 2 * l2 + 2 * l3 + l4);
        if ((Un < 0) != (U < 0)) Z[j]++;
        if (fabs(Un) + fabs(P) > 1e100) { Un *= 1e-100; P *= 1e-100; }
        u[j] = Un; p[j] = P;
      }
      s = s1;
      if (h == 0) break;
    }
    for (j = 0; j < ne; j++) { int N = 2 * Z[j] + (u[j] * p[j] > 0); if (N < lo[j]) { lo[j] = N; plo[j] = phi; } if (N > hi[j]) { hi[j] = N; phi_hi[j] = phi; } }
  }
  printf("mu=%.3f S=%g phases=%d\n", mu, S, np);
  for (j = 0; j < ne; j++) printf("   e=%.6f  N between %d (phi=%.4f) and %d (phi=%.4f)  %s\n", e[j], lo[j], plo[j], hi[j], phi_hi[j], lo[j] == hi[j] ? "COMMON GAP" : "");
  return 0;
}
