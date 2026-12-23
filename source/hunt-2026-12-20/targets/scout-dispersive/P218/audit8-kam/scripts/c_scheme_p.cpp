// AUDIT8-KAM, script c (C++ part).  The scheme of Sections 12/13 (Theorem G) on a finite chain, any number of rings, ALL modes opened, for
//   f(t) = lam t^p + c t^{p+1}, any p >= 1.  Extension of audit7-kam/scripts/f_full_torus.cpp (p = 1) by the same auditor.
//   stage m+1:  (12.3)  Rot = eigenvectors of B_{m+1} = B^0_{m+1}+D (block out_m u in_{m+1});  K, P^sm;
//               Prop. 30: chi_3,...,chi_Dmax in the OLD ANGLES and all new modes (monomials with |l| <= 1, (k,alpha-beta) != 0 are removed);
//               Op: the shell modes and the modes of ring m+1 that are not in out_{m+1} are opened;   KAM steps (Prop. 24/29), diagonal normal operator.
//   After the last ring there is no normal mode left: the torus has the dimension of the phase space.
// Functions: sum c*exp(i k.th) y^l z^a zbar^b with packed 128 bit keys. Input from f_full_torus.py.
#include <algorithm>
#include <cmath>
#include <complex>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
#include <vector>
using namespace std;
typedef complex<double> cd;
typedef unsigned __int128 key;
typedef vector<vector<double>> Mat;
static int b, nn, DEG = 6;
static double THR = 1e-13, Rcur, Rh;                // two radii as in Prop. 29: Rcur for the terms of degree <= 2, Rh for the terms of degree >= 3
static vector<double> S_;
struct T { key k; cd c; };
typedef vector<T> P;
struct H { size_t operator()(key x) const { uint64_t u = (uint64_t)x, v = (uint64_t)(x >> 64); u ^= v * 0x9E3779B97F4A7C15ULL + (u << 6) + (u >> 2); u ^= u >> 31; u *= 0xBF58476D1CE4E5B9ULL; u ^= u >> 29; return u; } };
typedef unordered_map<key, cd, H> M;
static inline int K(key k, int j) { return int((k >> (7 * j)) & 127) - 64; }
static inline int L(key k, int j) { return int((k >> (7 * b + 3 * j)) & 7); }
static inline int A(key k, int x) { return int((k >> (10 * b + 4 * x)) & 15); }
static inline int B(key k, int x) { return int((k >> (10 * b + 4 * nn + 4 * x)) & 15); }
static key OFF;
static key one(int s) { return ((key)1) << s; }
static key uK(int j) { return one(7 * j); }
static key uL(int j) { return one(7 * b + 3 * j); }
static key uA(int x) { return one(10 * b + 4 * x); }
static key uB(int x) { return one(10 * b + 4 * nn + 4 * x); }
static void layout(int b_, int n_) { b = b_; nn = n_; OFF = 0; for (int j = 0; j < b; j++) OFF += ((key)64) << (7 * j); if (10 * b + 8 * nn > 127) { printf("key too long\n"); exit(3); } }
static int deg(key k) { int d = 0; for (int j = 0; j < b; j++) d += 2 * L(k, j); for (int x = 0; x < nn; x++) d += A(k, x) + B(k, x); return d; }
static int k1(key k) { int d = 0; for (int j = 0; j < b; j++) d += abs(K(k, j)); return d; }
static double sk(key k) { double d = 0; for (int j = 0; j < b; j++) d += S_[j] * abs(K(k, j)); return d; }
static double sz(const T &t) { int d = deg(t.k); return abs(t.c) * pow(d <= 2 ? Rcur : Rh, d - 2) * exp(sk(t.k)); }
static P pack(const M &m) {
    P out; vector<pair<double, T>> v;
    for (auto &q : m) { T t{q.first, q.second}; double s = sz(t); if (s > THR) v.push_back({s, t}); }
    sort(v.begin(), v.end(), [](const pair<double, T> &x, const pair<double, T> &y) { return x.first > y.first; });
    out.reserve(v.size()); for (auto &q : v) out.push_back(q.second); return out;
}
static P add(const P &x, const P &y, double s = 1) { M m; m.reserve(2 * (x.size() + y.size())); for (auto &t : x) m[t.k] += t.c; for (auto &t : y) m[t.k] += s * t.c; return pack(m); }
static P mul(const P &x, const P &y) { M m; for (auto &s : x) for (auto &t : y) { if (deg(s.k) + deg(t.k) > DEG) continue; m[s.k + t.k - OFF] += s.c * t.c; } return pack(m); }
static P br(const P &G, const P &F) {            // {G,F} = sum_j (G_th F_y - G_y F_th) - i sum_x (G_z F_zb - G_zb F_z)
    M m; m.reserve(1 << 16); vector<double> sg(G.size()); vector<int> dg(G.size());
    for (size_t i = 0; i < G.size(); i++) { sg[i] = sz(G[i]) * (1 + k1(G[i].k)); dg[i] = deg(G[i].k); }
    vector<double> sm(sg); for (size_t i = sm.size(); i-- > 1;) sm[i - 1] = max(sm[i - 1], sm[i]);
    for (auto &f : F) {
        double sf = sz(f) * (1 + k1(f.k)) * 40; int df = deg(f.k);
        for (size_t i = 0; i < G.size(); i++) {
            if (sm[i] * sf < THR * 1e-2) break;
            if (dg[i] + df - 2 > DEG || sg[i] * sf < THR * 1e-2) continue;
            const T &g = G[i]; cd p = g.c * f.c; key kk = g.k + f.k - OFF;
            for (int j = 0; j < b; j++) { int w = K(g.k, j) * L(f.k, j) - L(g.k, j) * K(f.k, j); if (w) m[kk - uL(j)] += cd(0, w) * p; }
            for (int x = 0; x < nn; x++) { int w = A(g.k, x) * B(f.k, x) - B(g.k, x) * A(f.k, x); if (w) m[kk - uA(x) - uB(x)] += cd(0, -w) * p; }
        }
    }
    return pack(m);
}
static P lie(const P &f, const P &F) { P a = f, sum = f; double fact = 1; for (int n = 1; n <= 20; n++) { a = br(a, F); fact *= n; if (a.empty()) break; sum = add(sum, a, 1 / fact); } return sum; }
static double norm(const P &p, double r) {       // |P|_{s,r,1} by definition
    vector<double> ny(b + 1), nt(b + 1), nz(2 * nn + 1), nzz(4 * nn * nn + 1);
    for (auto &t : p) {
        double e = abs(t.c) * exp(sk(t.k)); int d = deg(t.k); double w = pow(r, d - 2);
        for (int j = 0; j < b; j++) { ny[j] += e * L(t.k, j) * w; nt[j] += e * abs(K(t.k, j)) * w; }
        int c[64]; for (int x = 0; x < nn; x++) { c[x] = A(t.k, x); c[nn + x] = B(t.k, x); }
        for (int x = 0; x < 2 * nn; x++) if (c[x]) { nz[x] += e * c[x] * w; for (int y = 0; y < 2 * nn; y++) nzz[x * 2 * nn + y] += e * c[x] * (c[y] - (x == y)) * w; }
    }
    double o = 0; for (auto *v : {&ny, &nt, &nz, &nzz}) for (double q : *v) o = max(o, q); return o;
}
static P part(const P &p, int lo, int hi) { P o; for (auto &t : p) { int d = deg(t.k); if (d >= lo && d <= hi) o.push_back(t); } return o; }
static P conj_(const P &p) { P o; for (auto &t : p) { key k = OFF; for (int j = 0; j < b; j++) { int q = K(t.k, j); if (q >= 0) k -= (key)q * uK(j); else k += (key)(-q) * uK(j); k += (key)L(t.k, j) * uL(j); } for (int x = 0; x < nn; x++) k += (key)B(t.k, x) * uA(x) + (key)A(t.k, x) * uB(x); o.push_back({k, conj(t.c)}); } return o; }
static P scale(P p, double s) { for (auto &t : p) t.c *= s; return p; }
static FILE *ff;
static void dump(const char *name, const P &p) {
    fprintf(ff, "GEN %s %d %d %zu\n", name, b, nn, p.size());
    for (auto &t : p) { for (int j = 0; j < b; j++) fprintf(ff, "%d ", K(t.k, j)); for (int j = 0; j < b; j++) fprintf(ff, "%d ", L(t.k, j)); for (int x = 0; x < nn; x++) fprintf(ff, "%d ", A(t.k, x)); for (int x = 0; x < nn; x++) fprintf(ff, "%d ", B(t.k, x)); fprintf(ff, "%.17g %.17g\n", t.c.real(), t.c.imag()); }
}
// f(theta,y,z) in layout (b,n1); z_a = sum_c Z[a][c] q_c; result in layout (b,n2)
static void sub_(key base, cd c, const vector<pair<int, int>> &fac, size_t i, const Mat &Z, M &m) { if (i == fac.size()) { m[base] += c; return; } for (int q = 0; q < nn; q++) { double e = Z[fac[i].first][q]; if (fabs(e) > 1e-18) sub_(base + (fac[i].second ? uB(q) : uA(q)), c * e, fac, i + 1, Z, m); } }
static P linsub(const P &f, int n1, const Mat &Z, int n2) {
    int b0 = b; layout(b0, n1); struct R { vector<int> k, l; vector<pair<int, int>> fac; cd c; }; vector<R> v;
    for (auto &t : f) { R r; r.c = t.c; for (int j = 0; j < b; j++) { r.k.push_back(K(t.k, j)); r.l.push_back(L(t.k, j)); } for (int x = 0; x < nn; x++) { for (int i = 0; i < A(t.k, x); i++) r.fac.push_back({x, 0}); for (int i = 0; i < B(t.k, x); i++) r.fac.push_back({x, 1}); } v.push_back(r); }
    layout(b0, n2); M m;
    for (auto &r : v) { key base = 0; for (int j = 0; j < b; j++) base += (key)(r.k[j] + 64) * uK(j) + (key)r.l[j] * uL(j); sub_(base, r.c, r.fac, 0, Z, m); }
    return pack(m);
}
// Op: q_c = (R_c+y_c)^{1/2}e^{-i th_c} for ang[c] >= 0 (new angle number), q_a = z_{nor[a]} otherwise
static P open(const P &f, int n1, const vector<int> &ang, const vector<int> &nor, const vector<double> &R, int b2, int n2) {
    int b0 = b; layout(b0, n1); struct Q { vector<int> k, l, a, c; cd v; }; vector<Q> w;
    for (auto &t : f) { Q q; q.v = t.c; for (int j = 0; j < b; j++) { q.k.push_back(K(t.k, j)); q.l.push_back(L(t.k, j)); } for (int x = 0; x < nn; x++) { q.a.push_back(A(t.k, x)); q.c.push_back(B(t.k, x)); } w.push_back(q); }
    layout(b2, n2); M m;
    for (auto &q : w) {
        key base = OFF; int d0 = 0; for (int j = 0; j < b0; j++) { base += (key)(q.k[j] + 64) * uK(j) - (key)64 * uK(j) + (key)q.l[j] * uL(j); d0 += 2 * q.l[j]; }
        vector<pair<int, int>> op;               // (angle, exponent p of (R+y)^{p/2})
        for (int x = 0; x < n1; x++) { int a = q.a[x], c = q.c[x]; if (ang[x] >= 0) { int s = c - a; if (s >= 0) base += (key)s * uK(ang[x]); else base -= (key)(-s) * uK(ang[x]); if (a + c) op.push_back({ang[x], a + c}); } else { base += (key)a * uA(nor[x]) + (key)c * uB(nor[x]); d0 += a + c; } }
        if (d0 > DEG) continue;
        vector<pair<key, double>> cur = {{base, 1.}}; vector<int> dc = {d0};
        for (auto &o : op) { vector<pair<key, double>> nx; vector<int> dn; double h = 0.5 * o.second; for (size_t i = 0; i < cur.size(); i++) { double co = 1; for (int l = 0; dc[i] + 2 * l <= DEG && l <= 7; l++) { if (l) co *= (h - l + 1) / l; if (co == 0) break; nx.push_back({cur[i].first + (key)l * uL(o.first), cur[i].second * co * pow(R[o.first], h - l)}); dn.push_back(dc[i] + 2 * l); } } cur = nx; dc = dn; }
        for (auto &c : cur) m[c.first] += q.v * c.second;
    }
    return pack(m);
}
static P kam(P &Pn, vector<double> &om, vector<double> &Om, double &r, int stage, int nu, double etamin) {
    Rcur = r; Pn = add(Pn, P()); double e = norm(part(Pn, 0, 2), r), ehi = norm(part(Pn, 3, 99), Rh); P R, hatN; M fm; double md = 9; int kmax = 0;
    for (auto &t : Pn) {
        if (deg(t.k) > 2) continue; bool k0 = k1(t.k) == 0, diag = true; double dv = 0;
        for (int j = 0; j < b; j++) dv -= K(t.k, j) * om[j];
        for (int x = 0; x < nn; x++) { int a = A(t.k, x), c = B(t.k, x); if (a != c) diag = false; dv += (a - c) * Om[x]; }
        if (k0 && diag) { hatN.push_back(t); continue; }
        kmax = max(kmax, k1(t.k)); md = min(md, fabs(dv)); R.push_back(t); fm[t.k] += -t.c / cd(0, dv);
    }
    P F = pack(fm), mR = scale(R, -1), Pp = add(add(Pn, hatN, -1), R, -1), a1 = mR, a2 = Pn; double fact = 1, Fn = norm(F, r);
    for (int n = 1; n <= 20; n++) { a2 = br(a2, F); fact *= n; Pp = add(Pp, a2, 1 / fact); if (n >= 2) { a1 = br(a1, F); Pp = add(Pp, a1, 1 / fact); } if (a2.empty() && (n < 2 || a1.empty())) break; }
    double dom = 0; for (auto &t : hatN) { for (int j = 0; j < b; j++) if (L(t.k, j)) { om[j] += t.c.real(); dom = max(dom, abs(t.c)); } for (int x = 0; x < nn; x++) if (A(t.k, x)) { Om[x] += t.c.real(); dom = max(dom, abs(t.c)); } }
    double r2 = max(pow(max(e, 1e-30), 0.3), etamin) * r;
    printf("  stage %d, KAM step %d: r=%.2e |P^low|=%.3e |P^high|=%.2e |F|=%.2e (%zu terms, |k|<=%d), smallest divisor %.2g, frequency change %.1e; after: |P_+^low|=%.2e, %zu terms\n", stage, nu, r, e, ehi, Fn, F.size(), kmax, md, dom, norm(part(Pp, 0, 2), r2), Pp.size());
    fflush(stdout); Pn = Pp; r = r2; Rcur = r; Pn = add(Pn, P()); return F;
}
static double rd() { double v; if (scanf("%lf", &v) != 1) exit(1); return v; }
static int ri() { return (int)rd(); }
static Mat rm(int n, int m) { Mat a(n, vector<double>(m)); for (auto &x : a) for (auto &y : x) y = rd(); return a; }
static void jacobi(Mat A_, vector<double> &w, Mat &V) { int n = A_.size(); V.assign(n, vector<double>(n)); for (int i = 0; i < n; i++) V[i][i] = 1;
    for (int s = 0; s < 60; s++) for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) { if (fabs(A_[p][q]) < 1e-300) continue; double th = (A_[q][q] - A_[p][p]) / (2 * A_[p][q]), t = (th >= 0 ? 1 : -1) / (fabs(th) + sqrt(th * th + 1)), c = 1 / sqrt(t * t + 1), s_ = t * c;
        for (int k = 0; k < n; k++) { double x = A_[k][p], y = A_[k][q]; A_[k][p] = c * x - s_ * y; A_[k][q] = s_ * x + c * y; } for (int k = 0; k < n; k++) { double x = A_[p][k], y = A_[q][k]; A_[p][k] = c * x - s_ * y; A_[q][k] = s_ * x + c * y; } for (int k = 0; k < n; k++) { double x = V[k][p], y = V[k][q]; V[k][p] = c * x - s_ * y; V[k][q] = s_ * x + c * y; } }
    w.resize(n); for (int i = 0; i < n; i++) w[i] = A_[i][i]; }
// (sum g_q q_q)^e = sum over gamma of e!/gamma! prod g^gamma q^gamma
static void pw_(const vector<double> &g, size_t i, int left, double c, vector<int> &ga, vector<pair<vector<int>, double>> &o) { if (i + 1 == g.size()) { ga[i] = left; double f = c; for (int q = 1; q <= left; q++) f *= g[i] / q; o.push_back({ga, f}); return; } double f = c; for (int q = 0; q <= left; q++) { if (q) f *= g[i] / q; ga[i] = q; pw_(g, i + 1, left - q, f, ga, o); } }
static vector<pair<vector<int>, double>> powers(const vector<double> &g, int e) { vector<pair<vector<int>, double>> o; vector<int> ga(g.size()); double f = 1; for (int q = 2; q <= e; q++) f *= q; pw_(g, 0, e, f, ga, o); return o; }
static int l1_(key k) { int d = 0; for (int j = 0; j < b; j++) d += L(k, j); return d; }
static bool act_(key k) { if (k1(k)) return false; for (int x = 0; x < nn; x++) if (A(k, x) != B(k, x)) return false; return true; }    // function of the actions?
static double tp(const vector<double> &u, const vector<double> &v, int p) { double t = 0; for (size_t x = 0; x < u.size(); x++) t += u[x] * u[x] * pow(v[x] * v[x], p); return t; }
static double coef(const P &p, key k) { for (auto &t : p) if (t.k == k) return t.c.real(); return 0; }

int main() {
    if (getenv("THR")) THR = atof(getenv("THR"));
    double lam = rd(), c2 = rd(), eps = rd(); int p_ = ri(), M_ = ri(); vector<int> DMAX(M_), DEGN(M_), DEGK(M_); for (int i = 0; i < M_; i++) { DMAX[i] = ri(); DEGN[i] = ri(); DEGK[i] = ri(); } int steps = ri(); double rfac = rd(), etamin = rd();
    ff = fopen("f_gen.txt", "w"); fprintf(ff, "RINGS %d\n", M_);
    vector<double> om, Om, RHO; P Pn, ub; int nout = 0, Nold = 0; vector<vector<double>> psi_all;   // psi_all[label] = vector over sites; label order: opened modes in order of opening
    vector<vector<double>> psi_out; vector<double> psi_last; layout(0, 0);
    vector<vector<double>> Tpsi;                  // psi_n(x) for opened modes, all sites
    int Ntot = ri();
    for (int m = 1; m <= M_; m++) {
        int Dmax = DMAX[m - 1], DEGn = DEGN[m - 1], DEGk = DEGK[m - 1], n = ri(), nin = ri(), no = ri(); vector<double> E(n); for (auto &x : E) x = rd(); Mat psi = rm(n, n); int nb = nout + nin, nnew = nout + n; vector<double> rho_new(nnew - no); for (auto &x : rho_new) x = rd(); double rhigh = rd(); if (getenv("RHIGH") && rhigh > 0) rhigh = atof(getenv("RHIGH"));     // rhob: 1.5 times the largest amplitude of the next stage
        // new modes: 0..nb-1 = shell modes (block out_{m-1} u in_m), nb.. = other modes of ring m (order of the ring), the last `no' are out_m
        Mat BB(nb, vector<double>(nb)); for (int a = 0; a < nout; a++) BB[a][a] = Om[a]; for (int a = 0; a < nin; a++) BB[nout + a][nout + a] = E[a];
        for (int a = 0; a < nout; a++) for (int c = 0; c < nin; c++) BB[a][nout + c] = BB[nout + c][a] = eps * psi_last[a] * psi[0][c];
        vector<double> mu; Mat eta; if (nb) jacobi(BB, mu, eta);
        Mat Zo(nout, vector<double>(nnew)), Zn(n, vector<double>(nnew)); for (int a = 0; a < nout; a++) for (int c = 0; c < nb; c++) Zo[a][c] = eta[a][c]; for (int a = 0; a < n; a++) { if (a < nin) for (int c = 0; c < nb; c++) Zn[a][c] = eta[nout + a][c]; else Zn[a][nb + a - nin] = 1; }
        vector<double> Omn(nnew); for (int c = 0; c < nb; c++) Omn[c] = mu[c]; for (int a = nin; a < n; a++) Omn[nb + a - nin] = E[a];
        double amp = 0; for (double q : rho_new) amp = max(amp, q); amp = sqrt(amp); Rcur = Rh = 1.5 * amp; DEG = DEGn;
        printf("STAGE %d: ring of %d sites, block of %d shell modes, %d modes opened, %d normal modes kept, old angles %d; amplitudes about %.2e\n", m, n, nb, nnew - no, no, (int)om.size(), amp);
        if (nb) { printf("  mu ="); for (double q : mu) printf(" %.6f", q); printf(";  eta^2 ="); for (int c = 0; c < nb; c++) { printf(" ("); for (int a = 0; a < nb; a++) printf("%.3f ", eta[a][c] * eta[a][c]); printf(")"); } printf("\n"); }
        // K = P^high(theta,y,Rot q) + quartic term of the ring; P^sm = P^low + coupling without the block entries
        int bold = om.size(); P Phi = Pn, Phigh, Plow; layout(bold, nout); Phigh = part(Pn, 3, 99); Plow = part(Pn, 0, 2);
        P Kk = linsub(Phigh, nout, Zo, nnew), Ps = linsub(Plow, nout, Zo, nnew); layout(bold, nnew);
        { M mm; for (int x = 0; x < n; x++) { vector<double> g(nnew); for (int q = 0; q < nnew; q++) for (int a = 0; a < n; a++) g[q] += psi[x][a] * Zn[a][q];
              for (int e = p_ + 1; e <= p_ + 2 && 2 * e <= DEGn; e++) { double gc = e == p_ + 1 ? lam / e : c2 / e; if (gc == 0) continue; vector<pair<vector<int>, double>> w = powers(g, e);
                  for (auto &u : w) for (auto &v : w) { double c = gc * u.second * v.second; if (fabs(c) < 1e-24) continue; key kk = OFF; for (int q = 0; q < nnew; q++) kk += (key)u.first[q] * uA(q) + (key)v.first[q] * uB(q); mm[kk] += c; } } }
          Kk = add(Kk, pack(mm)); }
        if (m > 1) { P U = linsub(ub, nout, Zo, nnew); layout(bold, nnew); P v; for (int q = 0; q < nnew; q++) { double c = 0; for (int a = 0; a < n; a++) c += psi[0][a] * Zn[a][q]; if (fabs(c) > 1e-20) v.push_back({OFF + uA(q), c}); }
              P w = mul(conj_(U), v); w = scale(add(w, conj_(w)), eps); M mm; for (auto &t : w) mm[t.k] += t.c;      // subtract the entries that are in the block
              for (int a = 0; a < nout; a++) for (int c = 0; c < nin; c++) for (int p = 0; p < nb; p++) for (int q = 0; q < nb; q++) { double e = eps * psi_last[a] * psi[0][c] * eta[a][p] * eta[nout + c][q]; mm[OFF + uB(p) + uA(q)] -= e; mm[OFF + uA(p) + uB(q)] -= e; } Ps = add(Ps, pack(mm)); }
        // boundary site of the ring: u_x o maps
        P un; for (int q = 0; q < nnew; q++) { double c = 0; for (int a = 0; a < n; a++) c += psi[n - 1][a] * Zn[a][q]; if (fabs(c) > 1e-20) un.push_back({OFF + uA(q), c}); }
        // psi^D_n on all sites (for the comparison of coefficients)
        vector<vector<double>> pn(nnew, vector<double>(Ntot)); for (int q = 0; q < nnew; q++) { for (int a = 0; a < nout; a++) for (int x = 0; x < Ntot; x++) pn[q][x] += Zo[a][q] * psi_out[a][x]; for (int x = 0; x < n; x++) for (int a = 0; a < n; a++) pn[q][Nold + x] += psi[x][a] * Zn[a][q]; }
        printf("  |K|_{s,R,1} = %.2e (degree 3 part %.1e), |P^sm|_{s,R,1} = %.2e at R = %.1e; terms %zu, %zu\n", norm(Kk, Rcur), norm(part(Kk, 3, 3), Rcur), norm(Ps, Rcur), Rcur, Kk.size(), Ps.size());
        fprintf(ff, "STAGE %d %d %d %d %d %d\n", m, bold, nout, nin, n, no); fprintf(ff, "ETA"); for (auto &v : eta) for (double q : v) fprintf(ff, " %.17g", q); fprintf(ff, "\n");
        for (int D = 3; D <= Dmax && !(m == 1 && getenv("NOCHI1")); D++) {
            M ch; double md = 9; size_t cnt = 0;
            for (auto &t : Kk) { if (deg(t.k) != D) continue; int l1 = 0; double dv = 0; bool tr = k1(t.k) == 0; for (int j = 0; j < b; j++) { l1 += L(t.k, j); dv -= K(t.k, j) * om[j]; } if (l1 > 1) continue; for (int x = 0; x < nn; x++) { int d = A(t.k, x) - B(t.k, x); if (d) tr = false; dv += d * Omn[x]; } if (tr) continue; md = min(md, fabs(dv)); cnt++; ch[t.k] += -t.c / cd(0, dv); }
            P chi = pack(ch); if (chi.empty()) continue;
            // (N_0+K) o X = N_0 + K + sum_{n>=1} ad^n K/n! + sum_{n>=1} ad^{n-1}(-K')/n!
            M kp; for (auto &t : Kk) { if (deg(t.k) != D) continue; int l1 = 0; bool tr = k1(t.k) == 0; for (int j = 0; j < b; j++) l1 += L(t.k, j); for (int x = 0; x < nn; x++) if (A(t.k, x) != B(t.k, x)) tr = false; if (l1 <= 1 && !tr) kp[t.k] -= t.c; }
            P a1 = pack(kp), a2 = Kk, sum = add(Kk, a1); double fact = 1; for (int q = 1; q <= 20; q++) { a2 = br(a2, chi); fact *= q; sum = add(sum, a2, 1 / fact); if (q >= 2) { a1 = br(a1, chi); sum = add(sum, a1, 1 / fact); } if (a2.empty() && (q < 2 || a1.empty())) break; }
            Kk = sum; Ps = lie(Ps, chi); un = lie(un, chi); dump("CHI", chi);
            printf("  chi_%d: %zu monomials, smallest divisor %.2e, |chi| = %.2e; K has %zu terms\n", D, cnt, md, norm(chi, Rcur), Kk.size()); fflush(stdout);
        }
        // Prop. 38(e): C_{n n0} = coefficient of y_n I_{n0}^p, or of I_{n0}^p in dZ/dI_n; (b'): degrees <= 2p+1 contain only old variables
        { double e1 = 0, e2 = 0, big = 0; for (int q = 0; q < nnew; q++) { for (int l = 0; l < bold; l++) { double t = lam * (p_ + 1) * tp(Tpsi[l], pn[q], p_), c = coef(Kk, OFF + uL(l) + (key)p_ * (uA(q) + uB(q))); e1 = max(e1, fabs(c - t)); big = max(big, fabs(t)); }
              for (int p = 0; p < nnew; p++) { double t = lam * (p_ + 1 - p_ * (p == q)) * tp(pn[p], pn[q], p_), c = coef(Kk, OFF + (key)p_ * (uA(q) + uB(q)) + uA(p) + uB(p)) * (p == q ? p_ + 1 : 1); e2 = max(e2, fabs(c - t)); } }
          printf("  Prop. 38(e): max|C_{l n0}-lam(p+1)T_{l n0}| = %.2e (largest %.2e), max|C_{n n0}-lam(p+1-p delta)T_{n n0}| = %.2e\n", e1, big, e2);
          double nw = 0, s1 = 0, s2 = 0; for (auto &t : Kk) { int d = deg(t.k); if (d > 2 * p_ + 1) continue; for (int q = nb; q < nnew; q++) if (A(t.k, q) + B(t.k, q)) nw = max(nw, abs(t.c)); if (l1_(t.k) <= 1) { if (act_(t.k)) s1 = max(s1, abs(t.c)); else s2 = max(s2, abs(t.c)); } }
          if (m > 1) printf("  Prop. 38(b'),(b): degrees <= 2p+1: largest coefficient with a new variable %.1e; |l| <= 1: functions of the actions %.2e, others %.1e\n", nw, s1, s2); }
        // Op
        vector<int> ang(nnew, -1), nor(nnew, -1); vector<double> R(bold + nnew - no, 0.); for (int j = 0; j < bold; j++) R[j] = RHO[j]; for (int c = 0; c < nnew - no; c++) { ang[c] = bold + c; R[bold + c] = rho_new[c]; } for (int a = 0; a < no; a++) nor[nnew - no + a] = a;
        int b2 = bold + nnew - no; for (int c = 0; c < nnew - no; c++) S_.push_back(0.1 * log(1 / rho_new[c])); DEG = DEGk; double rmin = 1; for (double q : rho_new) rmin = min(rmin, q); double r = rfac * sqrt(rmin);
        DEG = DEGn; P tot = add(Kk, Ps); DEG = DEGk; Rcur = r; Rh = max(r, rhigh); Pn = open(tot, nnew, ang, nor, R, b2, no); layout(bold, nnew); ub = open(un, nnew, ang, nor, R, b2, no); layout(b2, no); RHO = R;
        for (int c = 0; c < nnew - no; c++) { om.push_back(Omn[c]); Tpsi.push_back(pn[c]); } Om.assign(Omn.begin() + nnew - no, Omn.end());
        dump("OPEN", P()); 
        for (int nu = 0; nu < steps; nu++) { P F = kam(Pn, om, Om, r, m, nu, etamin); dump("F", F); ub = lie(ub, F); if (norm(part(Pn, 0, 2), r) < 1e-13) break; }
        // (E_m)(c1)-(c3)
        psi_out.clear(); psi_last.clear(); for (int a = 0; a < no; a++) { psi_out.push_back(pn[nnew - no + a]); psi_last.push_back(psi[n - 1][n - no + a]); }
        if (no) { for (int D = 3; D <= 2 * p_ + 1; D++) { P z, er; for (auto &t : Pn) if (deg(t.k) == D && l1_(t.k) <= 1) (act_(t.k) ? z : er).push_back(t); printf("  (E_%d)(c1): degree %d, |l| <= 1: |Z_D| = %.2e, |Err_D| = %.2e at radius %.1e; largest coefficients %.2e, %.2e\n", m, D, norm(z, Rh), norm(er, Rh), Rh, [&] { double q = 0; for (auto &t : z) q = max(q, abs(t.c)); return q; }(), [&] { double q = 0; for (auto &t : er) q = max(q, abs(t.c)); return q; }()); }
            // (c2), (c3): all monomials with k = 0, degree 2p+2, |l| <= 1 against the formula with v_x = sum psi_a(x) z_a, without the monomials alpha != beta
            M f; for (int x = 0; x < Ntot; x++) { vector<double> g(no); for (int a = 0; a < no; a++) g[a] = psi_out[a][x]; auto w = powers(g, p_ + 1), w1 = powers(g, p_);
                for (auto &u : w) { key kk = OFF; for (int a = 0; a < no; a++) kk += (key)u.first[a] * (uA(a) + uB(a)); f[kk] += lam / (p_ + 1) * u.second * u.second; }
                for (int l = 0; l < b; l++) for (auto &u : w1) { key kk = OFF + uL(l); for (int a = 0; a < no; a++) kk += (key)u.first[a] * (uA(a) + uB(a)); f[kk] += lam * (p_ + 1) * Tpsi[l][x] * Tpsi[l][x] * u.second * u.second; } }
            double e2 = 0, e3 = 0, m2 = 0, m3 = 0, ne = 0; M have; for (auto &t : Pn) if (deg(t.k) == 2 * p_ + 2 && l1_(t.k) <= 1 && k1(t.k) == 0) { have[t.k] = t.c; if (!f.count(t.k)) ne = max(ne, abs(t.c)); }
            for (auto &q : f) { double d = abs(have.count(q.first) ? have[q.first] - q.second : -q.second); if (l1_(q.first)) { e2 = max(e2, d); m2 = max(m2, abs(q.second)); } else { e3 = max(e3, d); m3 = max(m3, abs(q.second)); } }
            printf("  (E_%d)(c2),(c3): max error of the coefficients of degree 2p+2: |l| = 1: %.2e (largest %.2e), l = 0: %.2e (largest %.2e); monomials k = 0, alpha != beta: %.1e\n", m, e2, m2, e3, m3, ne); }
        nout = no; Nold += n;
    }
    fclose(ff); printf("OMEGA"); for (double q : om) printf(" %.17g", q); printf("\n");
    printf("PSI"); for (auto &v : Tpsi) for (double q : v) printf(" %.17g", q); printf("\n");
    return 0;
}
