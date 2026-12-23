/* Auditor A. Phases are exact: alpha, x, y are multiples of 2^-64, arithmetic mod 1 is arithmetic of uint64_t. */
#include <complex.h>
#include <math.h>
#include <stdint.h>
typedef double complex cd;
#define TW 5.4210108624275221700e-20   /* 2^-64 */
static const double PI = 3.14159265358979323846;

/* product of the transfer matrices ((E-V,-1),(1,0)), V = lam cos(2 pi theta + i tau), over n steps; th = theta at the first site, d = theta(next)-theta */
void cell(uint64_t a, uint64_t th, uint64_t d, long n, double E, double lam, double tau, double *out) {
    cd m00 = 1, m01 = 0, m10 = 0, m11 = 1; double ch = cosh(tau), sh = sinh(tau);
    for (long i = 0; i < n; i++) {
        double t = 2 * PI * ((double)(int64_t)th * TW), s, c; s = sin(t); c = cos(t);
        cd v = E - lam * (c * ch - I * s * sh), p = v * m00 - m10, q = v * m01 - m11;
        m10 = m00; m11 = m01; m00 = p; m01 = q; th += d; d += a;
    }
    out[0] = creal(m00); out[1] = cimag(m00); out[2] = creal(m01); out[3] = cimag(m01); out[4] = creal(m10); out[5] = cimag(m10); out[6] = creal(m11); out[7] = cimag(m11);
}
/* solution operator of w1' = (is/2) e^{-i pi t^2} w2, w2' = -(is/2) e^{i pi t^2} w1 from -T to T: first column (a, conj b). RK4 */
void lz(double s, double T, long N, double *out) {
    double h = 2 * T / N; cd w1 = 1, w2 = 0;
    for (long i = 0; i < N; i++) {
        double t = -T + i * h, tm = t + h / 2, te = t + h;
        cd e0 = I * s / 2 * cexp(-I * PI * t * t), em = I * s / 2 * cexp(-I * PI * tm * tm), e1 = I * s / 2 * cexp(-I * PI * te * te);
        cd c0 = conj(e0), cm = conj(em), c1 = conj(e1);     /* -(is/2) e^{i pi t^2} = conj((is/2) e^{-i pi t^2}) */
        cd k1 = e0 * w2, l1 = c0 * w1;
        cd k2 = em * (w2 + h / 2 * l1), l2 = cm * (w1 + h / 2 * k1);
        cd k3 = em * (w2 + h / 2 * l2), l3 = cm * (w1 + h / 2 * k2);
        cd k4 = e1 * (w2 + h * l3), l4 = c1 * (w1 + h * k3);
        w1 += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); w2 += h / 6 * (l1 + 2 * l2 + 2 * l3 + l4);
    }
    out[0] = creal(w1); out[1] = cimag(w1); out[2] = creal(w2); out[3] = -cimag(w2);
}
/* Lyapunov exponent, real or complex phase: one orbit of n sites, log norm of a vector; blocks[] gets the partial sums for the error bar */
double lyap(uint64_t a, uint64_t th, uint64_t d, long n, double E, double lam, double tau, int nb, double *blocks) {
    double L = 0; long per = n / nb;
    if (tau == 0) {
        double u = 1, v = 0.3;
        for (int b = 0; b < nb; b++) { double l = 0;
            for (long i = 0; i < per; i++) {
                double w = (E - lam * cos(2 * PI * ((double)(int64_t)th * TW))) * u - v; v = u; u = w; th += d; d += a;
                if ((i & 63) == 63) { double r = 1 / sqrt(u * u + v * v); u *= r; v *= r; l -= log(r); }
            } blocks[b] = l / per; L += l; }
    } else {
        cd u = 1, v = 0.3; double ch = cosh(tau), sh = sinh(tau);
        for (int b = 0; b < nb; b++) { double l = 0;
            for (long i = 0; i < per; i++) {
                double t = 2 * PI * ((double)(int64_t)th * TW); cd w = (E - lam * (cos(t) * ch - I * sin(t) * sh)) * u - v; v = u; u = w; th += d; d += a;
                if ((i & 63) == 63) { double r = 1 / sqrt(creal(u) * creal(u) + cimag(u) * cimag(u) + creal(v) * creal(v) + cimag(v) * cimag(v)); u *= r; v *= r; l -= log(r); }
            } blocks[b] = l / per; L += l; }
    }
    return L / (per * (double)nb);
}
/* window: product over the integers n with |n-n0| <= T/sqrt(eps) of 1 + sqrt(eps) B(t_n), t_n = sqrt(eps)(n-n0). u0 = first n minus n0 (double), cnt = number of sites.
   which=1: B_+ at z=0 (first column a, conj b);  which=0: the two diagonal entries for complex z */
void window(double s, double eps, double u0, long cnt, int which, double zr, double zi, double *out) {
    double se = sqrt(eps);
    if (which == 1) { cd w1 = 1, w2 = 0;
        for (long i = 0; i < cnt; i++) { double u = u0 + i, f = PI * eps * u * u; cd b = I * s / 2 * se * (cos(f) - I * sin(f)); cd n1 = w1 + b * w2, n2 = w2 + conj(b) * w1; w1 = n1; w2 = n2; }
        out[0] = creal(w1); out[1] = cimag(w1); out[2] = creal(w2); out[3] = -cimag(w2);
    } else { cd d1 = 1, d2 = 1, z = zr + I * zi, ep = cexp(I * z), em = cexp(-I * z);
        for (long i = 0; i < cnt; i++) { double u = u0 + i, f = PI * eps * u * u; cd g = cos(f) + I * sin(f), v = I * s / 2 * se * (ep * g + em * conj(g)); d1 *= 1 + v; d2 *= 1 - v; }
        out[0] = creal(d1); out[1] = cimag(d1); out[2] = creal(d2); out[3] = cimag(d2);
    }
}
