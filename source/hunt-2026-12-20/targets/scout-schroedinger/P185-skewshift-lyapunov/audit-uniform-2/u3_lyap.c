/* Second audit of Theorem U and Lemma 5.2: Lyapunov exponent and density of states at real energies (tau = 0), exact phases mod 2^64.
   psi(n+1) = (E - lam cos 2 pi theta_n) psi(n) - psi(n-1);  L = growth rate, 1 - N_lam(E) = density of sign changes (Sturm), N_0(E) = 1 - kappa/pi.
   usage: u3_lyap p q eta s frac_h rho cells seed        kappa = pi (h+rho)/q with h = round(frac_h q - rho), lam = 2 s sin(kappa) sqrt(q eps)
   output: q eta s kappa/pi rho | L q/eta | L/L_* | statistical error of L/L_* | (N_lam-N_0) q/eta | its statistical error | cells */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef long double LD; typedef uint64_t U;
#define NL 32
static U rs; static U rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs * 0x2545F4914F6CDD1DULL; }
static const double PI = 3.14159265358979323846;
static inline double co(int64_t t){                       /* cos(2 pi t/2^64), branch free */
  double z = fabs((double)t * 0x1p-62) - 1.0;             /* cos(pi/2 (z+1)) = -sin(pi/2 z), z in [-1,1] */
  double r = z * (PI / 2), r2 = r * r;
  return -r * (1 + r2 * (-1./6 + r2 * (1./120 + r2 * (-1./5040 + r2 * (1./362880 + r2 * (-1./39916800 + r2 * (1./6227020800. + r2 * (-1./1307674368000. + r2 * (1./355687428096000.))))))))); }
static U tri(__int128 n){ __int128 v = n * (n - 1) / 2; return (U)v; }
int main(int argc, char **argv){
  int64_t p = atoll(argv[1]), q = atoll(argv[2]); double eta0 = atof(argv[3]), s = atof(argv[4]), fh = atof(argv[5]), vr0 = atof(argv[6]); int64_t cells = atoll(argv[7]); rs = 88172645463325252ULL ^ (U)atoll(argv[8]) * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 20; i++) rnd();
  unsigned __int128 P = (unsigned __int128)p << 64; U a0 = (U)(P / q); LD rem = (LD)(U)(P % q) / q; U e64 = (U)((LD)eta0 / q / q * 0x1p64L + rem + .5L); LD eps = ((LD)e64 - rem) * 0x1p-64L; double eta = (double)(eps * q * q); U a64 = a0 + e64;
  int64_t h = llround(fh * q - vr0); double kap = PI * (h + vr0) / q, sk = sin(kap), lam = 2 * s * sk * sqrt((double)(q * eps)), E = 2 * cos(kap), Ls = lam * lam / (16 * sk * sk);
  int64_t cell = (int64_t)(q / eta), per = cells / NL; if (per < 1) per = 1; int64_t len = per * cell;
  double u[NL], v[NL], lg[NL], sg[NL]; U th[NL], st[NL]; U x64 = rnd(), y64 = rnd();
  double LL[NL], SS[NL];
  for (int j = 0; j < NL; j++){ int64_t n = (int64_t)j * len; u[j] = 1; v[j] = 0.3; lg[j] = 0; sg[j] = 0; th[j] = y64 + (U)n * x64 + tri(n) * a64; st[j] = x64 + (U)n * a64; }
  for (int64_t i = 0; i < len; i += 64){
    int lim = (int)(len - i < 64 ? len - i : 64);
    for (int k = 0; k < lim; k++)
      #pragma GCC ivdep
      for (int j = 0; j < NL; j++){ double c = co((int64_t)th[j]); th[j] += st[j]; st[j] += a64; double w = (E - lam * c) * u[j] - v[j]; v[j] = u[j]; u[j] = w; sg[j] += (w * v[j] < 0) ? 1. : 0.; }
    #pragma GCC ivdep
    for (int j = 0; j < NL; j++){ double r = sqrt(u[j]*u[j] + v[j]*v[j]), ir = 1 / r; u[j] *= ir; v[j] *= ir; lg[j] += log(r); } }
  double m = 0, m2 = 0, n1 = 0, n2 = 0; for (int j = 0; j < NL; j++){ LL[j] = lg[j] / len / Ls; SS[j] = -(sg[j] / len - kap / PI) * q / eta; m += LL[j]; m2 += LL[j]*LL[j]; n1 += SS[j]; n2 += SS[j]*SS[j]; }
  m /= NL; m2 = sqrt(fmax(0, m2 / NL - m*m) / (NL - 1)); n1 /= NL; n2 = sqrt(fmax(0, n2 / NL - n1*n1) / (NL - 1));
  printf("%6ld %.1e %5.2f %.5f %.3f | %8.4f | %7.4f %7.4f | %8.4f %7.4f | %ld\n", (long)q, eta, s, kap / PI, vr0, m * Ls * q / eta, m, m2, n1, n2, (long)(per * NL)); return 0; }
