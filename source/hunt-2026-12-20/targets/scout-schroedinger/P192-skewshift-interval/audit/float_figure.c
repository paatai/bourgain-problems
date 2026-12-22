/* Audit P192, floating point: j-th eigenvalue of h_{9/2,phi} by bisection with the zero count (decaying solution from S, RK4).
   stdin: lines "phi j";  stdout: "phi j E_j".  Odd j: even eigenfunction, even j: odd eigenfunction.                      */
#include <stdio.h>
#include <math.h>
static int count(double mu, double phi, double e, double S) {
  double k = sqrt(-e), s = S, U = 1, P = -k + mu / (2 * S) * sin(S * S + phi); int Z = 0;
  while (s > 0) {
    double h = 0.10 / (2 * s + 6); if (h > s) h = s;
    double sm = s - h / 2, s1 = s - h, a0 = mu * cos(s * s + phi) - e, am = mu * cos(sm * sm + phi) - e, a1 = mu * cos(s1 * s1 + phi) - e;
    double k1 = -P, l1 = -a0 * U, k2 = -(P + h / 2 * l1), l2 = -am * (U + h / 2 * k1), k3 = -(P + h / 2 * l2), l3 = -am * (U + h / 2 * k2), k4 = -(P + h * l3), l4 = -a1 * (U + h * k3);
    double Un = U + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); P += h / 6 * (l1 + 2 * l2 + 2 * l3 + l4);
    if ((Un < 0) != (U < 0)) Z++;
    if (fabs(Un) + fabs(P) > 1e100) { Un *= 1e-100; P *= 1e-100; }
    U = Un; s = s1;
  }
  return 2 * Z + (U * P > 0);
}
int main(void) {
  double phi; int j;
  while (scanf("%lf %d", &phi, &j) == 2) {
    double lo = -4.6, hi = -1e-4; int it;
    if (count(4.5, phi, hi, 300) < j) { printf("%.6f %d nan\n", phi, j); continue; }
    for (it = 0; it < 26; it++) { double m = it < 12 && hi > -0.02 && lo < 4 * hi ? -sqrt(lo * hi) : (lo + hi) / 2; double S = m < -0.01 ? 60 : (m < -0.002 ? 150 : 300); if (count(4.5, phi, m, S) >= j) hi = m; else lo = m; }
    printf("%.6f %d %.7f\n", phi, j, (lo + hi) / 2);
  }
  return 0;
}
