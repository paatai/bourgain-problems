// AUDIT5E-KAM, script f (C++ part).  TWO STAGES of the scheme of Section 11 (p = 1), literally as in the text, on a chain of 8 sites:
//   ring B_1 = {0,1,2,3}, ring B_2 = {4,5,6,7} (a partition).  Modes = eigenfunctions of the two ring operators, numbered by their centres.
//   S^(1) = modes 0,1;  out_1 = modes 2 (active), 3 (not active);  in_2 = modes 4 (not active), 5 (active);  S^(2) = modes 6,7.
//   Stage 1: Birkhoff normal form chi_2..chi_J of ring 1 (Lemma 21), opening (11.3), KAM steps with diagonal normal operator (Prop. 24).
//   Stage 2: the same for ring 2 with much smaller actions; P_1^bd (Lemma 25), Y, shell block out_1 u in_2, rotation (b) by the eigenvectors of
//            B_2 = B_2^0+D (D from Omega^fin and Z), KAM steps on Lam_2.
// Functions: sum c*exp(i k.th) y^l z^a zbar^b, packed keys; kernel (add, mul, br, norm) taken from audit5d-kam/scripts/i_two_rings.cpp.
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <unordered_map>
#include <vector>
using namespace std;
typedef complex<double> cd;
typedef uint64_t u64;
typedef vector<vector<double>> Mat;
static int b, nn, DEG = 6, DEGB = 14;
static double THR = 1e-19, Rcur, S_[8];
struct T { u64 k; cd c; };
typedef vector<T> P;
struct H { size_t operator()(u64 x) const { x ^= x >> 31; x *= 0x9E3779B97F4A7C15ULL; x ^= x >> 29; return x; } };
typedef unordered_map<u64, cd, H> M;
static inline int K(u64 k, int j) { return int((k >> (6 * j)) & 63) - 32; }
static inline int L(u64 k, int j) { return int((k >> (6 * b + 3 * j)) & 7); }
static inline int A(u64 k, int x) { return int((k >> (9 * b + 3 * x)) & 7); }
static inline int B(u64 k, int x) { return int((k >> (9 * b + 3 * nn + 3 * x)) & 7); }
static u64 OFF;
static u64 uK(int j) { return 1ULL << (6 * j); }
static u64 uL(int j) { return 1ULL << (6 * b + 3 * j); }
static u64 uA(int x) { return 1ULL << (9 * b + 3 * x); }
static u64 uB(int x) { return 1ULL << (9 * b + 3 * nn + 3 * x); }
static void layout(int b_, int n_) { b = b_; nn = n_; OFF = 0; for (int j = 0; j < b; j++) OFF += 32ULL << (6 * j); if (9 * b + 6 * nn > 63) exit(3); }
static int deg(u64 k) { int d = 0; for (int j = 0; j < b; j++) d += 2 * L(k, j); for (int x = 0; x < nn; x++) d += A(k, x) + B(k, x); return d; }
static int k1(u64 k) { int d = 0; for (int j = 0; j < b; j++) d += abs(K(k, j)); return d; }
static double sk(u64 k) { double d = 0; for (int j = 0; j < b; j++) d += S_[j] * abs(K(k, j)); return d; }
static double sz(const T &t) { return abs(t.c) * pow(Rcur, deg(t.k)) * exp(sk(t.k)); }
static P pack(const M &m) {
    P out; vector<pair<double, T>> v;
    for (auto &q : m) { T t{q.first, q.second}; double s = sz(t); if (s > THR * Rcur * Rcur) v.push_back({s, t}); }
    sort(v.begin(), v.end(), [](const pair<double, T> &x, const pair<double, T> &y) { return x.first > y.first; });
    out.reserve(v.size()); for (auto &q : v) out.push_back(q.second); return out;
}
static P add(const P &x, const P &y, double s = 1) { M m; for (auto &t : x) m[t.k] += t.c; for (auto &t : y) m[t.k] += s * t.c; return pack(m); }
static P mul(const P &x, const P &y) {
    M m; for (auto &s : x) for (auto &t : y) { if (deg(s.k) + deg(t.k) > DEG) continue; m[s.k + t.k - OFF] += s.c * t.c; }
    return pack(m);
}
static P br(const P &G, const P &F) {            // {G,F} = sum_j (G_th F_y - G_y F_th) - i sum_x (G_z F_zb - G_zb F_z)
    M m; m.reserve(1 << 16);
    vector<double> sg(G.size()); vector<int> dg(G.size());
    for (size_t i = 0; i < G.size(); i++) { sg[i] = sz(G[i]) * (1 + k1(G[i].k)); dg[i] = deg(G[i].k); }
    vector<double> sm(sg); for (size_t i = sm.size(); i-- > 1;) sm[i - 1] = max(sm[i - 1], sm[i]);
    for (auto &f : F) {
        double sf = sz(f) * (1 + k1(f.k)) / (Rcur * Rcur) * 40; int df = deg(f.k);
        for (size_t i = 0; i < G.size(); i++) {
            if (sm[i] * sf < THR * Rcur * Rcur * 1e-2) break;
            if (dg[i] + df - 2 > DEG) continue;
            if (sg[i] * sf < THR * Rcur * Rcur * 1e-2) continue;
            const T &g = G[i]; cd p = g.c * f.c; u64 kk = g.k + f.k - OFF;
            for (int j = 0; j < b; j++) { int w = K(g.k, j) * L(f.k, j) - L(g.k, j) * K(f.k, j); if (w) m[kk - uL(j)] += cd(0, w) * p; }
            for (int x = 0; x < nn; x++) { int w = A(g.k, x) * B(f.k, x) - B(g.k, x) * A(f.k, x); if (w) m[kk - uA(x) - uB(x)] += cd(0, -w) * p; }
        }
    }
    return pack(m);
}
static P lie(const P &f, const P &F) { P a = f, sum = f; double fact = 1; for (int n = 1; n <= 16; n++) { a = br(a, F); fact *= n; if (a.empty()) break; sum = add(sum, a, 1 / fact); } return sum; }
static double norm(const P &p, double r) {           // |P|_{s,r,1} by definition, s = (S_j)
    vector<double> ny(b), nt(b), nz(2 * nn), nzz(4 * nn * nn);
    for (auto &t : p) {
        double e = abs(t.c) * exp(sk(t.k)); int d = deg(t.k); double w = pow(r, d - 2);
        for (int j = 0; j < b; j++) { ny[j] += e * L(t.k, j) * w; nt[j] += e * abs(K(t.k, j)) * w; }
        int c[16]; for (int x = 0; x < nn; x++) { c[x] = A(t.k, x); c[nn + x] = B(t.k, x); }
        for (int x = 0; x < 2 * nn; x++) if (c[x]) { nz[x] += e * c[x] * w; for (int y = 0; y < 2 * nn; y++) nzz[x * 2 * nn + y] += e * c[x] * (c[y] - (x == y)) * w; }
    }
    double o = 0; for (auto *v : {&ny, &nt, &nz, &nzz}) for (double q : *v) o = max(o, q); return o;
}
static double lownorm(const P &p, double r) { P lo; for (auto &t : p) if (deg(t.k) <= 2) lo.push_back(t); return norm(lo, r); }
static P conj_(const P &p) { P o; for (auto &t : p) { u64 k = OFF; for (int j = 0; j < b; j++) k += (u64)(int64_t)(-K(t.k, j)) * uK(j) + L(t.k, j) * uL(j); for (int x = 0; x < nn; x++) k += B(t.k, x) * uA(x) + A(t.k, x) * uB(x); o.push_back({k, conj(t.c)}); } return o; }
static FILE *ff;
static void dump(const char *name, int idx, const P &p) {
    for (auto &t : p) { fprintf(ff, "%s %d", name, idx); for (int j = 0; j < b; j++) fprintf(ff, " %d", K(t.k, j)); for (int j = 0; j < b; j++) fprintf(ff, " %d", L(t.k, j)); for (int x = 0; x < nn; x++) fprintf(ff, " %d", A(t.k, x)); for (int x = 0; x < nn; x++) fprintf(ff, " %d", B(t.k, x)); fprintf(ff, " %.17g %.17g\n", t.c.real(), t.c.imag()); }
}
// ---------- Lemma 21 for a ring of 4 modes
struct Ring { P K, ub; vector<double> Z; };          // normal form, u_x o Phi^B for the boundary site, Z_n = dZ/dI_n(I^0)
static Ring birkhoff(int m, double lam, const vector<double> &E, const Mat &psi, const vector<int> &act, const vector<double> &I0, int J, int xb) {
    layout(0, 4); int D0 = DEG; DEG = DEGB; Rcur = 0.03; Ring o; M mm;
    for (int n = 0; n < 4; n++) mm[uA(n) + uB(n)] += E[n];
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) for (int k = 0; k < 4; k++) for (int l = 0; l < 4; l++) { double c = 0; for (int x = 0; x < 4; x++) c += psi[x][i] * psi[x][j] * psi[x][k] * psi[x][l]; mm[uA(i) + uA(j) + uB(k) + uB(l)] += lam / 2 * c; }
    o.K = pack(mm); for (int n = 0; n < 4; n++) o.ub.push_back({uA(n), psi[xb][n]});
    for (int j = 2; j <= J; j++) {
        P chi; double md = 9, mc = 0;
        for (auto &t : o.K) { if (deg(t.k) != 2 * j) continue; bool ok = true, diag = true; double dv = 0; for (int n = 0; n < 4; n++) { int a = A(t.k, n), c = B(t.k, n); if (a + c && !act[n]) ok = false; if (a != c) diag = false; dv += (a - c) * E[n]; }
            if (!ok || diag) continue; md = min(md, fabs(dv)); chi.push_back({t.k, cd(0, 1) * t.c / dv}); mc = max(mc, abs(t.c / dv)); }
        dump(m == 1 ? "CHI1" : "CHI2", j, chi); o.K = lie(o.K, chi); o.ub = lie(o.ub, chi);
        printf("  ring %d, chi_%d: %zu monomials, smallest divisor %.3g, largest coefficient %.3g\n", m, j, chi.size(), md, mc);
    }
    double off = 0; o.Z.assign(4, 0);
    for (auto &t : o.K) { int d = deg(t.k); if (d <= 2 || d > 2 * J) continue; bool ok = true, diag = true; for (int n = 0; n < 4; n++) { if (A(t.k, n) + B(t.k, n) && !act[n]) ok = false; if (A(t.k, n) != B(t.k, n)) diag = false; }
        if (!ok) continue; if (!diag) { off = max(off, abs(t.c) * pow(0.01, d - 4)); continue; }
        for (int n = 0; n < 4; n++) if (A(t.k, n)) { double v = t.c.real() * A(t.k, n); for (int l = 0; l < 4; l++) v *= pow(I0[l], A(t.k, l) - (l == n)); o.Z[n] += v; } }
    printf("  ring %d: largest forbidden coefficient (degree <= 2J, active, not a function of I; weighted) %.1e; terms of K: %zu\n", m, off, o.K.size());
    DEG = D0; return o;
}
// (11.3): q_n = (rho_j+y_j)^{1/2}e^{-i th_j} for n in S (ang[n] = j >= 0), q_n = z_{nor[n]} otherwise.  f is in layout(0,4), the result in layout(b2,n2)
static P open(const P &f, const vector<int> &ang, const vector<int> &nor, const vector<double> &rho, int b2, int n2) {
    vector<array<int, 8>> e; for (auto &t : f) { array<int, 8> w; for (int n = 0; n < 4; n++) { w[n] = A(t.k, n); w[4 + n] = B(t.k, n); } e.push_back(w); }
    layout(b2, n2); M m;
    for (size_t i = 0; i < f.size(); i++) {
        u64 base = OFF; int dz = 0; vector<int> Sn; for (int n = 0; n < 4; n++) { int a = e[i][n], c = e[i][4 + n]; if (ang[n] >= 0) { base += (u64)(int64_t)(c - a) * uK(ang[n]); Sn.push_back(n); } else { base += a * uA(nor[n]) + c * uB(nor[n]); dz += a + c; } }
        if (dz > DEG) continue; int p0 = e[i][Sn[0]] + e[i][4 + Sn[0]], p1 = e[i][Sn[1]] + e[i][4 + Sn[1]];
        auto co = [&](int p, int l, double rr) { double c = 1, h = 0.5 * p; for (int q = 0; q < l; q++) c *= (h - q) / (q + 1); return c == 0 ? 0. : c * pow(rr, h - l); };
        for (int l0 = 0; dz + 2 * l0 <= DEG; l0++) for (int l1 = 0; dz + 2 * l0 + 2 * l1 <= DEG; l1++) { double c = co(p0, l0, rho[ang[Sn[0]]]) * co(p1, l1, rho[ang[Sn[1]]]); if (c != 0) m[base + l0 * uL(ang[Sn[0]]) + l1 * uL(ang[Sn[1]])] += f[i].c * c; }
    }
    return pack(m);
}
// ---------- one KAM step, Prop. 24
static P kam(P &Pn, vector<double> &om, vector<double> &Om, double &r, int stage, int nu, double etamin) {
    Rcur = r; Pn = add(Pn, P()); double e = norm(Pn, r); P F, R, hatN; double md[4] = {9, 9, 9, 9}; int kmax = 0;
    for (auto &t : Pn) {
        if (deg(t.k) > 2) continue; bool k0 = k1(t.k) == 0, diag = true; double dv = 0; int na = 0, nb = 0;
        for (int j = 0; j < b; j++) dv -= K(t.k, j) * om[j];
        for (int x = 0; x < nn; x++) { int a = A(t.k, x), c = B(t.k, x); if (a != c) diag = false; dv += (a - c) * Om[x]; na += a; nb += c; }
        if (k0 && diag) { hatN.push_back(t); continue; }
        kmax = max(kmax, k1(t.k)); int ty = na + nb == 0 ? 0 : na + nb == 1 ? 1 : na == nb ? 3 : 2; md[ty] = min(md[ty], fabs(dv)); R.push_back(t); F.push_back({t.k, -t.c / cd(0, dv)});
    }
    { M m; for (auto &t : F) m[t.k] += t.c; F = pack(m); }
    P Nf; for (int j = 0; j < b; j++) Nf.push_back({OFF + uL(j), om[j]}); for (int x = 0; x < nn; x++) Nf.push_back({OFF + uA(x) + uB(x), Om[x]});
    P res = add(br(Nf, F), R); double rs = 0; for (auto &t : res) rs = max(rs, sz(t) / (r * r));
    // (N+P) o X_F = N+[R] + sum_{n>=1} {..P..}/n! + sum_{n>=2} ad^{n-1}(-(R-[R]))/n! + (P-R)
    P mR; for (auto &t : R) mR.push_back({t.k, -t.c}); P Pp = add(add(Pn, hatN, -1), R, -1), a1 = mR, a2 = Pn; double fact = 1, Fn = norm(F, r);
    for (int n = 1; n <= 16; n++) { a2 = br(a2, F); fact *= n; Pp = add(Pp, a2, 1 / fact); if (n >= 2) { a1 = br(a1, F); Pp = add(Pp, a1, 1 / fact); } if (a2.empty() && (n < 2 || a1.empty())) break; }
    double dom = 0, im = 0; for (auto &t : hatN) { im = max(im, fabs(t.c.imag())); for (int j = 0; j < b; j++) if (L(t.k, j)) { om[j] += t.c.real(); dom = max(dom, abs(t.c)); } for (int x = 0; x < nn; x++) if (A(t.k, x)) { Om[x] += t.c.real(); dom = max(dom, abs(t.c)); } }
    double r2 = max(pow(e, 0.3), etamin) * r, e2 = norm(Pp, r2);
    printf("  stage %d step %d: r=%.2e e=|P|=%.3e (deg<=2: %.2e) |F|=%.2e, %zu terms of F, |k|<=%d; divisors: k.om %.2g, +Om %.2g, +Om+Om %.2g, +Om-Om %.2g; residual %.0e, Im[R] %.0e; frequency change %.1e; |P_+|_(eta r)=%.3e=e^%.2f, terms %zu\n",
           stage, nu, r, e, lownorm(Pn, r), Fn, F.size(), kmax, md[0], md[1], md[2], md[3], rs, im, dom, e2, log(e2) / log(e), Pp.size());
    fflush(stdout); Pn = Pp; r = r2; Rcur = r; Pn = add(Pn, P()); return F;
}
static double rd() { double v; if (scanf("%lf", &v) != 1) exit(1); return v; }
static vector<double> rv(int n) { vector<double> v(n); for (auto &x : v) x = rd(); return v; }
static Mat rm(int n, int m) { Mat a(n); for (auto &x : a) x = rv(m); return a; }
static void jacobi(Mat A_, vector<double> &w, Mat &V) { int n = A_.size(); V.assign(n, vector<double>(n)); for (int i = 0; i < n; i++) V[i][i] = 1;
    for (int s = 0; s < 60; s++) for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) { if (fabs(A_[p][q]) < 1e-300) continue; double th = (A_[q][q] - A_[p][p]) / (2 * A_[p][q]), t = (th >= 0 ? 1 : -1) / (fabs(th) + sqrt(th * th + 1)), c = 1 / sqrt(t * t + 1), s_ = t * c;
        for (int k = 0; k < n; k++) { double x = A_[k][p], y = A_[k][q]; A_[k][p] = c * x - s_ * y; A_[k][q] = s_ * x + c * y; } for (int k = 0; k < n; k++) { double x = A_[p][k], y = A_[q][k]; A_[p][k] = c * x - s_ * y; A_[q][k] = s_ * x + c * y; } for (int k = 0; k < n; k++) { double x = V[k][p], y = V[k][q]; V[k][p] = c * x - s_ * y; V[k][q] = s_ * x + c * y; } }
    w.resize(n); for (int i = 0; i < n; i++) w[i] = A_[i][i]; }
// f o (b): z_a = sum_c eta[a][c] z_c
static void rot(u64 base, cd c, const vector<pair<int, int>> &fac, size_t i, const Mat &eta, M &m) { if (i == fac.size()) { m[base] += c; return; } for (int q = 0; q < nn; q++) { double e = eta[fac[i].first][q]; if (fabs(e) > 1e-18) rot(base + (fac[i].second ? uB(q) : uA(q)), c * e, fac, i + 1, eta, m); } }
static P rotate_(const P &f, const Mat &eta) { M m; for (auto &t : f) { u64 base = t.k; vector<pair<int, int>> fac; for (int x = 0; x < nn; x++) { for (int i = 0; i < A(t.k, x); i++) fac.push_back({x, 0}); for (int i = 0; i < B(t.k, x); i++) fac.push_back({x, 1}); base -= A(t.k, x) * uA(x) + B(t.k, x) * uB(x); } rot(base, t.c, fac, 0, eta, m); } return pack(m); }
static P sub_linear(const P &f, const vector<pair<u64, double>> &l) { M m; for (auto &t : f) m[t.k] += t.c; for (auto &q : l) m[q.first] -= q.second; return pack(m); }
static P scale(P p, double s) { for (auto &t : p) t.c *= s; return p; }
int main() {
    if (getenv("DEG")) DEG = atoi(getenv("DEG")); if (getenv("DEGB")) DEGB = atoi(getenv("DEGB")); if (getenv("THR")) THR = atof(getenv("THR"));
    double lam = rd(), eps = rd(); int J = (int)rd(), st1 = (int)rd(), st2 = (int)rd(); double r = rd(), etamin = rd(); vector<double> rho = rv(4), E1 = rv(4); Mat p1 = rm(4, 4); vector<double> E2 = rv(4); Mat p2 = rm(4, 4);
    ff = fopen("f_gen.txt", "w"); for (int j = 0; j < 4; j++) S_[j] = 0.1 * log(1 / rho[j]);
    // stage 1.  ring 1: modes 0,1 in S, 2 active, 3 not active; boundary site 3
    printf("STAGE 1: rho = %.3e %.3e, r_1 = %.2e, strips (1/10)log(1/rho) = %.2f %.2f\n", rho[0], rho[1], r, S_[0], S_[1]);
    Ring R1 = birkhoff(1, lam, E1, p1, {1, 1, 1, 0}, {rho[0], rho[1], 0, 0}, J, 3); vector<double> r1v = {rho[0], rho[1]}; Rcur = r;
    vector<double> om = {E1[0] + R1.Z[0], E1[1] + R1.Z[1]}, Om = {E1[2] + R1.Z[2], E1[3] + R1.Z[3]};
    layout(0, 4); P Pn = open(R1.K, {0, 1, -1, -1}, {-1, -1, 0, 1}, r1v, 2, 2); vector<pair<u64, double>> N0; for (int j = 0; j < 2; j++) { N0.push_back({OFF + uL(j), om[j]}); N0.push_back({OFF + uA(j) + uB(j), Om[j]}); } Pn = sub_linear(Pn, N0);
    layout(0, 4); P u3 = open(R1.ub, {0, 1, -1, -1}, {-1, -1, 0, 1}, r1v, 2, 2); printf("  Lemma 22(a): |P'|_{s,r,1} = %.3e (degree <= 2: %.2e)\n", norm(Pn, r), lownorm(Pn, r));
    vector<P> F1; for (int nu = 0; nu < st1; nu++) { F1.push_back(kam(Pn, om, Om, r, 1, nu, etamin)); dump("F1", nu, F1.back()); }
    for (auto &F : F1) u3 = lie(u3, F);
    vector<double> om1 = om; auto conv = [&](const P &p) { vector<array<int, 8>> v; P o; layout(2, 2); for (auto &t : p) v.push_back({K(t.k, 0), K(t.k, 1), L(t.k, 0), L(t.k, 1), A(t.k, 0), A(t.k, 1), B(t.k, 0), B(t.k, 1)}); layout(4, 4);
        for (size_t i = 0; i < p.size(); i++) { auto &w = v[i]; o.push_back({OFF + (u64)(int64_t)w[0] * uK(0) + (u64)(int64_t)w[1] * uK(1) + w[2] * uL(0) + w[3] * uL(1) + w[4] * uA(0) + w[5] * uA(1) + w[6] * uB(0) + w[7] * uB(1), p[i].c}); } return o; };
    P Pf = conv(Pn), U3 = conv(u3);
    // stage 2.  ring 2: modes 4 (index 0, not active), 5 (index 1, active), 6,7 in S (angles 2,3); boundary site 4 (index 0)
    printf("STAGE 2: rho = %.3e %.3e, r_2 = %.2e, strips %.2f %.2f\n", rho[2], rho[3], r, S_[2], S_[3]);
    Ring R2 = birkhoff(2, lam, E2, p2, {0, 1, 1, 1}, {0, 0, rho[2], rho[3]}, J, 0); Rcur = r;
    vector<double> om2 = {om[0], om[1], E2[2] + R2.Z[2], E2[3] + R2.Z[3]};
    layout(0, 4); P Pr = open(R2.K, {-1, -1, 2, 3}, {2, 3, -1, -1}, rho, 4, 4); N0.clear(); for (int j = 0; j < 2; j++) { N0.push_back({OFF + uL(2 + j), om2[2 + j]}); N0.push_back({OFF + uA(2 + j) + uB(2 + j), E2[j] + R2.Z[j]}); } Pr = sub_linear(Pr, N0);
    layout(0, 4); P U4 = open(R2.ub, {-1, -1, 2, 3}, {2, 3, -1, -1}, rho, 4, 4);
    P b3 = sub_linear(U3, {{OFF + uA(0), p1[3][2]}, {OFF + uA(1), p1[3][3]}}), v4 = sub_linear(U4, {{OFF + uA(2), p2[0][0]}, {OFF + uA(3), p2[0][1]}}), l3 = {{OFF + uA(0), p1[3][2]}, {OFF + uA(1), p1[3][3]}};
    P x1 = mul(conj_(b3), U4), x2 = mul(conj_(l3), v4), Bd = scale(add(x1, conj_(x1)), eps), Y = scale(add(x2, conj_(x2)), eps);
    printf("  |P_1^fin| = %.3e, |P'_2| = %.3e (degree <= 2: %.2e), |P_1^bd (u_4 inserted)| = %.3e, |Y| = %.3e\n", norm(Pf, r), norm(Pr, r), lownorm(Pr, r), norm(Bd, r), norm(Y, r));
    Mat BB(4, vector<double>(4)); BB[0][0] = Om[0]; BB[1][1] = Om[1]; BB[2][2] = E2[0] + R2.Z[0]; BB[3][3] = E2[1] + R2.Z[1]; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) BB[i][2 + j] = BB[2 + j][i] = eps * p1[3][2 + i] * p2[0][j];
    vector<double> mu; Mat eta; jacobi(BB, mu, eta);
    printf("  block out_1 u in_2: mu = %.6f %.6f %.6f %.6f; |eta_c(a)|^2:", mu[0], mu[1], mu[2], mu[3]); for (int c = 0; c < 4; c++) printf(" (%.3f %.3f %.3f %.3f)", eta[0][c] * eta[0][c], eta[1][c] * eta[1][c], eta[2][c] * eta[2][c], eta[3][c] * eta[3][c]); printf("\n");
    Pn = rotate_(add(add(Pf, Pr), add(Bd, Y)), eta); om = om2; Om = mu; vector<double> om0 = om;
    printf("  |P_2| = %.3e\n", norm(Pn, r));
    for (int nu = 0; nu < st2; nu++) { P F = kam(Pn, om, Om, r, 2, nu, etamin); dump("F2", nu, F); if (lownorm(Pn, r) < 1e-14) break; }
    fclose(ff);
    printf("OMEGA %.17g %.17g %.17g %.17g\nOMEGA1 %.17g %.17g\nNORMAL %.17g %.17g %.17g %.17g\n", om[0], om[1], om[2], om[3], om1[0], om1[1], Om[0], Om[1], Om[2], Om[3]);
    printf("ETA"); for (auto &v : eta) for (double q : v) printf(" %.17g", q); printf("\n");
    return 0;
}
