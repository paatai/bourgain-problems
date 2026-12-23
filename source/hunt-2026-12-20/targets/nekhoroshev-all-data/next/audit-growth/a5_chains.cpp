// Audit script a5 (C++ version): integer chains with (C1),(C2) exactly, for the PDE test.
// usage: a5_chains J Mmax lowfrac M0min M0max [sym]   (sym=1: closedness of L u -L) -> prints closed chains with max |mode| <= Mmax,
// low modes |.| <= lowfrac*M0.  Prefixes are pruned: (C1)+(C2) for a chain implies (C1)+(C2) for its prefixes.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
#include <cmath>
using namespace std; typedef long long ll;
int J; ll Mmax; double lf; int SYM = 0;
struct St { ll g, a, b, M2; };
static bool closedset(const vector<ll>& S0, const vector<array<ll,5>>& ch) { // S: labels M0, then g,a,b,M per step
  vector<ll> S = S0; if (SYM) { for (ll x : S0) { if (x == 0) return false; for (ll y : S0) if (x == -y) return false; } for (ll x : S0) S.push_back(-x); }
  int n = S.size();
  auto in = [&](ll m) { for (ll s : S) if (s == m) return true; return false; };
  for (int i = 0; i < n; i++) for (int j = i; j < n; j++) for (int k = j; k < n; k++) {
    ll s = S[i] + S[j] + S[k], q = S[i]*S[i] + S[j]*S[j] + S[k]*S[k];
    for (int u = 0; u < n; u++) for (int v = u; v < n; v++) {
      ll m = s - S[u] - S[v]; if (m * m != q - S[u]*S[u] - S[v]*S[v]) continue;
      if (!in(m)) return false;
      array<ll,3> L = {S[i], S[j], S[k]}, R = {S[u], S[v], m}; sort(L.begin(), L.end()); sort(R.begin(), R.end());
      if (L == R) continue; bool ok = false;
      for (auto& c : ch) for (ll th = 1; th >= (SYM ? -1 : 1); th -= 2) { array<ll,3> X = {th*c[4], th*c[1], th*c[1]}, Y = {th*c[0], th*c[2], th*c[3]}; sort(X.begin(), X.end()); sort(Y.begin(), Y.end());
        if ((L == X && R == Y) || (L == Y && R == X)) { ok = true; break; } }
      if (!ok) return false;
    }
  }
  return true;
}
ll nfound = 0; double best = 0;
static void rec(ll M0, ll M, ll L, vector<ll>& S, vector<array<ll,5>>& ch) {
  if ((int)ch.size() == J) { nfound++; double r = (double)M / M0; if (r > best || nfound <= 3) { best = max(best, r); printf("ratio %.4f M0=%lld:", r, M0);
      for (auto& c : ch) printf(" (%lld; g=%lld a=%lld b=%lld; %lld)", c[0], c[1], c[2], c[3], c[4]); printf("\n"); fflush(stdout); } return; }
  for (ll g = -L; g <= L; g++) { ll m = M - g; if (m <= 0) continue; ll m2 = m * m;
    // alpha=g+u-m, |alpha|<=L -> u in [m-g-L, m-g+L]
    for (ll u = max(1LL, m - g - L); u < m && u <= m - g + L; u++) if (m2 % u == 0) { ll v = m2 / u; ll a = g + u - m, b = g + v - m; if (llabs(b) > L) continue;
      ll M2 = M + u + v - 2 * m; if (M2 <= M || M2 > Mmax) continue;
      bool dup = (g == a || g == b || a == b || g == M2 || a == M2 || b == M2); for (ll s : S) if (s == g || s == a || s == b || s == M2) dup = true; if (dup) continue;
      size_t o = S.size(); S.push_back(g); S.push_back(a); S.push_back(b); S.push_back(M2); ch.push_back({M, g, a, b, M2});
      if (closedset(S, ch)) rec(M0, M2, L, S, ch);
      ch.pop_back(); S.resize(o);
    } }
}
int main(int c, char** v) { J = atoi(v[1]); Mmax = atoll(v[2]); lf = atof(v[3]); ll a = atoll(v[4]), b = atoll(v[5]); if (c > 6) SYM = atoi(v[6]);
  for (ll M0 = a; M0 <= b; M0++) { vector<ll> S = {M0}; vector<array<ll,5>> ch; rec(M0, M0, (ll)floor(lf * M0), S, ch); }
  printf("J=%d sym=%d Mmax=%lld lowfrac=%.2f M0=%lld..%lld: %lld closed chains, best ratio %.4f\n", J, SYM, Mmax, lf, a, b, nfound, best); }
