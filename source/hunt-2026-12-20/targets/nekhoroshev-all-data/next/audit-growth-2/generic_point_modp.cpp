// Audit 2, check of Lemma 4 (C1), (C2) at a GENERIC point, in the prime field F_p, p = 2^61-1.
// Independent of the proof of Lemma 3: xi_r, g_r are random elements of F_p, all modes are
// computed in F_p from (1.1), and every combination of five entries (three left, two right)
// is tested.  A rational function that is not identically zero vanishes at a random point of
// F_p only with probability deg/p, so (up to a total failure probability of order 1e-6) the
// hits are exactly the IDENTITIES.  Lemma 3 / Lemma 4 say which identities there are.
//
// usage: ./generic_point_modp J sym seed
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <string>
#include <algorithm>
#include <random>
#include <map>
#include <set>
#include <array>
typedef unsigned __int128 u128;
typedef uint64_t u64;
static const u64 P = (1ULL << 61) - 1;
static inline u64 red(u128 x) { u64 lo = (u64)(x & P), hi = (u64)(x >> 61); u64 r = lo + hi; if (r >= P) r -= P; return r; }
static inline u64 mul(u64 a, u64 b) { return red((u128)a * b); }
static inline u64 add(u64 a, u64 b) { u64 r = a + b; if (r >= P) r -= P; return r; }
static inline u64 sub(u64 a, u64 b) { return a >= b ? a - b : a + P - b; }
static u64 pw(u64 a, u64 e) { u64 r = 1; while (e) { if (e & 1) r = mul(r, a); a = mul(a, a); e >>= 1; } return r; }
static u64 inv(u64 a) { return pw(a, P - 2); }

int main(int argc, char **argv) {
    int J = atoi(argv[1]); int sym = atoi(argv[2]); u64 seed = strtoull(argv[3], 0, 10);
    std::mt19937_64 rng(seed);
    auto rnd = [&]() { return rng() % P; };
    std::vector<u64> val; std::vector<std::string> name;
    std::vector<u64> M(J + 1), A(J + 1), B(J + 1), G(J + 1);
    M[0] = 1;
    for (int r = 1; r <= J; r++) {
        u64 xi = rnd(), g = rnd();
        u64 Pr = sub(M[r - 1], g);
        u64 a = mul(Pr, inv(sub(xi, 1)));
        u64 b = sub(0, mul(Pr, inv(xi)));
        M[r] = add(M[r - 1], add(a, b));
        A[r] = add(g, a); B[r] = add(g, b); G[r] = g;
        // direct test of (1.3)
        u64 l1 = add(M[r], add(g, g)), r1 = add(M[r - 1], add(A[r], B[r]));
        u64 l2 = add(mul(M[r], M[r]), mul(2, mul(g, g)));
        u64 r2 = add(mul(M[r - 1], M[r - 1]), add(mul(A[r], A[r]), mul(B[r], B[r])));
        if (l1 != r1 || l2 != r2) { printf("(1.3) FAILS at r=%d\n", r); return 1; }
    }
    // labels: id 0..4J ; sign separately
    std::vector<int> lab, sg;
    auto push = [&](u64 v, int id, const std::string &s) {
        val.push_back(v); lab.push_back(id); sg.push_back(1); name.push_back(s);
    };
    int id = 0;
    std::vector<int> idM(J + 1), idA(J + 1), idB(J + 1), idG(J + 1);
    for (int j = 0; j <= J; j++) { idM[j] = id; push(M[j], id++, "M" + std::to_string(j)); }
    for (int r = 1; r <= J; r++) {
        idA[r] = id; push(A[r], id++, "a" + std::to_string(r));
        idB[r] = id; push(B[r], id++, "b" + std::to_string(r));
        idG[r] = id; push(G[r], id++, "g" + std::to_string(r));
    }
    int n0 = (int)val.size();
    if (sym) for (int i = 0; i < n0; i++) { val.push_back(sub(0, val[i])); lab.push_back(lab[i]); sg.push_back(-1); name.push_back("-" + name[i]); }
    int n = (int)val.size();
    std::map<u64, int> where;
    for (int i = 0; i < n; i++) { if (where.count(val[i])) { printf("coincidence of modes %s %s\n", name[i].c_str(), name[where[val[i]]].c_str()); return 1; } where[val[i]] = i; }
    std::vector<u64> sq(n); for (int i = 0; i < n; i++) sq[i] = mul(val[i], val[i]);

    struct T { u64 s, q; int a, b, c; };
    std::vector<T> tr;
    for (int a = 0; a < n; a++) for (int b = a; b < n; b++) for (int c = b; c < n; c++)
        tr.push_back({add(val[a], add(val[b], val[c])), add(sq[a], add(sq[b], sq[c])), a, b, c});
    // (C1): for all left triples and all right pairs
    u64 tested = 0, hits = 0, bad = 0;
    std::vector<std::array<u64, 2>> pr; std::vector<std::array<int, 2>> pi;
    for (int a = 0; a < n; a++) for (int b = a; b < n; b++) { pr.push_back({add(val[a], val[b]), add(sq[a], sq[b])}); pi.push_back({a, b}); }
    for (auto &t : tr) for (size_t k = 0; k < pr.size(); k++) {
        tested++;
        u64 S = sub(t.s, pr[k][0]);
        if (mul(S, S) == sub(t.q, pr[k][1])) {
            hits++;
            if (!where.count(S)) {
                bad++;
                if (bad < 10) printf("C1 violated: %s %s %s | %s %s\n", name[t.a].c_str(), name[t.b].c_str(), name[t.c].c_str(), name[pi[k][0]].c_str(), name[pi[k][1]].c_str());
            }
        }
    }
    // (C2): coincidences of (sum, sum of squares) among multisets of three
    std::sort(tr.begin(), tr.end(), [](const T &x, const T &y) { return x.s != y.s ? x.s < y.s : x.q < y.q; });
    std::set<std::pair<int, int>> found; // (r, sign)
    int nontriv = 0, unexpected = 0;
    for (size_t i = 0; i < tr.size();) {
        size_t j = i; while (j < tr.size() && tr[j].s == tr[i].s && tr[j].q == tr[i].q) j++;
        for (size_t x = i; x < j; x++) for (size_t y = x + 1; y < j; y++) {
            nontriv++;
            auto key = [&](const T &t) { std::multiset<std::pair<int, int>> m; for (int c : {t.a, t.b, t.c}) m.insert({lab[c], sg[c]}); return m; };
            auto kx = key(tr[x]), ky = key(tr[y]);
            bool ok = false;
            for (int r = 1; r <= J && !ok; r++) for (int th = -1; th <= 1; th += 2) {
                std::multiset<std::pair<int, int>> u{{idM[r], th}, {idG[r], th}, {idG[r], th}}, v{{idM[r - 1], th}, {idA[r], th}, {idB[r], th}};
                if ((kx == u && ky == v) || (kx == v && ky == u)) { ok = true; found.insert({r, th}); break; }
            }
            if (!ok) { unexpected++; if (unexpected < 10) printf("C2 unexpected: %s %s %s = %s %s %s\n", name[tr[x].a].c_str(), name[tr[x].b].c_str(), name[tr[x].c].c_str(), name[tr[y].a].c_str(), name[tr[y].b].c_str(), name[tr[y].c].c_str()); }
        }
        i = j;
    }
    printf("J=%d sym=%d seed=%llu modes=%d | C1: tested %llu, resonant completions %llu, outside the set %llu | C2: non-trivial coincidences %d (expected %d), unexpected %d, distinct (r,theta) found %zu\n",
           J, sym, (unsigned long long)seed, n, (unsigned long long)tested, (unsigned long long)hits, (unsigned long long)bad, nontriv, J * (sym ? 2 : 1), unexpected, found.size());
    return 0;
}
