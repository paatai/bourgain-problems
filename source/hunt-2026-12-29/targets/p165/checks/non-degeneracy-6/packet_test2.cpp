// Test of Proposition 7.1 for full random data (evidence only, no proof), p = 5, f(w) = w^3 wbar^2.
// Circle of length 2 pi Lc.  The modes k = -1, 0, 1 of u and Z are prescribed smooth paths (p, z) (the "observed" modes);
// all other modes |k| <= K = 10 M solve the full equation / the full linearised equation, with Z(T) = 0.
// Data: rho = Gaussian free field (times amp) in all modes except the band near 6M; two independent copies e^(0), e^(1) near 6M.
// q^(nu)(e',psi) = << zeta_psi, D^2 f(u)[Z, xi_e'] >>, e' in the band 3M +- W, psi in the band 7M +- 2W (real bilinear form).
// Compared in the Hilbert-Schmidt norm:   q^(1) - q^(0)   with
//   B_0(e',psi) = Re iint A exp(-2 i theta) (S e_1) v_2 (S e') conj(S psi),  A = D_z S(p) + 2 i alpha^T S(p),  S = 6 pbar^2,
// p, z = the modes |k| <= n2 of u^(nu), Z^(nu).  Three versions of B_0:
// (a) only the means in x: theta(t) = int_0^t mean V, alpha^T(t) = int_t^T mean (DV(u)[Z]);
// (b) A = D_z S + i (alpha_6 + alpha_{-2} + alpha_3 - alpha_7) S with the transport integrals alpha_i(t,x) (formula (3.11) of the text), theta as in (a);
// (c) as (b), and also the phases Theta_i(t,x) of the small transitions (transport integrals of V) in the four free waves
//     (the text claims that the change from (c) to (b) is small, <~ M^{-1/2} relative).
#include <complex>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <algorithm>
#include <functional>
#include <omp.h>
using namespace std;
typedef complex<double> C;
extern "C" {
typedef struct fftw_plan_s *fftw_plan;
fftw_plan fftw_plan_dft_1d(int, double (*)[2], double (*)[2], int, unsigned);
void fftw_execute_dft(const fftw_plan, double (*)[2], double (*)[2]);
}
typedef double (*fc)[2];
int M, W, Lc, Nx, K, n2;
double T, amp, dt;
long NT;
fftw_plan PF, PB;
vector<C> E1;
vector<double> kk;
static inline void fwd(C *a) { fftw_execute_dft(PF, (fc)a, (fc)a); }
static inline void bwd(C *a) { fftw_execute_dft(PB, (fc)a, (fc)a); }
int idx(int j) { return (j % Nx + Nx) % Nx; }
double om[3] = {1.6, 0.4, 1.9};
C pc[3] = {C(0.20, -0.15), C(0.65, 0.10), C(-0.10, 0.28)};
C zc[3] = {C(0.10, 0.30), C(-0.30, 0.55), C(0.35, 0.10)};
void lowpath(double t, vector<C> &p, vector<C> &z) {
  C a[3], b[3];
  for (int j = 0; j < 3; j++) { C e = exp(C(0, -om[j] * t)); a[j] = pc[j] * e; b[j] = zc[j] * e; }
  for (int i = 0; i < Nx; i++) { C e = E1[i], f = conj(e); p[i] = a[0] * f + a[1] + a[2] * e; z[i] = b[0] * f + b[1] + b[2] * e; }
}
void phi_(C *g) {  // removes the modes -1, 0, 1
  C a = 0, b = 0, c = 0;
  for (int i = 0; i < Nx; i++) { a += g[i] * E1[i]; b += g[i]; c += g[i] * conj(E1[i]); }
  a /= Nx; b /= Nx; c /= Nx;
  for (int i = 0; i < Nx; i++) g[i] -= a * conj(E1[i]) + b + c * E1[i];
}
struct Coef { vector<double> V; vector<C> U; };
void coef(const vector<C> &w, Coef &c) {
  for (int i = 0; i < Nx; i++) { double a = norm(w[i]); c.V[i] = 3 * a * a; c.U[i] = 2 * a * w[i] * w[i]; }
}
int main(int argc, char **argv) {
  M = atoi(argv[1]); W = atoi(argv[2]); Lc = atoi(argv[3]); amp = atof(argv[4]); T = atof(argv[5]); int seed = atoi(argv[6]); n2 = atoi(argv[7]);
  K = 10 * M; Nx = 1; while (Nx < 6 * K * Lc) Nx *= 2;
  dt = 2 * M_PI / 4 / (double(K) * K); NT = (long)ceil(T / dt); dt = T / NT;
  double len = 2 * M_PI * Lc, dx = len / Nx, nrm = 1 / sqrt(len);
  { vector<C> t(Nx); PF = fftw_plan_dft_1d(Nx, (fc)t.data(), (fc)t.data(), -1, 0u | 2u); PB = fftw_plan_dft_1d(Nx, (fc)t.data(), (fc)t.data(), 1, 0u | 2u); }
  E1.resize(Nx); kk.resize(Nx);
  for (int i = 0; i < Nx; i++) { E1[i] = exp(C(0, i * dx)); int j = i < Nx / 2 ? i : i - Nx; kk[i] = double(j) / Lc; }
  vector<C> full(Nx), half(Nx), fullb(Nx), halfb(Nx);
  for (int i = 0; i < Nx; i++) {
    bool ok = fabs(kk[i]) <= K && !(fabs(kk[i]) < 1e-9 || fabs(fabs(kk[i]) - 1) < 1e-9);
    double k2 = kk[i] * kk[i];
    full[i] = ok ? exp(C(0, -k2 * dt)) / double(Nx) : 0; half[i] = ok ? exp(C(0, -k2 * dt / 2)) : 0;
    fullb[i] = ok ? exp(C(0, k2 * dt)) / double(Nx) : 0; halfb[i] = ok ? exp(C(0, k2 * dt / 2)) : 0;
  }
  mt19937_64 gen(seed); normal_distribution<double> nd;
  vector<C> rho(Nx, 0), v2h(Nx, 0), en[2];
  en[0].assign(Nx, 0); en[1].assign(Nx, 0);
  for (int j = -K * Lc; j <= K * Lc; j++) {
    double k = double(j) / Lc; int i = idx(j);
    C g(nd(gen), nd(gen)), g0(nd(gen), nd(gen)), g1(nd(gen), nd(gen));
    if (half[i] == C(0)) continue;
    double s = amp * nrm / sqrt(1 + k * k);
    if (fabs(k - 6 * M) <= W) { en[0][i] = s * g0; en[1][i] = s * g1; }
    else if (fabs(k) <= 9 * M) rho[i] = s * g;
    if (fabs(k + 2 * M) <= min(6 * W, M)) v2h[i] = rho[i];
  }
  vector<C> e1h(Nx);
  for (int i = 0; i < Nx; i++) e1h[i] = en[1][i] - en[0][i];
  int na = 2 * W * Lc + 1, nb = 4 * W * Lc + 1, NA = 2 * na, NB = 2 * nb, NF = NA + NB;
  vector<double> q[2], b0[2], bv[3];
  double ki[4] = {6.0 * M, -2.0 * M, 3.0 * M, 7.0 * M}; int nk = 2 * n2 * Lc + 1;
  for (int nu = 0; nu < 2; nu++) {
    q[nu].assign(NA * NB, 0); b0[nu].assign(NA * NB, 0);
    vector<C> u0(Nx), u(Nx), Z(Nx, 0), p(Nx), z(Nx), w(Nx), wh(Nx), g(Nx), Zh(Nx), uh(Nx);
    Coef c0{vector<double>(Nx), vector<C>(Nx)}, c1{vector<double>(Nx), vector<C>(Nx)};
    for (int i = 0; i < Nx; i++) u0[i] = rho[i] + en[nu][i];
    auto kicku = [&](double h) {  // u -> kick; leaves c0 (start), c1 (middle), wh (middle)
      for (int i = 0; i < Nx; i++) { w[i] = p[i] + u[i]; double a = norm(w[i]); g[i] = a * a * w[i]; }
      phi_(g.data()); coef(w, c0);
      for (int i = 0; i < Nx; i++) { uh[i] = u[i] - C(0, h / 2) * g[i]; wh[i] = p[i] + uh[i]; }
      for (int i = 0; i < Nx; i++) { double a = norm(wh[i]); g[i] = a * a * wh[i]; }
      phi_(g.data()); coef(wh, c1);
      for (int i = 0; i < Nx; i++) u[i] -= C(0, h) * g[i];
    };
    auto kickl = [&](C *F, C *Fh, C *gg, double h, const C *src) {
      for (int i = 0; i < Nx; i++) { C a = src ? F[i] + src[i] : F[i]; gg[i] = c0.V[i] * a + c0.U[i] * conj(a); }
      phi_(gg);
      for (int i = 0; i < Nx; i++) Fh[i] = F[i] - C(0, h / 2) * gg[i];
      for (int i = 0; i < Nx; i++) { C a = src ? Fh[i] + src[i] : Fh[i]; gg[i] = c1.V[i] * a + c1.U[i] * conj(a); }
      phi_(gg);
      for (int i = 0; i < Nx; i++) F[i] -= C(0, h) * gg[i];
    };
    auto lin = [&](C *F, const vector<C> &m) { fwd(F); for (int i = 0; i < Nx; i++) F[i] *= m[i]; bwd(F); };
    // forward u
    for (int i = 0; i < Nx; i++) u[i] = u0[i] * half[i];
    bwd(u.data());
    for (long n = 0; n < NT; n++) { lowpath((n + 0.5) * dt, p, z); kicku(dt); if (n < NT - 1) lin(u.data(), full); }
    // backward (u, Z), starting right after the last kick (t = T - dt/2; Z vanishes at T, so Z = 0 there up to O(dt))
    double al = 0; vector<C> A4(4 * nk, 0), T4(4 * nk, 0), rh(Nx), Vh(Nx);
    auto lam = [&](int i, int m) { double k = double(m - n2 * Lc) / Lc; return 2 * ki[i] * k + k * k; };
    for (long n = NT - 1; n >= 0; n--) {
      lowpath((n + 0.5) * dt, p, z); kicku(-dt); kickl(Z.data(), Zh.data(), g.data(), -dt, z.data());
      double m = 0;
      for (int i = 0; i < Nx; i++) { double r = 12 * norm(wh[i]) * real(conj(wh[i]) * (z[i] + Zh[i])); m += r; rh[i] = r / Nx; }
      al += dt * m / Nx; fwd(rh.data());
      for (int i = 0; i < 4; i++) for (int j = 0; j < nk; j++) { double l = lam(i, j); A4[i * nk + j] = exp(C(0, l * dt)) * A4[i * nk + j] + dt * exp(C(0, l * dt / 2)) * rh[idx(j - n2 * Lc)]; }
      if (n > 0) { lin(u.data(), fullb); lin(Z.data(), fullb); }
    }
    double errb = 0;  // the backward run has to reproduce u at t = dt/2
    { vector<C> t(Nx); for (int i = 0; i < Nx; i++) t[i] = u0[i] * half[i]; bwd(t.data()); for (int i = 0; i < Nx; i++) errb = max(errb, abs(t[i] - u[i])); u = t; }
    // forward (u, Z, xi, zeta)
    vector<vector<C>> F(NF, vector<C>(Nx, 0)), Fh(NF, vector<C>(Nx)), G(NF, vector<C>(Nx));
    for (int a = 0; a < na; a++) { int i = idx(3 * M * Lc - W * Lc + a); F[2 * a][i] = nrm; F[2 * a + 1][i] = C(0, nrm); }
    for (int b = 0; b < nb; b++) { int i = idx(7 * M * Lc - 2 * W * Lc + b); F[NA + 2 * b][i] = nrm; F[NA + 2 * b + 1][i] = C(0, nrm); }
    for (auto &f : F) { for (int i = 0; i < Nx; i++) f[i] *= half[i]; bwd(f.data()); }
    double th = 0; vector<C> wl(Nx), zl(Nx), s1(Nx), s2(Nx), bb(na * nb, 0), d1(Nx), d2(Nx), bb2(na * nb, 0), bb3(na * nb, 0), g2(Nx), g3(Nx), aa(Nx), tt(Nx);
    for (long n = 0; n < NT; n++) {
      double tm = (n + 0.5) * dt;
      lowpath(tm, p, z); kicku(dt); kickl(Z.data(), Zh.data(), g.data(), dt, z.data());
      double mv = 0, mz = 0;
      for (int i = 0; i < Nx; i++) {
        C zt = z[i] + Zh[i], ww = wh[i]; double r = 12 * norm(ww) * real(conj(ww) * zt);
        d1[i] = r; d2[i] = 6.0 * norm(ww) * ww * zt + 2.0 * ww * ww * ww * conj(zt); mv += c1.V[i]; mz += r;
        wl[i] = uh[i]; zl[i] = Zh[i]; rh[i] = r / Nx; Vh[i] = c1.V[i] / Nx;
      }
      mv /= Nx; mz /= Nx;
      double thm = th + dt / 2 * mv, alm = al - dt / 2 * mz; th += dt * mv; al -= dt * mz;
#pragma omp parallel
      {
#pragma omp for schedule(static)
        for (int f = 0; f < NF; f++) {
          kickl(F[f].data(), Fh[f].data(), G[f].data(), dt, nullptr);
          if (f < NA) for (int i = 0; i < Nx; i++) G[f][i] = d1[i] * Fh[f][i] + d2[i] * conj(Fh[f][i]);
          lin(F[f].data(), full);
        }
#pragma omp for schedule(static)
        for (int a = 0; a < NA; a++) for (int b = 0; b < NB; b++) {
          const double *x = (const double *)G[a].data(), *y = (const double *)Fh[NA + b].data(); double s = 0;
#pragma omp simd reduction(+ : s)
          for (int i = 0; i < 2 * Nx; i++) s += x[i] * y[i];
          q[nu][a * NB + b] += dt * dx * s;
        }
      }
      // B_0
      fwd(wl.data()); fwd(zl.data());
      for (int i = 0; i < Nx; i++) {
        double s = fabs(kk[i]) <= n2 ? 1.0 / Nx : 0; wl[i] *= s; zl[i] *= s;
        if (e1h[i] != C(0)) s1[i] = e1h[i] * exp(C(0, -kk[i] * kk[i] * tm)); else s1[i] = 0;
        if (v2h[i] != C(0)) s2[i] = v2h[i] * exp(C(0, -kk[i] * kk[i] * tm)); else s2[i] = 0;
      }
      bwd(wl.data()); bwd(zl.data()); bwd(s1.data()); bwd(s2.data());
      C ph = exp(C(0, -2 * thm));
      fwd(rh.data()); fwd(Vh.data()); fill(aa.begin(), aa.end(), C(0)); fill(tt.begin(), tt.end(), C(0));
      for (int i = 0; i < 4; i++) for (int j = 0; j < nk; j++) {
        double l = lam(i, j); C e = exp(C(0, -l * dt / 2)), &x = A4[i * nk + j], &y = T4[i * nk + j]; int m = idx(j - n2 * Lc), mm = idx(-(j - n2 * Lc));
        C xm = e * x - dt / 2 * rh[m], ym = e * y + dt / 2 * Vh[m];
        x = e * e * x - dt * e * rh[m]; y = e * e * y + dt * e * Vh[m];
        if (i < 3) { aa[m] += xm; tt[m] += ym; } else { aa[mm] -= conj(xm); tt[mm] -= conj(ym); }
      }
      bwd(aa.data()); bwd(tt.data());
      for (int i = 0; i < Nx; i++) {
        C pb = conj(p[i] + wl[i]), zb = conj(z[i] + zl[i]);
        g[i] = (12.0 * pb * zb + C(0, 2 * alm) * 6.0 * pb * pb) * ph * s1[i] * s2[i];
        C at = (12.0 * pb * zb + C(0, 1) * aa[i] * 6.0 * pb * pb) * s1[i] * s2[i];
        g2[i] = at * ph; g3[i] = at * exp(C(0, -1) * tt[i]);
      }
      fwd(g.data()); fwd(g2.data()); fwd(g3.data());
      for (int a = 0; a < na; a++) for (int b = 0; b < nb; b++) {
        int ja = 3 * M * Lc - W * Lc + a, jb = 7 * M * Lc - 2 * W * Lc + b; double ka = double(ja) / Lc, kb = double(jb) / Lc;
        C e = dt / Nx * exp(C(0, -(ka * ka - kb * kb) * tm)); int m = idx(jb - ja);
        bb[a * nb + b] += e * g[m]; bb2[a * nb + b] += e * g2[m]; bb3[a * nb + b] += e * g3[m];
      }
      if (n < NT - 1) { lin(u.data(), full); lin(Z.data(), full); }
    }
    for (int a = 0; a < na; a++) for (int b = 0; b < nb; b++) {
      C c = bb[a * nb + b];
      b0[nu][(2 * a) * NB + 2 * b] = real(c); b0[nu][(2 * a + 1) * NB + 2 * b] = -imag(c);
      b0[nu][(2 * a) * NB + 2 * b + 1] = imag(c); b0[nu][(2 * a + 1) * NB + 2 * b + 1] = real(c);
    }
    if (nu == 0) for (int v = 0; v < 3; v++) {
      bv[v].assign(NA * NB, 0);
      for (int a = 0; a < na; a++) for (int b = 0; b < nb; b++) {
        C c = v == 0 ? bb[a * nb + b] : v == 1 ? bb2[a * nb + b] : bb3[a * nb + b];
        bv[v][(2 * a) * NB + 2 * b] = real(c); bv[v][(2 * a + 1) * NB + 2 * b] = -imag(c);
        bv[v][(2 * a) * NB + 2 * b + 1] = imag(c); bv[v][(2 * a + 1) * NB + 2 * b + 1] = real(c);
      }
    }
    double zT = 0, uz = 0; for (int i = 0; i < Nx; i++) { zT = max(zT, abs(Z[i])); uz = max(uz, abs(wh[i])); }
    fprintf(stderr, "nu=%d  Nx=%d NT=%ld  reversal error %.1e  |Z(T)| %.1e  alpha(T) %.1e  sup|u| %.2f\n", nu, Nx, NT, errb, zT, al, uz);
  }
  auto hs = [&](function<double(int)> f) { double s = 0; for (int i = 0; i < NA * NB; i++) s += f(i) * f(i); return sqrt(s); };
  printf("M=%3d W=%2d L=%d amp=%.2f T=%.2f seed=%d n2=%2d | |q0| %.2e |q1-q0| %.2e |B0| %.2e | rel. error, projection:", M, W, Lc, amp, T, seed, n2,
         hs([&](int i) { return q[0][i]; }), hs([&](int i) { return q[1][i] - q[0][i]; }), hs([&](int i) { return bv[1][i]; }));
  for (int v = 0; v < 3; v++) {
    double nB = hs([&](int i) { return bv[v][i]; }), sp = 0;
    for (int i = 0; i < NA * NB; i++) sp += (q[1][i] - q[0][i]) * bv[v][i];
    printf("  (%c) %.3f %.3f", 'a' + v, hs([&](int i) { return q[1][i] - q[0][i] - bv[v][i]; }) / nB, sp / nB / nB);
  }
  printf("  | (b)-(c) %.3f\n", hs([&](int i) { return bv[1][i] - bv[2][i]; }) / hs([&](int i) { return bv[1][i]; }));
  char fn[200]; snprintf(fn, 200, "../out/pk_M%d_L%d_s%d.bin", M, Lc, seed); FILE *f = fopen(fn, "wb");
  int hd[4] = {NA, NB, W, Lc}; fwrite(hd, 4, 4, f); fwrite(q[0].data(), 8, NA * NB, f); fwrite(q[1].data(), 8, NA * NB, f);
  for (int v = 0; v < 3; v++) fwrite(bv[v].data(), 8, NA * NB, f);
  fclose(f);
}
