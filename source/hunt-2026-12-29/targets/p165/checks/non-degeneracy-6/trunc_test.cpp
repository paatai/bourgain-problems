// Test of Section 6 (Proposition 6.1) as a whole; evidence only, no proof.  f(z) = |z|^{2q} z, circle of length 2 pi Lc.
// The modes k = -1, 0, 1 of u and Z are prescribed smooth paths.  Truth: all other modes |k| <= K solve the full equation and the
// full linearised equation with Z(T) = 0.  Model: only the modes |k| <= Lam, with f^flat = e^{s' Laplace} f, 4 s' = v = E|h|^2, h = P_{>Lam}u.
// Compared: the traces Z(0) in a window of modes.  Claim of the text: error <~ Lam^{-3/2} (with v), and only Lam^{-1} without v.
#include <complex>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
using namespace std;
typedef complex<double> C;
extern "C" {
typedef struct fftw_plan_s *fftw_plan;
fftw_plan fftw_plan_dft_1d(int, double (*)[2], double (*)[2], int, unsigned);
void fftw_execute_dft(const fftw_plan, double (*)[2], double (*)[2]);
}
typedef double (*fc)[2];
int q, Lc; double T, amp, dt; long NT;
double om[3] = {1.6, 0.4, 1.9};
C pc[3] = {C(0.20, -0.15), C(0.65, 0.10), C(-0.10, 0.28)};
C zc[3] = {C(0.10, 0.30), C(-0.30, 0.55), C(0.35, 0.10)};
vector<C> solve(double Kl, double v, const vector<C> &data, int J) {  // data: modes j = -J..J; returns Z(0) in the same format
  int Nx = 1; while (Nx < (2 * q + 2) * Kl * Lc) Nx *= 2;
  vector<C> t(Nx);
  fftw_plan PF = fftw_plan_dft_1d(Nx, (fc)t.data(), (fc)t.data(), -1, 0u | 2u), PB = fftw_plan_dft_1d(Nx, (fc)t.data(), (fc)t.data(), 1, 0u | 2u);
  vector<C> E1(Nx), full(Nx), half(Nx), fullb(Nx), halfb(Nx), u(Nx, 0), Z(Nx, 0), p(Nx), z(Nx), w(Nx), wh(Nx), g(Nx), Zh(Nx);
  vector<double> V0(Nx), V1(Nx); vector<C> U0(Nx), U1(Nx);
  double cf[8]; { double a = 1; for (int j = 0; j <= q; j++) { cf[j] = a; a *= double(q + 1 - j) * (q - j) / (j + 1) * v; } }
  auto G = [&](double s, double &g0, double &g1) { g0 = 0; g1 = 0; for (int j = 0; j <= q; j++) { g1 = g1 * s + g0; g0 = g0 * s + cf[j]; } };
  for (int i = 0; i < Nx; i++) {
    E1[i] = exp(C(0, 2 * M_PI * Lc * i / Nx)); int j = i < Nx / 2 ? i : i - Nx; double k = double(j) / Lc, k2 = k * k;
    bool ok = fabs(k) <= Kl && !(fabs(k) < 1e-9 || fabs(fabs(k) - 1) < 1e-9);
    full[i] = ok ? exp(C(0, -k2 * dt)) / double(Nx) : 0; half[i] = ok ? exp(C(0, -k2 * dt / 2)) : 0;
    fullb[i] = ok ? exp(C(0, k2 * dt)) / double(Nx) : 0; halfb[i] = ok ? exp(C(0, k2 * dt / 2)) / double(Nx) : 0;
    if (ok && abs(j) <= J) u[i] = data[j + J] * half[i];
  }
  auto phi = [&](vector<C> &F) { C a = 0, b = 0, c = 0; for (int i = 0; i < Nx; i++) { a += F[i] * E1[i]; b += F[i]; c += F[i] * conj(E1[i]); }
    a /= Nx; b /= Nx; c /= Nx; for (int i = 0; i < Nx; i++) F[i] -= a * conj(E1[i]) + b + c * E1[i]; };
  auto low = [&](double s) { C a[3], b[3]; for (int j = 0; j < 3; j++) { C e = exp(C(0, -om[j] * s)); a[j] = pc[j] * e; b[j] = zc[j] * e; }
    for (int i = 0; i < Nx; i++) { C e = E1[i], f = conj(e); p[i] = a[0] * f + a[1] + a[2] * e; z[i] = b[0] * f + b[1] + b[2] * e; } };
  auto kicku = [&](double h, bool lin) {
    for (int i = 0; i < Nx; i++) { w[i] = p[i] + u[i]; double s = norm(w[i]), a, b; G(s, a, b); g[i] = a * w[i]; if (lin) { V0[i] = a + s * b; U0[i] = b * w[i] * w[i]; } }
    phi(g);
    for (int i = 0; i < Nx; i++) { wh[i] = w[i] - C(0, h / 2) * g[i]; double s = norm(wh[i]), a, b; G(s, a, b); g[i] = a * wh[i]; if (lin) { V1[i] = a + s * b; U1[i] = b * wh[i] * wh[i]; } }
    phi(g);
    for (int i = 0; i < Nx; i++) u[i] -= C(0, h) * g[i];
  };
  auto kickz = [&](double h) {
    for (int i = 0; i < Nx; i++) { C a = z[i] + Z[i]; g[i] = V0[i] * a + U0[i] * conj(a); }
    phi(g);
    for (int i = 0; i < Nx; i++) { C a = z[i] + Z[i] - C(0, h / 2) * g[i]; Zh[i] = V1[i] * a + U1[i] * conj(a); }
    phi(Zh);
    for (int i = 0; i < Nx; i++) Z[i] -= C(0, h) * Zh[i];
  };
  auto lin = [&](vector<C> &F, const vector<C> &m) { fftw_execute_dft(PF, (fc)F.data(), (fc)F.data()); for (int i = 0; i < Nx; i++) F[i] *= m[i]; fftw_execute_dft(PB, (fc)F.data(), (fc)F.data()); };
  fftw_execute_dft(PB, (fc)u.data(), (fc)u.data());
  for (long n = 0; n < NT; n++) { low((n + 0.5) * dt); kicku(dt, false); if (n < NT - 1) lin(u, full); }
  for (long n = NT - 1; n >= 0; n--) { low((n + 0.5) * dt); kicku(-dt, true); kickz(-dt); if (n > 0) { lin(u, fullb); lin(Z, fullb); } }
  fftw_execute_dft(PF, (fc)Z.data(), (fc)Z.data());
  vector<C> r(2 * J + 1, 0);
  for (int i = 0; i < Nx; i++) { int j = i < Nx / 2 ? i : i - Nx; if (abs(j) <= J) r[j + J] = Z[i] * halfb[i]; }
  return r;
}
int main(int argc, char **argv) {
  q = atoi(argv[1]); Lc = atoi(argv[2]); int K = atoi(argv[3]); amp = atof(argv[4]); T = atof(argv[5]); int seed = atoi(argv[6]); int L0 = atoi(argv[7]); double ka = atof(argv[8]), kb = atof(argv[9]);
  dt = 2 * M_PI / 4 / (double(K) * K); NT = (long)ceil(T / dt); dt = T / NT;
  int J = K * Lc; double nrm = 1 / sqrt(2 * M_PI * Lc);
  mt19937_64 gen(seed); normal_distribution<double> nd; vector<C> d(2 * J + 1, 0);
  auto s = [&](int j) { double k = double(j) / Lc; return amp * nrm / sqrt(1 + k * k); };
  for (int m = 0; m <= 2 * J; m++) { int j = (m + 1) / 2 * (m % 2 ? 1 : -1); C g(nd(gen), nd(gen)); d[j + J] = s(j) * g; }
  vector<C> Zt = solve(K, 0, d, J);
  auto dist = [&](const vector<C> &a, const vector<C> &b) { double r = 0; int n = 0; for (int j = -J; j <= J; j++) { double k = fabs(double(j) / Lc); if (k >= ka && k <= kb) { r += norm(a[j + J] - b[j + J]); n++; } } return sqrt(r / n); };
  vector<C> nul(2 * J + 1, 0);
  printf("q=%d L=%d K=%d amp=%.2f T=%.2f seed=%d window %g..%g rms|Z(0)|=%.3e", q, Lc, K, amp, T, seed, ka, kb, dist(Zt, nul));
  for (int Lam = L0; Lam <= K / 4; Lam *= 2) {
    double v = 0; for (int j = -J; j <= J; j++) if (fabs(double(j) / Lc) > Lam) v += 2 * s(j) * s(j);
    double e1 = dist(solve(Lam, v, d, J), Zt), e0 = dist(solve(Lam, 0, d, J), Zt);
    printf(" | %d %.3e %.3e", Lam, e1, e0);
  }
  printf("\n");
}
