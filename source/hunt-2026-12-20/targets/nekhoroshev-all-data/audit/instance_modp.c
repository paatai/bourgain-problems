/* Conditions (K1) and (K2) of the paper (Section 8) at ONE given rational point (zeta, xi_1, ..., xi_J), J up to about 120.

   All numbers are reduced modulo p = 2^61 - 1.  A relation that holds over Q also holds modulo p, because p does not divide
   any denominator (this is tested).  So "no violation modulo p" proves that there is no violation over Q.
   Input (stdin):  J  zeta_num zeta_den  then J lines  xi_num xi_den.   zeta = 0: periodic case; zeta > 0: X = {+-x_l}.
   Same classification of the solutions as in chain_modp.c; exit status 0 if (K1), (K2) hold and all numbers are distinct. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64; typedef unsigned long long ull;
static const u64 P = 2305843009213693951ULL;
static inline u64 mul(u64 a,u64 b){u128 t=(u128)a*b;u64 r=(u64)(t&P)+(u64)(t>>61);return r>=P?r-P:r;}
static inline u64 add(u64 a,u64 b){u64 r=a+b;return r>=P?r-P:r;}
static inline u64 sub(u64 a,u64 b){return a>=b?a-b:a+P-b;}
static u64 pw(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mul(r,a);a=mul(a,a);e>>=1;}return r;}
static u64 inv(u64 a){if(a==0){printf("p divides a denominator\n");exit(2);}return pw(a,P-2);}
#define MX 640
static u64 M[MX],x[MX],s[MX],m[MX],m2[MX],*ps,*pq;static int lab[MX],*pg,*pd,cnt[MX];
int main(void){
  int J;long long a_,b_;if(scanf("%d %lld %lld",&J,&a_,&b_)!=3)return 3;
  int sg=a_!=0,L=0;u64 z=mul((u64)a_%P,inv((u64)b_%P));M[0]=1;x[L]=z;lab[L++]=0;
  for(int j=1;j<=J;j++){if(scanf("%lld %lld",&a_,&b_)!=2)return 3;
    u64 xi=mul((u64)a_%P,inv((u64)b_%P)),al=mul(M[j-1],inv(sub(xi,1))),be=sub(0,mul(M[j-1],inv(xi)));
    M[j]=add(M[j-1],add(al,be));x[L]=add(al,z);lab[L++]=2*j-1;x[L]=add(be,z);lab[L++]=2*j;}
  int L0=L;if(sg)for(int i=0;i<L0;i++){x[L]=sub(0,x[i]);lab[L++]=lab[i];}
  for(int i=0;i<L;i++)s[i]=mul(x[i],x[i]);
  int dist=1;for(int i=0;i<L;i++)for(int k=0;k<i;k++)if(x[i]==x[k])dist=0;
  for(int j=0;j<=J;j++){m[j]=add(M[j],z);m2[j]=mul(m[j],m[j]);for(int i=0;i<L;i++)if(x[i]==m[j]||x[i]==sub(0,m[j]))dist=0;}
  int np=L*(L+1)/2,t=0;ps=malloc(8*np);pq=malloc(8*np);pg=malloc(4*np);pd=malloc(4*np);
  for(int g=0;g<L;g++)for(int d=g;d<L;d++){ps[t]=add(x[g],x[d]);pq[t]=add(s[g],s[d]);pg[t]=g;pd[t++]=d;}
  ull sol=0,bad=0;
  for(int a=0;a<L;a++)for(int b=a;b<L;b++)for(int e=b;e<L;e++){
    int mo=(a==b&&b==e)?1:(a==b||b==e)?3:6;u64 S=add(add(x[a],x[b]),x[e]),Q=add(add(s[a],s[b]),s[e]);
    for(int i=0;i<np;i++){u64 n=sub(S,ps[i]);if(mul(n,n)!=sub(Q,pq[i]))continue;
      int g=pg[i],d=pd[i],me=(g==d)?1:2;sol+=mo*me;
      cnt[lab[a]]++;cnt[lab[b]]++;cnt[lab[e]]++;cnt[lab[g]]--;cnt[lab[d]]--;
      int neg=0,one=-1,tot=0;for(int l=0;l<=2*J;l++){if(cnt[l]<0)neg=1;if(cnt[l]>0){one=l;tot+=cnt[l];}}
      cnt[lab[a]]=cnt[lab[b]]=cnt[lab[e]]=cnt[lab[g]]=cnt[lab[d]]=0;
      int ok=!neg&&tot==1&&(n==x[one]||(sg&&n==sub(0,x[one])));if(!ok)bad+=mo*me;}}
  printf("J=%d %s: |X|=%d, all numbers distinct: %s; (K1): %llu solutions, bad %llu\n",J,sg?"odd/even":"periodic",L,dist?"yes":"NO",sol,bad);fflush(stdout);
  ull up=0,down=0,same=0,b2=0,ev=0,upok=0,dnok=0;
  for(int j=0;j<=J;j++){
    for(int i=0;i<np;i++){u64 S=sub(m[j],ps[i]),Q=sub(m2[j],pq[i]);int a=pg[i],b=pd[i],mo=(a==b)?3:6;   /* a, b: odd positions */
      for(int k=0;k<np;k++){u64 n=add(S,ps[k]);if(mul(n,n)!=add(Q,pq[k]))continue;
        int g=pg[k],d=pd[k],me=(g==d)?1:2;
        if(n==m[j]){int eq=(lab[a]==lab[g]&&lab[b]==lab[d])||(lab[a]==lab[d]&&lab[b]==lab[g]);if(eq)same+=mo*me;else b2+=mo*me;}
        else if(j<J&&n==m[j+1]){up+=mo*me;if(a==0&&b==0&&g==2*j+1&&d==2*j+2)upok+=mo*me;}
        else if(j>0&&n==m[j-1]){down+=mo*me;if(g==0&&d==0&&a==2*j-1&&b==2*j)dnok+=mo*me;}
        else b2+=mo*me;}}
    for(int i=0;i<np;i++)for(int e=pd[i];e<L;e++){u64 S=sub(add(ps[i],x[e]),m[j]),Q=sub(add(pq[i],s[e]),m2[j]);
      for(int g=0;g<L;g++){u64 n=sub(S,x[g]);if(mul(n,n)==sub(Q,s[g]))ev++;}}
  }
  printf("   (K2): up %llu (stated form %llu, expected %d), down %llu (stated form %llu, expected %d), n'=m_j %llu, bad %llu; n' in an even position: %llu\n",
         up,upok,6*J,down,dnok,6*J,same,b2,ev);
  return !dist||bad||b2||ev||up!=6ULL*J||down!=6ULL*J||upok!=up||dnok!=down;
}
