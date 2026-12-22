// Audit helper for a3: reads J and the 4J+1 residues f_l mod p=2^61-1 of ONE rational point, tests all
// (unordered triple, unordered pair) for (C1),(C2) modulo p. "No failure mod p" proves the statement at this point.
#include <cstdio>
#include <cstdint>
#include <vector>
#include <array>
#include <algorithm>
#include <iostream>
using namespace std; typedef unsigned __int128 u128; typedef uint64_t u64;
static const u64 P=(1ULL<<61)-1;
static inline u64 mul(u64 a,u64 b){u128 t=(u128)a*b;u64 r=(u64)(t&P)+(u64)(t>>61);if(r>=P)r-=P;return r;}
static inline u64 add(u64 a,u64 b){u64 r=a+b;if(r>=P)r-=P;return r;}
static inline u64 sub(u64 a,u64 b){return a>=b?a-b:a+P-b;}
int main(){int J;cin>>J;int NL=4*J+1;vector<u64>f(2*NL),q(2*NL);for(int l=0;l<NL;l++){cin>>f[l];f[NL+l]=sub(0,f[l]);}
 for(int l=0;l<2*NL;l++)q[l]=mul(f[l],f[l]);
 auto cls=[&](array<int,3>L,array<int,3>R){sort(L.begin(),L.end());sort(R.begin(),R.end());if(L==R)return 0;
  for(int o=0;o<=NL;o+=NL)for(int r=1;r<=J;r++){int a=J+1+3*(r-1);array<int,3>X={o+r,o+a+2,o+a+2},Y={o+r-1,o+a,o+a+1};sort(X.begin(),X.end());sort(Y.begin(),Y.end());if((L==X&&R==Y)||(L==Y&&R==X))return r;}return -1;};
 for(int sym=0;sym<2;sym++){int n=sym?2*NL:NL;bool dist=true;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(f[a]==f[b])dist=false;
  long long b1=0,b2=0,nt=0,tr=0;
  for(int i=0;i<n;i++)for(int j=i;j<n;j++)for(int k=j;k<n;k++){u64 s3=add(add(f[i],f[j]),f[k]),q3=add(add(q[i],q[j]),q[k]);
   for(int u=0;u<n;u++)for(int v=u;v<n;v++){u64 m=sub(sub(s3,f[u]),f[v]),mm=sub(sub(q3,q[u]),q[v]);if(mul(m,m)!=mm)continue;
    int w=-1;for(int l=0;l<n;l++)if(f[l]==m){w=l;break;}if(w<0){b1++;continue;}int c=cls({i,j,k},{u,v,w});if(c<0)b2++;else if(c)nt++;else tr++;}}
  bool ok=dist&&!b1&&!b2&&nt==5LL*J*(sym?2:1);
  printf("[%s: distinct=%d trivial=%lld nontrivial=%lld C1fail=%lld C2fail=%lld %s] ",sym?"L u -L":"L",(int)dist,tr,nt,b1,b2,ok?(sym?"OKSYM":"OK"):"FAIL");}
 printf("\n");}
