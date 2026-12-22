// Audit 2: small closed integer chains for J = 2, 3 (4), up to translation (M_0 = 0), by width of the mode set.
// usage: ./chains3 J width [maxprint]
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <map>
#include <set>
#include <unordered_map>
#include <array>
#include <cstdint>
using namespace std;
typedef long long ll;
struct Step { int M2, al, be, g; };
static int J, W, best, maxprint; static ll cnt = 0, tested = 0;
static vector<pair<int, vector<int>>> sols;
static vector<Step> steps(int M, int lo, int hi) { // all modes in [lo,hi]
    vector<Step> o;
    for (int g = lo; g <= hi; g++) { int p = M - g; if (!p) continue; int q = p * p;
        for (int e = 1; e <= q; e++) if (q % e == 0) for (int s = 1; s >= -1; s -= 2) {
            int a = -p + s * e, b = -p + s * (q / e); if (a < b) continue;
            int al = g + a, be = g + b, M2 = M + a + b;
            if (al > hi || be < lo || M2 > hi || M2 < lo || al < lo || be > hi) continue;
            set<int> S{M, M2, al, be, g}; if (S.size() < 5) continue;
            o.push_back({M2, al, be, g}); } }
    return o; }
static bool closed(const vector<int> &m, int rels) {
    vector<int> L(m); sort(L.begin(), L.end()); int n = L.size();
    static vector<char> in; int lo = L[0], hi = L[n - 1]; in.assign(hi - lo + 1, 0); for (int x : L) in[x - lo] = 1;
    vector<array<ll, 2>> pr; for (int i = 0; i < n; i++) for (int j = i; j < n; j++) pr.push_back({L[i] + L[j], (ll)L[i] * L[i] + (ll)L[j] * L[j]});
    map<pair<ll, ll>, int> cntk; int coll = 0;
    for (int i = 0; i < n; i++) for (int j = i; j < n; j++) for (int k = j; k < n; k++) {
        ll s = L[i] + L[j] + L[k], q = (ll)L[i] * L[i] + (ll)L[j] * L[j] + (ll)L[k] * L[k];
        for (auto &p : pr) { ll x = s - p[0]; if (x * x == q - p[1]) { if (x < lo || x > hi || !in[x - lo]) return false; } }
        coll += cntk[{s, q}]++; }
    return coll == rels; }
static void rec(int r, int M, vector<int> &modes, int lo, int hi, vector<int> &desc) {
    if (r == J) { tested++; if (closed(modes, J)) { cnt++; auto mm = minmax_element(modes.begin(), modes.end()); sols.push_back({*mm.second - *mm.first, desc}); } return; }
    // current extent of modes
    auto mm = minmax_element(modes.begin(), modes.end()); int mn = *mm.first, mx = *mm.second;
    for (auto &s : steps(M, max(lo, mx - W), min(hi, mn + W))) {
        int a = min({s.M2, s.al, s.be, s.g, mn}), b = max({s.M2, s.al, s.be, s.g, mx}); if (b - a > W) continue;
        bool dup = false; for (int x : modes) if (x == s.M2 || x == s.al || x == s.be || x == s.g) dup = true; if (dup) continue;
        size_t k = modes.size(); modes.insert(modes.end(), {s.M2, s.al, s.be, s.g});
        if (r + 1 == J || closed(modes, r + 1)) { desc.insert(desc.end(), {M, s.M2, s.al, s.be, s.g}); rec(r + 1, s.M2, modes, lo, hi, desc); desc.resize(desc.size() - 5); }
        modes.resize(k); } }
int main(int c, char **v) { J = atoi(v[1]); W = atoi(v[2]); maxprint = c > 3 ? atoi(v[3]) : 5;
    vector<int> modes{0}, desc; rec(0, 0, modes, -W, W, desc);
    sort(sols.begin(), sols.end()); printf("J=%d width<=%d: tested %lld, closed %lld\n", J, W, tested, cnt);
    for (int i = 0; i < (int)sols.size() && i < maxprint; i++) { printf(" width %d:", sols[i].first); auto &d = sols[i].second; for (size_t k = 0; k < d.size(); k += 5) printf(" (%d->%d | %d %d %d)", d[k], d[k + 1], d[k + 2], d[k + 3], d[k + 4]); printf("\n"); }
    return 0; }
