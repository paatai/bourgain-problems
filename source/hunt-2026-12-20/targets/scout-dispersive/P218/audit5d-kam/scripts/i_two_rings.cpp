// AUDIT5D-KAM, script i (C++ part).  TWO STAGES of the scheme of Section 10.3 on a chain of 8 sites, literally as in the text:
//   Lam_1 = {0,1,2,3}, ring B_1 = {0,1,2}, site 3 in no ring;  Lam_2 = {0..7}, site 4 in no ring, ring B_2 = {5,6,7}.
//   Stage 1: S_1 = {0,1} opened by O_1, KAM steps of Prop. 15 on Lam_1 only (Gam_1 = hopping 3-4 is NOT touched), radius r_1 -> r_2.
//   Stage 2: P_2 = P_1^fin + P_1^bd + T_2 + Y_2 + |z_4|^4-term, S_2 = {6,7} opened by O_2 with rho = tau r_2^{4/3}; KAM steps on Lam_2.
// Functions: sum c * exp(i k.th) y^l z^a zbar^b, truncated at degree 2|l|+|a|+|b| <= DEG and at a small weighted size.
// Kernel (brackets, homological equation) taken from f_toy_kam.cpp; new: general key layout, change of stage, P^bd, own strip per mode.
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
static int b, nn, DEG = 6;
static double THR = 1e-19, Rcur, S_[8];
struct T { u64 k; cd c; };
typedef vector<T> P;
struct H { size_t operator()(u64 x) const { x ^= x >> 31; x *= 0x9E3779B97F4A7C15ULL; x ^= x >> 29; return x; } };
typedef unordered_map<u64, cd, H> M;
// layout (b,nn): k_j: 6 bits (offset 32); l_j: 3 bits; a_x: 3 bits; b_x: 3 bits.  9b+6nn <= 63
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
    P out; for (auto &q : m) if (abs(q.second) > 0) out.push_back({q.first, q.second}); return out;
}
static P br(const P &G, const P &F) {            // {G,F} = sum_j (G_th F_y - G_y F_th) - i sum_x (G_z F_zb - G_zb F_z)
    M m; m.reserve(1 << 18);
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
static void solve(vector<vector<cd>> A_, vector<cd> r, vector<cd> &x) {
    int n = r.size(); for (int i = 0; i < n; i++) { int p = i; for (int j = i; j < n; j++) if (abs(A_[j][i]) > abs(A_[p][i])) p = j; swap(A_[i], A_[p]); swap(r[i], r[p]);
        for (int j = i + 1; j < n; j++) { cd f = A_[j][i] / A_[i][i]; if (f == 0.) continue; for (int c = i; c < n; c++) A_[j][c] -= f * A_[i][c]; r[j] -= f * r[i]; } }
    x.assign(n, 0); for (int i = n; i-- > 0;) { cd s = r[i]; for (int j = i + 1; j < n; j++) s -= A_[i][j] * x[j]; x[i] = s / A_[i][i]; }
}
static FILE *ff;
// one KAM step (Prop. 15 (A)); returns F, changes P, om, Am, r
static P kam(P &Pn, vector<double> &om, Mat &Am, double &r, int stage, int nu, double rfix) {
    Rcur = r; Pn = add(Pn, P()); double e = norm(Pn, r);
    map<u64, P> byk; P hatN; u64 maskK = (1ULL << (6 * b)) - 1; double badk0 = 0;
    for (auto &t : Pn) { if (deg(t.k) > 2) continue; if ((t.k & maskK) == (OFF & maskK)) { int a = 0, bb = 0; for (int x = 0; x < nn; x++) { a += A(t.k, x); bb += B(t.k, x); } if (a != bb) badk0 = max(badk0, abs(t.c)); hatN.push_back(t); } else byk[t.k & maskK].push_back(t); }
    P F; double mind[4] = {9, 9, 9, 9}; int kmax = 0;
    for (auto &q : byk) {
        double ko = 0; int k1n = 0; for (int j = 0; j < b; j++) { int kk = int((q.first >> (6 * j)) & 63) - 32; ko += kk * om[j]; k1n += abs(kk); } kmax = max(kmax, k1n);
        vector<cd> g(nn), gb(nn), BB(nn * nn), B2(nn * nn), B2b(nn * nn); bool h1 = false, h1b = false, h2 = false, h2b = false, h11 = false;
        for (auto &t : q.second) {
            vector<int> a, bb; for (int x = 0; x < nn; x++) { for (int c = 0; c < A(t.k, x); c++) a.push_back(x); for (int c = 0; c < B(t.k, x); c++) bb.push_back(x); }
            if (a.empty() && bb.empty()) { F.push_back({t.k, t.c * cd(0, -1) / ko}); mind[0] = min(mind[0], fabs(ko)); }
            else if (a.size() == 1 && bb.empty()) { g[a[0]] = t.c; h1 = true; } else if (bb.size() == 1 && a.empty()) { gb[bb[0]] = t.c; h1b = true; }
            else if (a.size() == 2) { h2 = true; if (a[0] == a[1]) B2[a[0] * nn + a[0]] = t.c; else B2[a[0] * nn + a[1]] = B2[a[1] * nn + a[0]] = t.c / 2.; }
            else if (bb.size() == 2) { h2b = true; if (bb[0] == bb[1]) B2b[bb[0] * nn + bb[0]] = t.c; else B2b[bb[0] * nn + bb[1]] = B2b[bb[1] * nn + bb[0]] = t.c / 2.; }
            else { h11 = true; BB[bb[0] * nn + a[0]] = t.c; }
        }
        u64 kb = q.first; vector<cd> x;
        auto lin = [&](double sg, vector<cd> &rhs, bool conj_) {
            vector<vector<cd>> L_(nn, vector<cd>(nn)); for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) L_[i][j] = Am[i][j] + (i == j ? sg * ko : 0.); vector<cd> y(nn); for (int i = 0; i < nn; i++) y[i] = rhs[i] * cd(0, conj_ ? -1 : 1); solve(L_, y, x); for (int i = 0; i < nn; i++) F.push_back({kb + (conj_ ? uB(i) : uA(i)), x[i]}); double n1 = 0, n2 = 0; for (int i = 0; i < nn; i++) { n1 += std::norm(y[i]); n2 += std::norm(x[i]); } if (n2 > 0) mind[1] = min(mind[1], sqrt(n1 / n2)); };
        if (h1) lin(-1, g, false); if (h1b) lin(1, gb, true);
        auto mat = [&](int type, vector<cd> &rhs) {        // 0: zz, 1: zbzb, 2: zb z
            int n2 = nn * nn; vector<vector<cd>> L_(n2, vector<cd>(n2)); vector<cd> y(n2);
            for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) { int p = i * nn + j; y[p] = rhs[p] * cd(0, type == 1 ? -1 : 1); L_[p][p] += (type == 1 ? 1. : -1.) * ko;
                for (int c = 0; c < nn; c++) { L_[p][c * nn + j] += (type == 2 ? -1. : 1.) * Am[i][c]; L_[p][i * nn + c] += Am[c][j]; } }
            solve(L_, y, x); double n1 = 0, n3 = 0; for (int p = 0; p < n2; p++) { n1 += std::norm(y[p]); n3 += std::norm(x[p]); } if (n3 > 0) mind[type == 2 ? 3 : 2] = min(mind[type == 2 ? 3 : 2], sqrt(n1 / n3));
            for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) { u64 kk = kb + (type == 0 ? uA(i) + uA(j) : type == 1 ? uB(i) + uB(j) : uB(i) + uA(j)); F.push_back({kk, x[i * nn + j]}); } };
        if (h2) mat(0, B2); if (h2b) mat(1, B2b); if (h11) mat(2, BB);
    }
    { M m; for (auto &t : F) m[t.k] += t.c; F = pack(m); }
    double Fn = norm(F, r);
    P Nf; for (int j = 0; j < b; j++) Nf.push_back({OFF + uL(j), om[j]}); for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) if (Am[i][j] != 0) Nf.push_back({OFF + uB(i) + uA(j), Am[i][j]});
    P Rl; for (auto &q : byk) for (auto &t : q.second) Rl.push_back(t);
    P res = add(br(Nf, F), Rl); double rs = 0; for (auto &t : res) rs = max(rs, sz(t) / (r * r));
    P NF = add(P(), Rl, -1), Pp = add(add(Pn, hatN, -1), Rl, -1), ad1 = NF, ad2 = Pn; double fact = 1;
    for (int n = 1; n <= 14; n++) { ad2 = br(ad2, F); fact *= n; Pp = add(Pp, ad2, 1 / fact); if (n >= 2) { ad1 = br(ad1, F); Pp = add(Pp, ad1, 1 / fact); } if (ad2.empty() && (n < 2 || ad1.empty())) break; }
    double dom = 0, dM = 0; for (auto &t : hatN) { int dj = -1; for (int j = 0; j < b; j++) if (L(t.k, j)) dj = j; if (dj >= 0) { om[dj] += t.c.real(); dom = max(dom, abs(t.c)); } for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) if (deg(t.k) == 2 && B(t.k, i) == 1 && A(t.k, j) == 1) { Am[i][j] += t.c.real(); dM = max(dM, abs(t.c)); } }
    double r2 = rfix > 0 ? rfix : max(pow(e, 0.3) * r, 1e-8), e2 = norm(Pp, r2);
    printf("stage %d step %d: r=%.2e e=|P|=%.3e (degree<=2: %.2e) |F|=%.3e=e^%.2f, %zu vectors k, |k|<=%d; divisors: k.om %.3g, vec %.3g, zz %.3g, zbz %.3g; res %.0e; bad k=0 %.0e; |om^| %.2e |M^| %.2e\n        |P_+|_(eta r)=%.3e=e^%.3f, degree<=2: %.3e; terms %zu\n",
           stage, nu, r, e, lownorm(Pn, r), Fn, log(Fn) / log(e), byk.size(), kmax, mind[0], mind[1], mind[2], mind[3], rs, badk0, dom, dM, e2, log(e2) / log(e), lownorm(Pp, r2), Pp.size());
    for (auto &t : F) { fprintf(ff, "%d", stage); for (int j = 0; j < b; j++) fprintf(ff, " %d", K(t.k, j)); for (int j = 0; j < b; j++) fprintf(ff, " %d", L(t.k, j)); for (int x = 0; x < nn; x++) fprintf(ff, " %d", A(t.k, x)); for (int x = 0; x < nn; x++) fprintf(ff, " %d", B(t.k, x)); fprintf(ff, " %d %.17g %.17g\n", nu, t.c.real(), t.c.imag()); }
    fflush(stdout); Pn = Pp; r = r2; Rcur = r; Pn = add(Pn, P());
    return F;
}
static double rd() { double v; if (scanf("%lf", &v) != 1) exit(1); return v; }
static vector<double> rv(int n) { vector<double> v(n); for (auto &x : v) x = rd(); return v; }
static Mat rm(int n, int m) { Mat a(n); for (auto &x : a) x = rv(m); return a; }
// v = sum_j Phi_j sqrt(rho_j+y_j) e^{-i th_j} + sum_a U_a z_a ; bar = true: conjugate.  jo: number of the first angle, ax: numbers of the normal modes
static P vp(const vector<double> &Ph, const vector<double> &U, const vector<double> &rho, int jo, const vector<int> &ax, bool bar) {
    P v; for (size_t j = 0; j < Ph.size(); j++) { double c = 1; for (int l = 0; 2 * l <= DEG; l++) { v.push_back({(bar ? OFF + uK(jo + j) : OFF - uK(jo + j)) + l * uL(jo + j), Ph[j] * c * pow(rho[j], 0.5 - l)}); c *= (0.5 - l) / (l + 1); } }
    for (size_t a = 0; a < U.size(); a++) if (U[a] != 0) v.push_back({OFF + (bar ? uB(ax[a]) : uA(ax[a])), U[a]}); return v;
}
static void addto(P &x, const P &y, double s = 1) { x = add(x, y, s); }
static P quart(const P &v, const P &vb, double c) { P q = mul(v, vb), q2 = mul(q, q); for (auto &t : q2) t.c *= c; return q2; }
static P two_re(const P &x, const P &xb, double c) { P o = x; for (auto &t : xb) o.push_back(t); for (auto &t : o) t.c *= c; return o; }    // c (x + xb)
int main() {
    if (getenv("DEG")) DEG = atoi(getenv("DEG"));
    double lam = rd(), eps = rd(); int st1 = (int)rd(), st2 = (int)rd(); double r = rd();
    vector<double> tau = rv(4), xi1 = rv(2); Mat Ph1 = rm(3, 2), U1 = rm(3, 1), A1 = rm(2, 2), HX1 = rm(2, 2);
    vector<double> xi2 = rv(2); Mat Ph2 = rm(3, 2), U2 = rm(3, 1), A2 = rm(4, 4);
    ff = fopen("f_F2.txt", "w");
    // ---------- stage 1: angles 0,1 = sites 0,1; normal modes 0,1 = sites 2,3
    layout(2, 2); Rcur = r; vector<double> rho1 = {tau[0] * pow(r, 4. / 3), tau[1] * pow(r, 4. / 3)};
    for (int j = 0; j < 2; j++) S_[j] = log(1 / rho1[j]) / 200;
    P Pn; { P v2, v2b;
        for (int x = 0; x < 3; x++) { P v = vp(Ph1[x], U1[x], rho1, 0, {0}, false), vb = vp(Ph1[x], U1[x], rho1, 0, {0}, true); addto(Pn, quart(v, vb, lam / 2)); if (x == 2) { v2 = v; v2b = vb; } }
        P z2 = {{OFF + uA(0), 1.}}, z2b = {{OFF + uB(0), 1.}}, z3 = {{OFF + uA(1), 1.}}, z3b = {{OFF + uB(1), 1.}};
        P T1 = two_re(mul(add(v2b, z2b, -1), z3), mul(add(v2, z2, -1), z3b), eps); printf("|T_1|=%.3e |Y_1|=%.3e\n", norm(T1, r), norm(Pn, r)); addto(Pn, T1); addto(Pn, quart(z3, z3b, lam / 2)); }
    vector<double> om = xi1; Mat Am = A1; vector<P> Fs1; double e1 = norm(Pn, r), r1 = r;
    printf("STAGE 1: r_1=%.3e rho=%.3e %.3e e_1=|P_1|=%.3e\n", r, rho1[0], rho1[1], e1);
    for (int nu = 0; nu < st1; nu++) Fs1.push_back(kam(Pn, om, Am, r, 1, nu, 0));
    // Z_3 := z_3 o X_{F_0} o X_{F_1} ... (Lie series), Z_3b the conjugate
    P Z3 = {{OFF + uA(1), 1.}}, Z3b = {{OFF + uB(1), 1.}};
    for (P *Z : {&Z3, &Z3b}) for (auto &F : Fs1) { P a = *Z, sum = *Z; double fact = 1; for (int n = 1; n <= 14; n++) { a = br(a, F); fact *= n; if (a.empty()) break; addto(sum, a, 1 / fact); } *Z = sum; }
    addto(Z3, {{OFF + uA(1), 1.}}, -1); addto(Z3b, {{OFF + uB(1), 1.}}, -1);
    // ---------- stage 2: angles 0,1,2,3 = sites 0,1,6,7; normal modes 0,1,2,3 = sites 2,3,4,5
    auto conv = [&](const P &p) { P o; vector<array<int, 8>> v; for (auto &t : p) v.push_back({K(t.k, 0), K(t.k, 1), L(t.k, 0), L(t.k, 1), A(t.k, 0), A(t.k, 1), B(t.k, 0), B(t.k, 1)}); layout(4, 4);
        for (size_t i = 0; i < p.size(); i++) { auto &w = v[i]; o.push_back({OFF + (u64)(int64_t)w[0] * uK(0) + (u64)(int64_t)w[1] * uK(1) + w[2] * uL(0) + w[3] * uL(1) + w[4] * uA(0) + w[5] * uA(1) + w[6] * uB(0) + w[7] * uB(1), p[i].c}); } layout(2, 2); return o; };
    P Pf = conv(Pn), D3 = conv(Z3), D3b = conv(Z3b); layout(4, 4); Rcur = r;
    vector<double> rho2 = {tau[2] * pow(r, 4. / 3), tau[3] * pow(r, 4. / 3)};
    for (int j = 0; j < 2; j++) S_[2 + j] = log(1 / rho2[j]) / 200;
    P z4 = {{OFF + uA(2), 1.}}, z4b = {{OFF + uB(2), 1.}}, z5 = {{OFF + uA(3), 1.}}, z5b = {{OFF + uB(3), 1.}}, Y2, v5, v5b;
    for (int x = 0; x < 3; x++) { P v = vp(Ph2[x], U2[x], rho2, 2, {3}, false), vb = vp(Ph2[x], U2[x], rho2, 2, {3}, true); addto(Y2, quart(v, vb, lam / 2)); if (x == 0) { v5 = v; v5b = vb; } }
    P T2 = two_re(mul(add(v5b, z5b, -1), z4), mul(add(v5, z5, -1), z4b), eps), Bd = two_re(mul(D3b, z4), mul(D3, z4b), eps), Q4 = quart(z4, z4b, lam / 2);
    Pf = add(Pf, P()); T2 = add(T2, P()); Bd = add(Bd, P());
    printf("STAGE 2: r_2=%.3e rho=%.3e %.3e; |P_1^fin|=%.3e (degree<=2: %.2e) |P_1^bd|=%.3e |T_2|=%.3e |Y_2|=%.3e\n", r, rho2[0], rho2[1], norm(Pf, r), lownorm(Pf, r), norm(Bd, r), norm(T2, r), norm(Y2, r));
    Pn = Pf; addto(Pn, Bd); addto(Pn, T2); addto(Pn, Y2); addto(Pn, Q4);
    printf("         e_2=|P_2|=%.3e, e_1^(25/16)=%.3e\n", norm(Pn, r), pow(e1, 25. / 16));
    vector<double> omn = {om[0], om[1], xi2[0], xi2[1]}; Mat An = A2; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) An[i][j] += Am[i][j] - HX1[i][j];
    vector<double> om1 = om;
    for (int nu = 0; nu < st2; nu++) { kam(Pn, omn, An, r, 2, nu, 0); if (lownorm(Pn, r) < 1e-13) break; }
    fclose(ff);
    printf("RHO %.17g %.17g %.17g %.17g\nOMEGA1 %.17g %.17g\nOMEGA %.17g %.17g %.17g %.17g\n", rho1[0], rho1[1], rho2[0], rho2[1], om1[0], om1[1], omn[0], omn[1], omn[2], omn[3]); (void)r1;
    return 0;
}
