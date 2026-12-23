/* Audit 2 of P192, floating point (no proof): the eigenvalues -k^2 of h_{mu,phi} = -d^2/ds^2 + mu cos(s^2+phi), for the check of Figure 1 (right) of the paper.
   Input lines on stdin: parity (0 even, 1 odd), index m = 1,2,3 within the parity, phi, value |E| of the figure.
   The number of eigenvalues of one parity below -k^2 is the number of zeros of the even (odd) solution in (0,infinity).
   Method: Magnus integrator of order 4 (own program), zeros counted up to L = 12/k + 10; bisection in log k.
   Output: parity m phi |E| of the figure, |E| computed, relative difference.   gcc -O2 -o figure_check figure_check.c -lm ; ./figure_check mu < list */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double mu;
static long zeros(int par, double phi, double k)
{
    double k2 = k * k, L = 12 / k + 10, y = par ? 0 : 1, p = par ? 1 : 0, s = 0; long z = 0; const double g = sqrt(3) / 6;
    while (s < L) {
        double H = 0.12 / (1 + s); if (H > 0.01) H = 0.01;
        double s1 = s + H * (0.5 - g), s2 = s + H * (0.5 + g), q1 = mu * cos(s1 * s1 + phi) + k2, q2 = mu * cos(s2 * s2 + phi) + k2;
        double b = H * (q1 + q2) / 2, d = sqrt(3) * H * H / 12 * (q1 - q2), D = d * d + H * b;
        double C = 1 + D / 2 * (1 + D / 12 * (1 + D / 30)), Sh = 1 + D / 6 * (1 + D / 20 * (1 + D / 42));
        double yn = (C + Sh * d) * y + Sh * H * p, pn = Sh * b * y + (C - Sh * d) * p;
        if (y != 0 && (yn < 0) != (y < 0)) z++;
        y = yn; p = pn; s += H;
        double m = fabs(y) + fabs(p); if (m > 1e100) { y /= m; p /= m; }
    }
    return z;
}
int main(int c, char **v)
{
    mu = atof(v[1]); int par, m; double phi, e, worst[2][4] = {{0}}; long cnt = 0;
    while (scanf("%d %d %lf %lf", &par, &m, &phi, &e) == 4) {
        double lo = sqrt(e) * 0.97, hi = sqrt(e) * 1.03;            /* number(lo) >= m, number(hi) <= m-1 */
        if (zeros(par, phi, lo) < m || zeros(par, phi, hi) >= m) { printf("%s %d phi=%.3f: NOT in the bracket of 6 per cent around %g\n", par ? "odd " : "even", m, phi, e); continue; }
        for (int i = 0; i < 11; i++) { double q = sqrt(lo * hi); if (zeros(par, phi, q) >= m) lo = q; else hi = q; }
        double E = lo * hi, r = e / E - 1; if (fabs(r) > fabs(worst[par][m])) worst[par][m] = r; cnt++;
        if (c > 2) printf("%s %d phi=%.3f  figure %.5g  computed %.5g  rel. difference %+.2e\n", par ? "odd " : "even", m, phi, e, E, r);
    }
    printf("%ld values compared; largest relative difference:\n", cnt);
    for (par = 0; par < 2; par++) for (m = 1; m < 4; m++) if (worst[par][m] != 0) printf("  %s eigenvalue number %d: %+.2e\n", par ? "odd " : "even", m, worst[par][m]);
    return 0;
}
