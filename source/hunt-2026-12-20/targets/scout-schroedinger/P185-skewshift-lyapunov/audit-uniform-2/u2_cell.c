/* Second audit of Theorem U, Part C.  Is the block cocycle the case q = 1 with eps replaced by eta = q^2 eps?
   Exact cell matrix (product of all 1+W_n of the q/eta sites of a cell, phases as exact integers mod 2^64) against the model
     prod_m exp( (i delta/2) sum_nu e^{-sigma tau} e(Phi_nu(m)) g_nu(m_nu) E_s ),
   six waves with CONSTANT amplitudes g_nu(m_nu) (the values at the own resonance points).  For q = 1 the model is exact (W_n^2 = 0).  No limit T -> infinity, no closed formula.
   usage: u2_cell p q eta seed count s tau rho c0      output: one line per random (x,y,K,kappa); s = A/(2 sin kappa) is fixed, so A = 2 s sin kappa */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <stdint.h>
typedef double complex C; typedef long double LD; typedef uint64_t U;
#define NL 16
static U rs; static U rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs * 0x2545F4914F6CDD1DULL; }
static double uni(void){ return (rnd() >> 11) * 0x1p-53; }
static const double PI = 3.14159265358979323846;
static inline void sc(int64_t t, double *s, double *c){            /* sin, cos of 2 pi t/2^64, branch free */
  double z = (double)t * 0x1p-62; double k = __builtin_rint(z); double r = (z - k) * (PI / 2), r2 = r * r;
  double S = r * (1 + r2 * (-1./6 + r2 * (1./120 + r2 * (-1./5040 + r2 * (1./362880 + r2 * (-1./39916800 + r2 * (1./6227020800. - r2 / 1307674368000.)))))));
  double Q = 1 + r2 * (-1./2 + r2 * (1./24 + r2 * (-1./720 + r2 * (1./40320 + r2 * (-1./3628800 + r2 * (1./479001600. - r2 / 87178291200.))))));
  int64_t q = (int64_t)k; double odd = (double)(q & 1), sg = 1. - 2. * (double)((q >> 1) & 1), sc_ = 1. - 2. * (double)(((q + 1) >> 1) & 1);
  *s = sg * ((1 - odd) * S + odd * Q); *c = sc_ * ((1 - odd) * Q + odd * S); }
typedef struct { C a, b, c, d; } M2;
static M2 mul(M2 x, M2 y){ M2 r = { x.a*y.a + x.b*y.c, x.a*y.b + x.b*y.d, x.c*y.a + x.d*y.c, x.c*y.b + x.d*y.d }; return r; }
static double nrm(M2 x){ double t = creal(x.a*conj(x.a) + x.b*conj(x.b) + x.c*conj(x.c) + x.d*conj(x.d)), d = cabs(x.a*x.d - x.b*x.c); return sqrt((t + sqrt(fmax(0, t*t - 4*d*d))) / 2); }
static U tri(int64_t n){ __int128 v = (__int128)n * (n - 1) / 2; return (U)v; }
/* product of the transfer matrices over n0 <= n < n0+NL*len, lanes = contiguous pieces */
static M2 prod(int64_t n0, int64_t len, U a64, U x64, U y64, double E, double lam, double tau){
  double ar[NL], ai[NL], br[NL], bi[NL], cr[NL], ci[NL], dr[NL], di[NL]; U th[NL], st[NL]; double ch = lam * cosh(tau), sh = lam * sinh(tau);
  for (int j = 0; j < NL; j++){ int64_t n = n0 + j * len; ar[j] = dr[j] = 1; ai[j] = br[j] = bi[j] = cr[j] = ci[j] = di[j] = 0; th[j] = y64 + (U)n * x64 + tri(n) * a64; st[j] = x64 + (U)n * a64; }
  for (int64_t i = 0; i < len; i++)
    #pragma GCC ivdep
    for (int j = 0; j < NL; j++){
      double s, c; sc((int64_t)th[j], &s, &c); th[j] += st[j]; st[j] += a64;
      double vr = E - ch * c, vi = sh * s;                          /* E - lam cos(2 pi th + i tau) */
      double t1 = vr*ar[j] - vi*ai[j] - cr[j], t2 = vr*ai[j] + vi*ar[j] - ci[j]; cr[j] = ar[j]; ci[j] = ai[j]; ar[j] = t1; ai[j] = t2;
      double t3 = vr*br[j] - vi*bi[j] - dr[j], t4 = vr*bi[j] + vi*br[j] - di[j]; dr[j] = br[j]; di[j] = bi[j]; br[j] = t3; bi[j] = t4; }
  M2 R = {1, 0, 0, 1};
  for (int j = 0; j < NL; j++){ M2 L = { ar[j] + I*ai[j], br[j] + I*bi[j], cr[j] + I*ci[j], dr[j] + I*di[j] }; R = mul(L, R); }
  return R; }
static C ph(U t){ double s, c; sc((int64_t)t, &s, &c); return c + I*s; }
static C eld(LD t){ t -= floorl(t); return cexp(2*I*PI*(double)t); }
int main(int argc, char **argv){
  int64_t p = atoll(argv[1]), q = atoll(argv[2]); double eta0 = atof(argv[3]); rs = 88172645463325252ULL ^ (U)atoll(argv[4]) * 0x9E3779B97F4A7C15ULL; int cnt = atoi(argv[5]); double s = atof(argv[6]), tau = atof(argv[7]), rho = atof(argv[8]), c0 = atof(argv[9]);
  for (int i = 0; i < 20; i++) rnd();
  unsigned __int128 P = (unsigned __int128)p << 64; U a0 = (U)(P / q); LD rem = (LD)(U)(P % q) / q; U e64 = (U)((LD)eta0 / q / q * 0x1p64L + rem + .5L);
  LD eps = ((LD)e64 - rem) * 0x1p-64L; double eta = (double)(eps * q * q); U a64 = a0 + e64;
  for (int it = 0; it < cnt; it++){
    double rr, kap; int64_t h; do { rr = rho/2 + uni() * (.5 - rho); h = (int64_t)(uni() * q); kap = PI * (h + rr) / q; } while (sin(kap) < c0);
    U t64 = (U)(((LD)h + rr) / q * 0x1p64L); LD thl = (LD)t64 * 0x1p-64L; LD vr = thl * q - h; double kp = (double)(thl * 3.14159265358979323846264338327950288L);
    U x64 = rnd(), y64 = rnd(); double sk = sin(kp), A = 2*s*sk, lam = A * sqrt((double)(q * eps)), delta = s * sqrt(eta), E = 2*cos(kp);
    /* xi = q x + (q-1)p/2 mod 1 suffices, K is chosen so that c'_K is moderate */
    U qx = (U)q * x64; LD fr = (LD)qx * 0x1p-64L; if (((q - 1) * p) & 1) fr += .5L; int K = (int)(rnd() % 5) - 3; LD cp = (0.5L - (fr + K) / (q * eps)) / q;     /* c'_K */
    int64_t m0 = (int64_t)floorl(cp - .5L / eta) + 1, m1 = (int64_t)floorl(cp + .5L / eta), nb = m1 - m0 + 1, n0 = q * m0, nn = q * nb, len = nn / NL, rest = nn - NL * len;
    M2 X = prod(n0, len, a64, x64, y64, E, lam, tau); for (int64_t n = n0 + NL * len; n < n0 + nn; n++){ C ct = ph(y64 + (U)n * x64 + tri(n) * a64); double cc = creal(ct), ss = cimag(ct); M2 L = { E - lam*(cosh(tau)*cc - I*sinh(tau)*ss), -1, 1, 0 }; X = mul(L, X); } (void)rest;
    /* interaction picture: D_n = [[e^{ik(n+1)}, e^{-ik(n+1)}],[e^{ikn}, e^{-ikn}]] with e^{ikn} = e(theta n/2) */
    #define EK(n) (cexp(I*PI*(double)((LD)(int64_t)((U)(n) * t64) * 0x1p-64L)) )
    int64_t ne = n0 + nn - 1, ns = n0 - 1; C f1 = EK(ne), g1 = f1 * cexp(I*kp), f0 = EK(ns), g0 = f0 * cexp(I*kp); /* the sign of e(theta n/2) is lost, it cancels in products of two entries only up to a common sign */
    M2 D0 = { g0, 1/g0, f0, 1/f0 }, D1 = { g1, 1/g1, f1, 1/f1 }; C det = D1.a*D1.d - D1.b*D1.c; M2 D1i = { D1.d/det, -D1.b/det, -D1.c/det, D1.a/det }; M2 T = mul(D1i, mul(X, D0));
    /* model */
    C g[2][3]; double sr[3] = {0, 1, -1};                             /* (1,vs), vs = 0,+1,-1; amplitudes at m_nu = c' - vs*vr/eta */
    for (int v = 0; v < 3; v++){ LD mr = cp - sr[v] * vr / eta, be = (LD)x64 * 0x1p-64L + q * eps * mr + sr[v] * thl; be -= floorl(be); C S = 0; for (int64_t r = 0; r < q; r++) S += eld(be * r + (LD)(tri(r) * a64) * 0x1p-64L); g[0][v] = S / sqrt((double)q); g[1][v] = conj(g[0][v]); }
    M2 Y = {1, 0, 0, 1}; double ep = exp(tau), em = exp(-tau);
    for (int64_t m = m0; m <= m1; m++){ int64_t n = q * m; C Th = ph(y64 + (U)n * x64 + tri(n) * a64), w = ph((U)n * t64); C hd = I * delta / 2;
      C z = hd * (em * Th * g[0][0] + ep * conj(Th) * g[1][0]), u12 = hd * (em * Th * conj(w) * g[0][2] + ep * conj(Th) * conj(w) * g[1][1]), u21 = -hd * (em * Th * w * g[0][1] + ep * conj(Th) * w * g[1][2]);
      C mu2 = z*z + u12*u21, ch = 1 + mu2/2*(1 + mu2/12*(1 + mu2/30)), sh = 1 + mu2/6*(1 + mu2/20*(1 + mu2/42)); M2 L = { ch + sh*z, sh*u12, sh*u21, ch - sh*z }; Y = mul(L, Y); }
    M2 d1 = { T.a - Y.a, T.b - Y.b, T.c - Y.c, T.d - Y.d }, d2 = { T.a + Y.a, T.b + Y.b, T.c + Y.c, T.d + Y.d }; double dd = fmin(nrm(d1), nrm(d2)), ga = fmax(cabs(g[0][0]), fmax(cabs(g[0][1]), cabs(g[0][2]))), gi = fmin(cabs(g[0][0]), fmin(cabs(g[0][1]), cabs(g[0][2])));
    printf("%.5f %.4f %.4f %.6g %.6g %.6g %.4e %.4f %.4f %.2e\n", kp/PI, (double)vr, s, nrm(T), nrm(Y), dd, dd / nrm(T), gi, ga, cabs(T.a*T.d - T.b*T.c - 1)); fflush(stdout); }
  return 0; }
