// Rational points s_r=a_r/b, t_r=c_r/b (d=b^2, d*M_0=b^2) that satisfy (1.7) and (C1),(C2) of GROWTH-3 exactly:
// all (q+1,q) tuples from Lambda_* are tested in integers (64 bit, products 128 bit).
// usage: b4 q J sym R bmax nprint
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;
typedef long long ll; typedef __int128 LL;
int J,q,n,m;
static bool inV(const vector<int>&v){ vector<int> mm(J+2,0);
  for(int r=1;r<=J;r++){ int b=J+1+3*(r-1); mm[r]=-v[b]; if(v[b+1]!=-mm[r]||v[b+2]!=2*mm[r]) return false; }
  for(int j=0;j<=J;j++) if(v[j]!=mm[j]-mm[j+1]) return false; return true; }
struct Tup{ vector<vector<unsigned char>> c; };
static Tup gen(int k){ Tup T; vector<unsigned char> c(k,0); while(true){ T.c.push_back(c); int i=k-1; while(i>=0&&c[i]==m-1)i--; if(i<0)break; unsigned char v=c[i]+1; for(int j=i;j<k;j++)c[j]=v; } return T; }
int main(int argc,char**argv){
  q=atoi(argv[1]); J=atoi(argv[2]); int sym=atoi(argv[3]); double R=atof(argv[4]); int bmax=atoi(argv[5]); int npr=atoi(argv[6]);
  n=4*J+1; m=sym?2*n:n; Tup TL=gen(q+1),TR=gen(q); int printed=0; ll tested=0,passed=0;
  for(ll b=1;b<=bmax&&printed<npr;b++){
    // enumerate chains recursively; candidates close to the base point: |a^2/b^2 - (M+1/R)| etc. are enforced through (1.7)
    vector<vector<pair<ll,ll>>> stack; ll D=b*b;
    vector<ll> a(J),c(J); 
    // recursive lambda
    auto rec=[&](auto&&self,int r,ll M,vector<ll>&Ms,vector<ll>&low)->void{
      if(printed>=npr) return;
      if(r==J){
        vector<ll> f=Ms; f.insert(f.end(),low.begin(),low.end());
        ll g=0; for(ll x:f) g=gcd(g,llabs(x)); if(g>1) return;      // d can be made smaller: skip
        vector<ll> val=f; if(sym) for(ll x:f) val.push_back(-x);
        vector<ll> srt; for(ll x:f){ srt.push_back(x); srt.push_back(-x);} sort(srt.begin(),srt.end()); if(unique(srt.begin(),srt.end())!=srt.end()) return;
        tested++;
        vector<ll> LS,RS; vector<LL> LQ,RQ;
        for(auto&t:TL.c){ ll s=0; LL qq=0; for(auto i:t){ s+=val[i]; qq+=(LL)val[i]*val[i]; } LS.push_back(s); LQ.push_back(qq); }
        for(auto&t:TR.c){ ll s=0; LL qq=0; for(auto i:t){ s+=val[i]; qq+=(LL)val[i]*val[i]; } RS.push_back(s); RQ.push_back(qq); }
        ll hits=0;
        for(size_t j=0;j<RS.size();j++) for(size_t i=0;i<LS.size();i++){ ll x=LS[i]-RS[j]; if((LL)x*x!=LQ[i]-RQ[j]) continue; hits++;
          int k=-1; for(int u=0;u<m;u++) if(val[u]==x) k=u; if(k<0) return;
          vector<int> vp(n,0),vm(n,0); for(auto u:TL.c[i]) (u<n?vp[u]:vm[u-n])++; for(auto u:TR.c[j]) (u<n?vp[u]:vm[u-n])--; (k<n?vp[k]:vm[k-n])--; if(!inV(vp)||!inV(vm)) return; }
        passed++; printed++;
        printf("q=%d J=%d %s R=%g: b=%lld",q,J,sym?"L u -L":"L",R,b); for(int i=0;i<J;i++) printf(" s%d=%lld/%lld t%d=%lld/%lld",i+1,a[i],b,i+1,c[i],b);
        printf(" | d=%lld M:",D); for(ll x:Ms) printf(" %lld",x); printf(" (alpha,beta,g):"); for(int i=0;i<J;i++) printf(" (%lld,%lld,%lld)",low[3*i],low[3*i+1],low[3*i+2]);
        printf(" | relations %lld\n",hits); fflush(stdout); return; }
      double lim=2.0/R*D; ll s0=(ll)ceil(sqrt((double)M)), s1=(ll)floor(sqrt((double)M+4*lim))+1;
      for(ll s=max(1LL,s0-3);s<=s1&&printed<npr;s++) for(ll t=1;t<=s1&&printed<npr;t++){
        ll al=M+s*s-2*s*t, be=M+t*t-2*s*t, g=M-s*t, M1=M+(s-t)*(s-t);
        if(fabs((double)al)>lim||fabs((double)be)>lim||fabs((double)g)>lim) continue;
        if((double)M1*M1 < (double)D*D*(1+(r+1)/(2*R*R))) continue;
        a[r]=s;c[r]=t; Ms.push_back(M1); low.push_back(al);low.push_back(be);low.push_back(g);
        self(self,r+1,M1,Ms,low); Ms.pop_back(); low.resize(low.size()-3); } };
    vector<ll> Ms(1,D),low; rec(rec,0,D,Ms,low);
  }
  printf("# q=%d J=%d sym=%d R=%g: tested %lld candidates, passed %lld\n",q,J,sym,R,tested,passed);
}
