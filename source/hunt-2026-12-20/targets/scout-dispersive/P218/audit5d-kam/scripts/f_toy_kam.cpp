// AUDIT5D-KAM, script f (C++ part).  The KAM step of Prop. 15 on a small system, b modes opened at the same time (Lemma 14).
// Functions: sum c * exp(i k.th) y^l z^a zbar^b, truncated at degree 2|l|+|a|+|b| <= DEG and at a small weighted size.
// Input (stdin): b nn N lam ; xi[b] ; A0[nn][nn] ; Phi[N][b] ; U[N][nn] ; rho[b] ; r ; steps
// Output: norms |P_nu| at (s_nu, r_nu), divisors, frequencies, and the generating functions F_nu (file f_F.txt).
#include <algorithm>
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
static int b, nn, N, DEG = 6;
static void setdeg() { if (getenv("DEG")) DEG = atoi(getenv("DEG")); }
static double THR = 1e-19, Rcur, Scur;
struct T { u64 k; cd c; };
typedef vector<T> P;
struct H { size_t operator()(u64 x) const { x ^= x >> 31; x *= 0x9E3779B97F4A7C15ULL; x ^= x >> 29; return x; } };
typedef unordered_map<u64, cd, H> M;
// layout: k_j: 6 bits (offset 32), j<5 ; l_j: 3 bits ; a_x: 3 bits, x<3 ; b_x : 3 bits
static inline int K(u64 k, int j) { return int((k >> (6 * j)) & 63) - 32; }
static inline int L(u64 k, int j) { return int((k >> (30 + 3 * j)) & 7); }
static inline int A(u64 k, int x) { return int((k >> (45 + 3 * x)) & 7); }
static inline int B(u64 k, int x) { return int((k >> (54 + 3 * x)) & 7); }
static u64 OFF;                                  // key of the constant 1
static u64 uK(int j) { return 1ULL << (6 * j); }
static u64 uL(int j) { return 1ULL << (30 + 3 * j); }
static u64 uA(int x) { return 1ULL << (45 + 3 * x); }
static u64 uB(int x) { return 1ULL << (54 + 3 * x); }
static int deg(u64 k) { int d = 0; for (int j = 0; j < b; j++) d += 2 * L(k, j); for (int x = 0; x < nn; x++) d += A(k, x) + B(k, x); return d; }
static int k1(u64 k) { int d = 0; for (int j = 0; j < b; j++) d += abs(K(k, j)); return d; }
static double sz(const T &t) { return abs(t.c) * pow(Rcur, deg(t.k)) * exp(Scur * k1(t.k)); }
static P pack(const M &m) {
    P out; vector<pair<double, T>> v;
    for (auto &q : m) { T t{q.first, q.second}; double s = sz(t); if (s > THR * Rcur * Rcur) v.push_back({s, t}); }
    sort(v.begin(), v.end(), [](const pair<double, T> &x, const pair<double, T> &y) { return x.first > y.first; });
    out.reserve(v.size()); for (auto &q : v) out.push_back(q.second); return out;
}
static P add(const P &x, const P &y, double s = 1) { M m; for (auto &t : x) m[t.k] += t.c; for (auto &t : y) m[t.k] += s * t.c; return pack(m); }
static P mul(const P &x, const P &y) {
    M m; for (auto &s : x) for (auto &t : y) { u64 k = s.k + t.k - OFF; if (deg(s.k) + deg(t.k) > DEG) continue; m[k] += s.c * t.c; }
    P out; for (auto &q : m) if (abs(q.second) > 0) out.push_back({q.first, q.second}); return out;
}
// {G,F} = sum_j (G_th F_y - G_y F_th) - i sum_x (G_z F_zb - G_zb F_z)
static P br(const P &G, const P &F) {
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
static double norm(const P &p, double s, double r) {           // |P|_{s,r,1} by definition
    vector<double> ny(b), nt(b); vector<double> nz(2 * nn); vector<double> nzz(4 * nn * nn);
    for (auto &t : p) {
        double e = abs(t.c) * exp(s * k1(t.k)); int d = deg(t.k);
        for (int j = 0; j < b; j++) { ny[j] += e * L(t.k, j) * pow(r, d - 2); nt[j] += e * abs(K(t.k, j)) * pow(r, d - 2); }
        int c[8]; for (int x = 0; x < nn; x++) { c[x] = A(t.k, x); c[nn + x] = B(t.k, x); }
        for (int x = 0; x < 2 * nn; x++) { nz[x] += e * c[x] * pow(r, d - 2); for (int y = 0; y < 2 * nn; y++) nzz[x * 2 * nn + y] += e * c[x] * (c[y] - (x == y)) * pow(r, d - 2); }
    }
    double o = 0; for (double v : ny) o = max(o, v); for (double v : nt) o = max(o, v); for (double v : nz) o = max(o, v); for (double v : nzz) o = max(o, v); return o;
}
static bool solve(vector<vector<cd>> A_, vector<cd> r, vector<cd> &x) {
    int n = r.size(); for (int i = 0; i < n; i++) { int p = i; for (int j = i; j < n; j++) if (abs(A_[j][i]) > abs(A_[p][i])) p = j; swap(A_[i], A_[p]); swap(r[i], r[p]); if (abs(A_[i][i]) == 0) return false;
        for (int j = i + 1; j < n; j++) { cd f = A_[j][i] / A_[i][i]; for (int c = i; c < n; c++) A_[j][c] -= f * A_[i][c]; r[j] -= f * r[i]; } }
    x.assign(n, 0); for (int i = n; i-- > 0;) { cd s = r[i]; for (int j = i + 1; j < n; j++) s -= A_[i][j] * x[j]; x[i] = s / A_[i][i]; } return true;
}
int main() {
    setdeg();
    double lam, r; int steps;
    if (scanf("%d %d %d %lf", &b, &nn, &N, &lam) != 4) return 1;
    auto rd = [&]() { double v; if (scanf("%lf", &v) != 1) exit(1); return v; };
    vector<double> om(b), rho(b); vector<vector<double>> A0(nn, vector<double>(nn)), Phi(N, vector<double>(b)), U(N, vector<double>(nn));
    for (auto &v : om) v = rd(); for (auto &w : A0) for (auto &v : w) v = rd(); for (auto &w : Phi) for (auto &v : w) v = rd(); for (auto &w : U) for (auto &v : w) v = rd(); for (auto &v : rho) v = rd();
    r = rd(); steps = (int)rd();
    OFF = 0; for (int j = 0; j < 5; j++) OFF += 32ULL << (6 * j);
    Rcur = r; Scur = 0.05;
    // Y = lam/2 sum_x |v_x|^4
    M tot;
    for (int x = 0; x < N; x++) {
        P v, vb;
        for (int j = 0; j < b; j++) { double c = 1; for (int l = 0; 2 * l <= DEG; l++) { double co = Phi[x][j] * c * pow(rho[j], 0.5 - l); v.push_back({OFF - uK(j) + l * uL(j), co}); vb.push_back({OFF + uK(j) + l * uL(j), co}); c *= (0.5 - l) / (l + 1); } }
        for (int a = 0; a < nn; a++) { v.push_back({OFF + uA(a), U[x][a]}); vb.push_back({OFF + uB(a), U[x][a]}); }
        P q = mul(v, vb), q2 = mul(q, q); for (auto &t : q2) tot[t.k] += lam / 2 * t.c;
    }
    P Pn = pack(tot);
    vector<vector<double>> Am = A0;
    double s = Scur, e = norm(Pn, s, r);
    FILE *ff = fopen("f_F.txt", "w");
    printf("b=%d nn=%d N=%d, terms %zu, r=%.3g, |P_1| = %.4e = r^%.3f\n", b, nn, N, Pn.size(), r, e, log(e) / log(r));
    for (int nu = 0; nu < steps; nu++) {
        // homological equation, all k that occur
        map<u64, P> byk; P hatN; u64 maskK = (1ULL << 30) - 1; double badk0 = 0;
        for (auto &t : Pn) { if (deg(t.k) > 2) continue; if ((t.k & maskK) == (OFF & maskK)) { int a = 0, bb = 0; for (int x = 0; x < nn; x++) { a += A(t.k, x); bb += B(t.k, x); } if (a != bb) badk0 = max(badk0, abs(t.c)); hatN.push_back(t); } else byk[t.k & maskK].push_back(t); }
        P F; double mind[4] = {9, 9, 9, 9}; int kmax = 0;
        for (auto &q : byk) {
            double ko = 0; int sum = 0, k1n = 0; for (int j = 0; j < b; j++) { int kk = int((q.first >> (6 * j)) & 63) - 32; ko += kk * om[j]; sum += kk; k1n += abs(kk); } kmax = max(kmax, k1n);
            vector<cd> g(nn), gb(nn), BB(nn * nn); bool h1 = false, h1b = false, h2 = false, h2b = false, h11 = false; vector<cd> B2(nn * nn), B2b(nn * nn);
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
                vector<vector<cd>> L_(nn, vector<cd>(nn)); for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) L_[i][j] = Am[i][j] + (i == j ? sg * ko : 0.); vector<cd> y(nn); for (int i = 0; i < nn; i++) y[i] = rhs[i] * cd(0, conj_ ? -1 : 1); solve(L_, y, x); for (int i = 0; i < nn; i++) F.push_back({kb + (conj_ ? uB(i) : uA(i)), x[i]}); double n1 = 0, n2 = 0; for (int i = 0; i < nn; i++) { n1 += norm(y[i]); n2 += norm(x[i]); } if (n2 > 0) mind[1] = min(mind[1], sqrt(n1 / n2)); };
            if (h1) lin(-1, g, false); if (h1b) lin(1, gb, true);
            auto mat = [&](int type, vector<cd> &rhs) {        // 0: zz, 1: zbzb, 2: zb z
                int n2 = nn * nn; vector<vector<cd>> L_(n2, vector<cd>(n2)); vector<cd> y(n2);
                for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) { int p = i * nn + j; y[p] = rhs[p] * cd(0, type == 1 ? -1 : 1); L_[p][p] += (type == 1 ? 1. : -1.) * ko;
                    for (int c = 0; c < nn; c++) { L_[p][c * nn + j] += (type == 2 ? -1. : 1.) * Am[i][c]; L_[p][i * nn + c] += Am[c][j]; } }
                solve(L_, y, x); double n1 = 0, n3 = 0; for (int p = 0; p < n2; p++) { n1 += norm(y[p]); n3 += norm(x[p]); } if (n3 > 0) mind[type == 2 ? 3 : 2] = min(mind[type == 2 ? 3 : 2], sqrt(n1 / n3));
                for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) { u64 kk = kb + (type == 0 ? uA(i) + uA(j) : type == 1 ? uB(i) + uB(j) : uB(i) + uA(j)); F.push_back({kk, x[i * nn + j]}); } };
            if (h2) mat(0, B2); if (h2b) mat(1, B2b); if (h11) mat(2, BB);
        }
        { M m; for (auto &t : F) m[t.k] += t.c; F = pack(m); }
        double Fn = norm(F, s, r);
        // 𝒩 as a function
        P Nf; for (int j = 0; j < b; j++) Nf.push_back({OFF + uL(j), om[j]}); for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) if (Am[i][j] != 0) Nf.push_back({OFF + uB(i) + uA(j), Am[i][j]});
        P Rl; for (auto &q : byk) for (auto &t : q.second) Rl.push_back(t);
        P res = add(br(Nf, F), Rl); double rs = 0; for (auto &t : res) rs = max(rs, sz(t));
        // P_+ = P - [R] - R (deg<=2 removed) + sum_n ad^{n-1}([R]-R)/n! + ad^n P/n!   with {N,F} = [R]-R
        P NF = add(P(), Rl, -1);                 // {N,F} = [R]-R = -(part of R with k != 0)
        P Pp = add(add(Pn, hatN, -1), Rl, -1);   // = P - R_total
        P ad1 = NF, ad2 = Pn; double fact = 1;
        for (int n = 1; n <= 12; n++) { ad2 = br(ad2, F); fact *= n; Pp = add(Pp, ad2, 1 / fact); if (n >= 2) { ad1 = br(ad1, F); Pp = add(Pp, ad1, 1 / fact); } if (ad2.empty() && (n < 2 || ad1.empty())) break; }
        double dom = 0; for (auto &t : hatN) { int dj = -1; for (int j = 0; j < b; j++) if (L(t.k, j)) dj = j; if (dj >= 0) { om[dj] += t.c.real(); dom = max(dom, abs(t.c)); } for (int i = 0; i < nn; i++) for (int j = 0; j < nn; j++) if (deg(t.k) == 2 && B(t.k, i) == 1 && A(t.k, j) == 1) Am[i][j] += t.c.real(); }
        double imk0 = 0; for (auto &t : hatN) imk0 = max(imk0, fabs(t.c.imag()));
        double r2 = max(pow(e, 0.3) * r, 1e-7), e2 = norm(Pp, s, r2), low = 0; { P lo; for (auto &t : Pp) if (deg(t.k) <= 2) lo.push_back(t); low = norm(lo, s, r2); }
        printf("step %d: e=|P|=%.3e, |F|=%.3e=e^%.2f, k-range |k|<=%d (%zu vectors k), min divisors: k.om %.3g, vec %.3g, zz %.3g, zbz %.3g; residual of {N,F}+R-[R]: %.1e; k=0 terms not of normal form: %.1e, Im %.1e; |om^| %.2e;\n        |P_+|_(eta r) = %.3e = e^%.3f (needed: e^1.25), its part of degree <= 2: %.3e; terms %zu\n",
               nu, e, Fn, log(Fn) / log(e), kmax, byk.size(), mind[0], mind[1], mind[2], mind[3], rs, badk0, imk0, dom, e2, log(e2) / log(e), low, Pp.size());
        for (auto &t : F) { fprintf(ff, "%d", nu); for (int j = 0; j < b; j++) fprintf(ff, " %d", K(t.k, j)); for (int j = 0; j < b; j++) fprintf(ff, " %d", L(t.k, j)); for (int x = 0; x < nn; x++) fprintf(ff, " %d", A(t.k, x)); for (int x = 0; x < nn; x++) fprintf(ff, " %d", B(t.k, x)); fprintf(ff, " %.17g %.17g\n", t.c.real(), t.c.imag()); }
        fflush(stdout);
        Pn = Pp; e = e2; r = r2; Rcur = r; Pn = add(Pn, P());
        if (e < 1e-15) break;
    }
    fclose(ff);
    printf("OMEGA"); for (double v : om) printf(" %.17g", v); printf("\n");
    return 0;
}
