/* Audit of the second P191 note (tex 4e99426c...): the bounds of Steps 4, 5 and 7 of Proposition 11, measured on solutions.
 * i u_t + u_xx = |u|^(2q) u, lambda = 0, mu = 1.  Then Psi = 1, Z = U, Theta_m = m^2 t, Y_m = exp(i m^2 t) U_m, and Q = Q_{q+1}.
 * Low modes 0, x1, x2 with the amplitude rho, chain m0 -> m1, |U_{m0}(0)| = eta.  T = tau0/rho^(2q).
 * Splitting of order 4 with 6 stages (Blanes and Moan 2002), mass conserved up to rounding.
 * Usage: note_steps q x1 x2 m0 m1 G dt rho eta tau0 a00 a01
 * Output: y/eta (sum over all outside modes, without weights),
 *         E4a = max |exp(iB_x) Y_x - Y_x(0)| / (rho^(2q+1)+eta^2/rho),  E4b = max |I_x - I_x(0)| / (rho^(2q+2)+eta^2),      (6.4)
 *         E5  = max |Y_x/(rho exp(-i kappa0 rho^(2q) t)) - 1|,                                                                (6.5)
 *         E7  = max |V - W|/eta with W = eta exp(-i rho^(2q) t A) e_0,   |V_1(T)|/eta and |W_1(T)|/eta.                       (6.8)
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#undef I
typedef double complex cd;
static int G, lg, q; static double *cr, *ci, *ur, *ui; static int *rev;
static void init(int n) {
    G = n; lg = 0; while ((1 << lg) < n) lg++;
    cr = malloc(sizeof(double) * n); ci = malloc(sizeof(double) * n); rev = malloc(sizeof(int) * n);
    for (int len = 1, o = 0; len < n; o += len, len <<= 1) for (int j = 0; j < len; j++) { cr[o + j] = cos(M_PI * j / len); ci[o + j] = -sin(M_PI * j / len); }
    for (int i = 0; i < n; i++) { int r = 0; for (int b = 0; b < lg; b++) if (i >> b & 1) r |= 1 << (lg - 1 - b); rev[i] = r; }
}
static void fft(double *restrict x, double *restrict y, int inv) {
    double s = inv ? -1 : 1;
    for (int i = 0; i < G; i++) if (i < rev[i]) { int r = rev[i]; double t = x[i]; x[i] = x[r]; x[r] = t; t = y[i]; y[i] = y[r]; y[r] = t; }
    for (int len = 1, o = 0; len < G; o += len, len <<= 1)
        for (int i = 0; i < G; i += 2 * len) {
            double *restrict a = x + i, *restrict b = y + i, *restrict c = x + i + len, *restrict d = y + i + len; const double *restrict wr = cr + o, *restrict wi = ci + o;
            for (int j = 0; j < len; j++) { double p = wr[j] * c[j] - s * wi[j] * d[j], r = wr[j] * d[j] + s * wi[j] * c[j]; c[j] = a[j] - p; d[j] = b[j] - r; a[j] += p; b[j] += r; }
        }
}
static void nonlin(double h) {
    fft(ur, ui, 1);
    for (int i = 0; i < G; i++) { double y = ur[i] * ur[i] + ui[i] * ui[i], p = 1; for (int k = 0; k < q; k++) p *= y;
        double c = cos(-h * p), s = sin(-h * p), a = ur[i], b = ui[i]; ur[i] = (a * c - b * s) / G; ui[i] = (a * s + b * c) / G; }
    fft(ur, ui, 0);
}
static void phase(const double *c, const double *s) { for (int i = 0; i < G; i++) { double a = ur[i], b = ui[i]; ur[i] = a * c[i] - b * s[i]; ui[i] = a * s[i] + b * c[i]; } }
#define IX(n) (((n) % G + G) % G)
static double fact(int n) { double r = 1; for (int i = 2; i <= n; i++) r *= i; return r; }
/* dQ_{q+1}/dI_x for the three low modes */
static void dQ(const double *I, double *out) {
    out[0] = out[1] = out[2] = 0; double F = fact(q + 1);
    for (int a = 0; a <= q + 1; a++) for (int b = 0; a + b <= q + 1; b++) { int c = q + 1 - a - b; double w = F / (fact(a) * fact(b) * fact(c)); w = w * w / (q + 1);
        if (a) out[0] += w * a * pow(I[0], a - 1) * pow(I[1], b) * pow(I[2], c);
        if (b) out[1] += w * b * pow(I[0], a) * pow(I[1], b - 1) * pow(I[2], c);
        if (c) out[2] += w * c * pow(I[0], a) * pow(I[1], b) * pow(I[2], c - 1); }
}
int main(int argc, char **argv) {
    q = atoi(argv[1]); int X[3] = {0, atoi(argv[2]), atoi(argv[3])}, m[2] = {atoi(argv[4]), atoi(argv[5])}; init(atoi(argv[6]));
    double dt = atof(argv[7]), rho = atof(argv[8]), eta = atof(argv[9]), tau0 = atof(argv[10]), a00 = atof(argv[11]), a01 = atof(argv[12]);
    double g = pow(rho, 2 * q), T = tau0 / g; long N = lround(T / dt); dt = T / N;
    ur = calloc(G, sizeof(double)); ui = calloc(G, sizeof(double));
    for (int i = 0; i < 3; i++) ur[IX(X[i])] = rho; ur[IX(m[0])] = eta;
    double A[4] = {0.0792036964311957, 0.353172906049774, -0.0420650803577195, 0}, B[3] = {0.209515106613362, -0.143851773179818, 0};
    A[3] = 1 - 2 * (A[0] + A[1] + A[2]); B[2] = 0.5 - B[0] - B[1];
    double *C[4], *S[4]; for (int k = 0; k < 4; k++) { C[k] = malloc(sizeof(double) * G); S[k] = malloc(sizeof(double) * G);
        for (int j = 0; j < G; j++) { double n = j < G / 2 ? j : j - G, th = -fmod(n * n * A[k] * dt, 2 * M_PI); C[k][j] = cos(th); S[k][j] = sin(th); } }
    double one[3] = {1, 1, 1}, kv[3]; dQ(one, kv); double kappa0 = kv[0];
    double Bx[3] = {0}, I[3], d0[3], d1[3], ym = 0, e4a = 0, e4b = 0, e5 = 0, e7 = 0, v1 = 0, w1 = 0; for (int i = 0; i < 3; i++) I[i] = rho * rho; dQ(I, d0);
    double M0 = 3 * rho * rho + eta * eta;
    for (long n = 1; n <= N; n++) {
        phase(C[0], S[0]); nonlin(B[0] * dt); phase(C[1], S[1]); nonlin(B[1] * dt); phase(C[2], S[2]); nonlin(B[2] * dt); phase(C[3], S[3]);
        nonlin(B[2] * dt); phase(C[2], S[2]); nonlin(B[1] * dt); phase(C[1], S[1]); nonlin(B[0] * dt); phase(C[0], S[0]);
        double t = n * dt; cd Y[3];
        for (int i = 0; i < 3; i++) { int j = IX(X[i]); Y[i] = ur[j] + _Complex_I * ui[j]; }
        for (int i = 0; i < 3; i++) { I[i] = creal(Y[i] * conj(Y[i])); Y[i] *= cexp(_Complex_I * fmod((double)X[i] * X[i] * t, 2 * M_PI)); }
        dQ(I, d1); for (int i = 0; i < 3; i++) { Bx[i] += 0.5 * dt * (d0[i] + d1[i]); d0[i] = d1[i]; }
        for (int i = 0; i < 3; i++) {
            double a = cabs(cexp(_Complex_I * Bx[i]) * Y[i] - rho) / (rho * g + eta * eta / rho), b = fabs(I[i] - rho * rho) / (g * rho * rho + eta * eta), c = cabs(Y[i] / rho * cexp(_Complex_I * kappa0 * g * t) - 1);
            if (a > e4a) e4a = a; if (b > e4b) e4b = b; if (c > e5) e5 = c; }
        double y = 0; for (int j = 0; j < G; j++) { if (j == IX(X[0]) || j == IX(X[1]) || j == IX(X[2])) continue; y += hypot(ur[j], ui[j]); } if (y > ym) ym = y;
        cd V0 = (ur[IX(m[0])] + _Complex_I * ui[IX(m[0])]) * cexp(_Complex_I * fmod((double)m[0] * m[0] * t, 2 * M_PI)), V1 = (ur[IX(m[1])] + _Complex_I * ui[IX(m[1])]) * cexp(_Complex_I * fmod((double)m[1] * m[1] * t, 2 * M_PI));
        cd W0 = eta * cexp(-_Complex_I * g * t * a00) * cos(g * t * a01), W1 = -_Complex_I * eta * cexp(-_Complex_I * g * t * a00) * sin(g * t * a01);
        double e = (cabs(V0 - W0) + cabs(V1 - W1)) / eta; if (e > e7) e7 = e; v1 = cabs(V1); w1 = cabs(W1);
    }
    double M1 = 0; for (int j = 0; j < G; j++) M1 += ur[j] * ur[j] + ui[j] * ui[j];
    printf("q=%d rho=%-5g eta=%-10.4g T=%-8.4g dt=%-7.3g kappa0=%g | y/eta %.4f  E4a %.4f  E4b %.4f  E5 %.3e  E7 %.3e  |V1|/eta %.5f (W: %.5f)  mass %.1e\n", q, rho, eta, T, dt, kappa0, ym / eta, e4a, e4b, e5, e7, v1 / eta, w1 / eta, M1 / M0 - 1);
    return 0;
}
