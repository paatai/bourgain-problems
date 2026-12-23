/* Auditor's own program: Lyapunov exponent of u(j+1)+u(j-1)+V(A^j x)u(j)=E u(j) over a toral automorphism.
   Orbits: x = (a,b)/p with a prime p near 2^62 and exact integer arithmetic modulo p.
   stdin:  a11 a12 a21 a22
           nterms, then nterms lines: k1 k2 amplitude phase   (V = sum amplitude*cos(2 pi k.x + phase))
           const
           nE Emin Emax       (or: 0 m  followed by m energies)
           N  nseeds  seed0
   stdout: for each energy: E mean(L) standard error over the seeds
   For every seed two orthogonal start vectors are propagated and the larger growth is used. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef __int128 i128;
typedef int64_t i64;
static const i64 P = 4611686018427387847LL; /* largest prime below 2^62 (checked with sympy) */
static uint64_t s[2];
static uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t rnd(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,24)^b^(b<<16);s[1]=rotl(b,37);return r;}
static i64 md(i128 z){i64 r=(i64)(z%P);return r<0?r+P:r;}
int main(void){
  i64 A[4];int nt;
  if(scanf("%ld %ld %ld %ld",&A[0],&A[1],&A[2],&A[3])!=4)return 1;
  if(scanf("%d",&nt)!=1)return 1;
  i64 *k1=malloc(nt*8),*k2=malloc(nt*8);double *am=malloc(nt*8),*ph=malloc(nt*8);
  for(int i=0;i<nt;i++)if(scanf("%ld %ld %lf %lf",&k1[i],&k2[i],&am[i],&ph[i])!=4)return 1;
  double cst;if(scanf("%lf",&cst)!=1)return 1;
  int nE;if(scanf("%d",&nE)!=1)return 1;
  double *E;
  if(nE>0){double a,b;if(scanf("%lf %lf",&a,&b)!=2)return 1;E=malloc(nE*8);
    for(int i=0;i<nE;i++)E[i]=nE>1?a+(b-a)*i/(nE-1):a;}
  else{if(scanf("%d",&nE)!=1)return 1;E=malloc(nE*8);for(int i=0;i<nE;i++)if(scanf("%lf",&E[i])!=1)return 1;}
  i64 N;int ns;i64 sd;if(scanf("%ld %d %ld",&N,&ns,&sd)!=3)return 1;
  int m=2*nE;
  double *e2=aligned_alloc(64,(m*8+63)/64*64),*v=aligned_alloc(64,(m*8+63)/64*64),*w=aligned_alloc(64,(m*8+63)/64*64),*lg=malloc(m*8);
  double *S1=calloc(nE,8),*S2=calloc(nE,8);
  for(int i=0;i<nE;i++){e2[2*i]=e2[2*i+1]=E[i];}
  const double tp=6.283185307179586476925286766559/(double)P;
  for(int is=0;is<ns;is++){
    s[0]=0x9E3779B97F4A7C15ULL*(uint64_t)(sd+is+1);s[1]=0xD1B54A32D192ED03ULL^(uint64_t)(sd+is);
    for(int i=0;i<20;i++)rnd();
    i64 a=(i64)(rnd()%(uint64_t)P),b=(i64)(rnd()%(uint64_t)P);
    for(int i=0;i<nE;i++){v[2*i]=1;w[2*i]=0;v[2*i+1]=0;w[2*i+1]=1;lg[2*i]=lg[2*i+1]=0;}
    for(i64 n=0;n<N;n++){
      double V=cst;
      for(int i=0;i<nt;i++)V+=am[i]*cos(tp*(double)md((i128)k1[i]*a+(i128)k2[i]*b)+ph[i]);
      for(int i=0;i<m;i++){double z=(e2[i]-V)*v[i]-w[i];w[i]=v[i];v[i]=z;}
      i64 na=md((i128)A[0]*a+(i128)A[1]*b),nb=md((i128)A[2]*a+(i128)A[3]*b);a=na;b=nb;
      if((n&15)==15||n==N-1)for(int i=0;i<m;i++){double r=sqrt(v[i]*v[i]+w[i]*w[i]);lg[i]+=log(r);v[i]/=r;w[i]/=r;}
    }
    for(int i=0;i<nE;i++){double L=lg[2*i]>lg[2*i+1]?lg[2*i]:lg[2*i+1];L/=N;S1[i]+=L;S2[i]+=L*L;}
  }
  for(int i=0;i<nE;i++){double mu=S1[i]/ns,va=S2[i]/ns-mu*mu;if(va<0)va=0;
    printf("%.12g %.10e %.4e\n",E[i],mu,ns>1?sqrt(va/(ns-1)):0.0);}
  return 0;
}
