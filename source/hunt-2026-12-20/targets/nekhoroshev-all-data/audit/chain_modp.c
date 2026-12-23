/* Audit of Theorem 4 (paper, Section 8): ALL resonances of a chain of length J, by a method that shares nothing with
   the proof or with the other checks.

   The numbers alpha_j, beta_j, M_j (and zeta) are rational functions of (zeta, xi_1, ..., xi_J).  We evaluate them at a
   random point modulo a prime p of 61 bits.  A relation between them that is not an identity holds at a random point
   only with probability O(degree/p), so (up to that tiny probability, and we use two points) the solutions modulo p are
   exactly the relations that hold identically.  The lemma of the paper says which ones these are; here we only count.

   K1 : n1 - n2 + n3 - n4 + n5 = n, same for squares, n1..n5 in X, n arbitrary.
        Test (n1-n2+n3-n4+n5)^2 = n1^2-n2^2+n3^2-n4^2+n5^2 for all 5-tuples.  Count the solutions, and the solutions for
        which {n1,n3,n5} and {n2,n4,n} do not agree as multisets of labels (odd/even: up to signs) ("bad").
   K2 : exactly one entry n' outside X, the tuple ends at m_j.
        odd position : n' = m_j + c + d - a - b, n'^2 = m_j^2 + c^2 + d^2 - a^2 - b^2
        even position: n' = a + b + e - x - m_j, n'^2 = a^2 + b^2 + e^2 - x^2 - m_j^2
        Classify n': m_j (then {a,b} = {c,d} as labels is required), m_{j+1}, m_{j-1}, or anything else ("bad").
   Usage: chain_modp J signs seed        signs = 0: periodic, zeta = 0; signs = 1: odd/even, X = {+-x_l}, zeta random   */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static const u64 P = 2305843009213693951ULL;                      /* 2^61 - 1 */
static u64 mul(u64 a,u64 b){u128 t=(u128)a*b;u64 r=(u64)(t&P)+(u64)(t>>61);return r>=P?r-P:r;}
static u64 add(u64 a,u64 b){u64 r=a+b;return r>=P?r-P:r;}
static u64 sub(u64 a,u64 b){return a>=b?a-b:a+P-b;}
static u64 pw(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mul(r,a);a=mul(a,a);e>>=1;}return r;}
static u64 inv(u64 a){return pw(a,P-2);}
static u64 st;
static u64 rnd(void){st+=0x9E3779B97F4A7C15ULL;u64 z=st;z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;z^=z>>31;return z%P;}
int main(int c,char**v){
  int J=atoi(v[1]),sg=atoi(v[2]);st=strtoull(v[3],0,10);
  u64 M[64],x[128];int lab[128];int L=0;
  u64 z=sg?rnd():0;M[0]=1;x[L]=z;lab[L++]=0;
  for(int j=1;j<=J;j++){u64 xi=rnd();u64 al=mul(M[j-1],inv(sub(xi,1))),be=sub(0,mul(M[j-1],inv(xi)));
    M[j]=add(M[j-1],add(al,be));x[L]=add(al,z);lab[L++]=2*j-1;x[L]=add(be,z);lab[L++]=2*j;}
  int L0=L;if(sg)for(int i=0;i<L0;i++){x[L]=sub(0,x[i]);lab[L++]=lab[i];}
  u64 m[64],m2[64],s[128];for(int j=0;j<=J;j++){m[j]=add(M[j],z);m2[j]=mul(m[j],m[j]);}
  for(int i=0;i<L;i++)s[i]=mul(x[i],x[i]);
  /* K1: loop over unordered (n1,n3,n5) and unordered (n2,n4), with multiplicities */
  unsigned long long sol=0,bad=0;
  for(int a=0;a<L;a++)for(int b=a;b<L;b++)for(int e=b;e<L;e++){
    int mo=(a==b&&b==e)?1:(a==b||b==e)?3:6;u64 S=add(add(x[a],x[b]),x[e]),Q=add(add(s[a],s[b]),s[e]);
    for(int g=0;g<L;g++)for(int d=g;d<L;d++){int me=(g==d)?1:2;
      u64 n=sub(S,add(x[g],x[d])),q=sub(Q,add(s[g],s[d]));
      if(mul(n,n)==q){sol+=mo*me;
        /* n must be +-x_l with {lab a,b,e} = {lab g,d,l} */
        int cnt[80]={0};cnt[lab[a]]++;cnt[lab[b]]++;cnt[lab[e]]++;cnt[lab[g]]--;cnt[lab[d]]--;
        int neg=0,one=-1,tot=0;for(int l=0;l<=2*J;l++){if(cnt[l]<0)neg=1;if(cnt[l]>0){one=l;tot+=cnt[l];}}
        int ok=!neg&&tot==1&&(n==x[one]||(sg&&n==sub(0,x[one])));if(!ok)bad+=mo*me;}}}
  printf("J=%d %s seed %s: |X|=%d; K1: %llu solutions, bad %llu\n",J,sg?"odd/even":"periodic",v[3],L,sol,bad);
  /* K2 */
  unsigned long long up=0,down=0,same=0,b2=0,ev=0,upok=0,dnok=0;
  for(int j=0;j<=J;j++){
    for(int a=0;a<L;a++)for(int b=a;b<L;b++){int mo=(a==b)?3:6;                /* positions of n',a,b among 1,3,5 */
      for(int g=0;g<L;g++)for(int d=g;d<L;d++){int me=(g==d)?1:2;
        u64 n=sub(add(m[j],add(x[g],x[d])),add(x[a],x[b])),q=sub(add(m2[j],add(s[g],s[d])),add(s[a],s[b]));
        if(mul(n,n)!=q)continue;
        if(n==m[j]){int eq=(lab[a]==lab[g]&&lab[b]==lab[d])||(lab[a]==lab[d]&&lab[b]==lab[g]);if(eq)same+=mo*me;else b2+=mo*me;}
        else if(j<J&&n==m[j+1]){up+=mo*me;if(a==0&&b==0&&((g==2*j+1&&d==2*j+2)))upok+=mo*me;}
        else if(j>0&&n==m[j-1]){down+=mo*me;if(g==0&&d==0&&a==2*j-1&&b==2*j)dnok+=mo*me;}
        else b2+=mo*me;}}
    for(int a=0;a<L;a++)for(int b=a;b<L;b++)for(int e=b;e<L;e++)for(int g=0;g<L;g++){
        u64 n=sub(add(add(x[a],x[b]),x[e]),add(x[g],m[j])),q=sub(add(add(s[a],s[b]),s[e]),add(s[g],m2[j]));
        if(mul(n,n)==q)ev++;}
  }
  printf("   K2: up %llu (of the stated form %llu, expected %d), down %llu (stated form %llu, expected %d), n'=m_j %llu, bad %llu; n' in an even position: %llu\n",
         up,upok,6*J,down,dnok,6*J,same,b2,ev);
  return (bad||b2||ev||up!=6ULL*J||down!=6ULL*J||upok!=up||dnok!=down);
}
