// Brute force test of (C1), (C2) of GROWTH-3, Lemma 3.
// All pairs (multiset of q+1 left entries, multiset of q right entries) from Lambda_*; the last right entry n'
// is computed from the linear equation, so it may be any number; then the quadratic equation is tested.
// Points: random in F_p, p = 2^61-1 (a hit is then an identity, up to probability ~ 1e-8), or given integers.
// usage: b1 q J sym seed npoints
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <map>
#include <unordered_map>
#include <random>
using namespace std;
typedef uint64_t u64; typedef __uint128_t u128;
static const u64 P=((u64)1<<61)-1;
static inline u64 red(u64 x){ x=(x&P)+(x>>61); return x>=P?x-P:x; }
static inline u64 add(u64 a,u64 b){ return red(a+b); }
static inline u64 sub(u64 a,u64 b){ return a>=b?a-b:a+P-b; }
static inline u64 mul(u64 a,u64 b){ u128 t=(u128)a*b; u64 lo=(u64)t&P, hi=(u64)(t>>61); return red(lo+hi); }
int J,q,n,m;
vector<u64> f;               // labels: M_0..M_J, then alpha,beta,g for r=1..J
vector<u64> val;             // elements of Lambda_*
struct Rec{u64 s,q2; };
static void gen(int k,vector<Rec>&R,vector<vector<unsigned char>>&C){
  vector<unsigned char> c(k,0);
  while(true){
    u64 s=0,qq=0; for(int i=0;i<k;i++){ s=add(s,val[c[i]]); qq=add(qq,mul(val[c[i]],val[c[i]])); }
    R.push_back({s,qq}); C.push_back(c);
    int i=k-1; while(i>=0&&c[i]==m-1) i--; if(i<0) break;
    unsigned char v=c[i]+1; for(int j=i;j<k;j++) c[j]=v;
  }
}
static bool inV(const vector<int>&v){
  // v = sum m_r e^(r):  alpha_r:-m_r, beta_r:-m_r, g_r:2m_r, M_j: m_j-m_{j+1} (m_0=m_{J+1}=0)
  vector<int> mm(J+2,0);
  for(int r=1;r<=J;r++){ int b=J+1+3*(r-1); mm[r]=-v[b]; if(v[b+1]!=-mm[r]||v[b+2]!=2*mm[r]) return false; }
  for(int j=0;j<=J;j++) if(v[j]!=mm[j]-mm[j+1]) return false;
  return true;
}
int main(int argc,char**argv){
  q=atoi(argv[1]); J=atoi(argv[2]); int sym=atoi(argv[3]); u64 seed=atoll(argv[4]); int npt=atoi(argv[5]);
  n=4*J+1; m=sym?2*n:n; mt19937_64 rng(seed);
  for(int pt=0;pt<npt;pt++){
    vector<u64> M(1,1),low; 
    for(int r=0;r<J;r++){ u64 s=rng()%P,t=rng()%P,a=M.back(),st=mul(s,t),st2=add(st,st),d=sub(s,t);
      low.push_back(sub(add(a,mul(s,s)),st2)); low.push_back(sub(add(a,mul(t,t)),st2)); low.push_back(sub(a,st)); M.push_back(add(a,mul(d,d))); }
    f=M; f.insert(f.end(),low.begin(),low.end());
    val=f; if(sym) for(int i=0;i<n;i++) val.push_back(sub(0,f[i]));
    unordered_map<u64,int> pos; for(int i=0;i<m;i++) pos[val[i]]=i;
    if((int)pos.size()!=m){ printf("collision\n"); return 1; }
    vector<Rec> L,R; vector<vector<unsigned char>> CL,CR; gen(q+1,L,CL); gen(q,R,CR);
    u64 hits=0,bad1=0,bad2=0,nontriv=0; map<int,u64> bysize;
    for(size_t j=0;j<R.size();j++){ u64 rs=R[j].s,rq=R[j].q2;
      for(size_t i=0;i<L.size();i++){ u64 x=sub(L[i].s,rs);
        if(mul(x,x)==sub(L[i].q2,rq)){ hits++;
          auto it=pos.find(x); if(it==pos.end()){ bad1++; continue; }
          vector<int> vp(n,0),vm(n,0);
          for(unsigned char c:CL[i]) (c<n?vp[c]:vm[c-n])++;
          for(unsigned char c:CR[j]) (c<n?vp[c]:vm[c-n])--;
          (it->second<n?vp[it->second]:vm[it->second-n])--;
          if(!inV(vp)||!inV(vm)) bad2++;
          int sz=0; for(int k=0;k<n;k++) sz+=abs(vp[k])+abs(vm[k]); bysize[sz]++; if(sz) nontriv++;
        } } }
    printf("q=%d J=%d %s point %d: %zu x %zu pairs = %.3g, relations %llu (not trivial %llu), last entry outside %llu, (C2) violated %llu; |v|:count",q,J,sym?"L u -L":"L     ",pt,L.size(),R.size(),(double)L.size()*R.size(),(unsigned long long)hits,(unsigned long long)nontriv,(unsigned long long)bad1,(unsigned long long)bad2);
    for(auto&k:bysize) printf(" %d:%llu",k.first,(unsigned long long)k.second); printf("\n"); fflush(stdout);
  }
}
