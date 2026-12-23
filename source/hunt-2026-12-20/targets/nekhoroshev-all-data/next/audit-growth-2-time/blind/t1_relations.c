/* Audit of BLIND-GROWTH-TIME.md, Lemma F: the two algebraic facts behind it, for ALL J.
   SYM = {+-n_j, +-p_{ji}}, p_{ji} from (3.1), elements of KK = Q(n_0..n_J, be_0.., sl_0..).
   (3.3) [quoted there from another text]: x1+x2+x3-y1-y2 = S, x1^2+x2^2+x3^2-y1^2-y2^2 = S^2 identically => S is a symbol, relation trivial or chain.
   Claim E: DD(x1,x2,x3;y) = 2(x1^2+x2^2+x3^2-y^2)-(x1+x2+x3-y)^2 is a square in KK  => (x1,x2,x3;y) trivial or chain.
   Reduction to small J: a tuple with symbols from g groups and e further indices n involves at most 2g+e of the variables n; if we renumber these variables
   by consecutive integers, we get a tuple of a chain with 2g+e-1 links.  For five symbols 2g+e<=10 (J=9), for four symbols 2g+e<=8 (J=7).
   (3.3) is tested at a random point modulo p=2^61-1 (an identity that fails is missed with probability <= 4/2^61 per tuple);
   Claim E with quadratic residues at random points modulo 80 different primes (a non-square survives with probability about 2^-80).         */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128; typedef uint64_t u64; typedef int64_t i64;
static const u64 P61 = (((u64)1)<<61)-1;
static u64 sd = 88172645463325252ULL; static u64 rnd(void){ sd ^= sd<<13; sd ^= sd>>7; sd ^= sd<<17; return sd*2685821657736338717ULL; }
static u64 mul(u64 a, u64 b, u64 p){ return (u64)((u128)a*b%p); } static u64 add(u64 a, u64 b, u64 p){ u64 c=a+b; return c>=p?c-p:c; } static u64 sub(u64 a, u64 b, u64 p){ return a>=b?a-b:a+p-b; }
/* index of symbols: 2*k (sign +), 2*k+1 (sign -); k = j for n_j, k = J+1+4j+(i-1) for p_{ji} */
static int J, nk, ns;
static void point(u64 p, u64 *v){                     /* v[0..ns-1] values of the symbols at a random point mod p */
  u64 n[64], h = (p+1)/2; for(int j=0;j<=J;j++) n[j]=rnd()%p;
  for(int j=0;j<=J;j++){ v[2*j]=n[j]; }
  for(int j=0;j<J;j++){ u64 be=rnd()%p, sl=rnd()%p, k=sub(n[j+1],n[j],p), s=add(n[j],n[j+1],p); u64 t=add(s,mul(add(k,be,p),sl,p),p), q[4];
    q[0]=add(n[j+1],mul(mul(be,add(sl,1,p),p),h,p),p); q[1]=mul(sub(t,be,p),h,p); q[2]=add(n[j],mul(mul(be,sub(sl,1,p),p),h,p),p); q[3]=mul(add(t,be,p),h,p);
    for(int i=0;i<4;i++) v[2*(J+1+4*j+i)]=q[i]; }
  for(int k=0;k<nk;k++) v[2*k+1]=sub(0,v[2*k],p); }
static int cmp(const void*a,const void*b){ return *(int*)a-*(int*)b; }
static int same3(const int*a,const int*b){ int x[3]={a[0],a[1],a[2]},y[3]={b[0],b[1],b[2]}; qsort(x,3,4,cmp); qsort(y,3,4,cmp); return x[0]==y[0]&&x[1]==y[1]&&x[2]==y[2]; }
static void side(int j,int tau,int w,int*o){ int s=tau; if(w==0){ o[0]=2*j+s; o[1]=2*(J+1+4*j)+s; o[2]=2*(J+1+4*j+1)+s; } else { o[0]=2*(j+1)+s; o[1]=2*(J+1+4*j+2)+s; o[2]=2*(J+1+4*j+3)+s; } }
static int chain3(const int*x,const int*y){ int a[3],b[3]; for(int j=0;j<J;j++) for(int t=0;t<2;t++) for(int w=0;w<2;w++){ side(j,t,w,a); side(j,t,1-w,b); if(same3(x,a)&&same3(y,b)) return 1; } return 0; }
static int chain4(const int*x,int y){ int a[3],b[3]; for(int j=0;j<J;j++) for(int t=0;t<2;t++) for(int w=0;w<2;w++){ side(j,t,w,a); side(j,t,1-w,b); if(same3(x,a)&&(y==b[0]||y==b[1]||y==b[2])) return 1; } return 0; }
static u64 pw(u64 a,u64 e,u64 p){ u64 r=1; while(e){ if(e&1) r=mul(r,a,p); a=mul(a,a,p); e>>=1; } return r; }
int main(void){
  J=9; nk=5*J+1; ns=2*nk; static u64 v[512], sq[512]; point(P61,v); for(int i=0;i<ns;i++) sq[i]=mul(v[i],v[i],P61);
  long coin=0; for(int i=0;i<ns;i++){ if(v[i]==0) coin++; for(int k=0;k<i;k++) if(v[i]==v[k]) coin++; }
  printf("(3.2) J=%d: coincidences among the %d symbols: %ld\n",J,ns,coin);
  long tot=0,zero=0,triv=0,ch=0,bad=0;
  for(int a=0;a<ns;a++) for(int b=a;b<ns;b++) for(int c=b;c<ns;c++){ u64 s=add(add(v[a],v[b],P61),v[c],P61), q=add(add(sq[a],sq[b],P61),sq[c],P61);
    for(int d=0;d<ns;d++) for(int e=d;e<ns;e++){ u64 S=sub(sub(s,v[d],P61),v[e],P61), Q=sub(sub(q,sq[d],P61),sq[e],P61); tot++;
      if(mul(S,S,P61)==Q){ zero++; int y3=-1; for(int i=0;i<ns;i++) if(v[i]==S) y3=i; int x[3]={a,b,c}, y[3]={d,e,y3}; if(y3<0) bad++; else if(same3(x,y)) triv++; else if(chain3(x,y)) ch++; else bad++; } } }
  printf("(3.3) J=%d: %ld five-tuples, F=0 for %ld: trivial %ld, chain %ld (12J=%d), other %ld\n",J,tot,zero,triv,ch,12*J,bad);
  J=7; nk=5*J+1; ns=2*nk; enum{NP=80}; static u64 pr[NP], w[NP][512]; static unsigned char *qr[NP]; int np=0; for(u64 p=30011;np<NP;p+=2){ int ok=1; for(u64 q=3;q*q<=p;q+=2) if(p%q==0){ok=0;break;} if(ok){ pr[np]=p; qr[np]=calloc(p,1); for(u64 r=0;r<p;r++) qr[np][r*r%p]=1; point(p,w[np]); np++; } }
  long t4=0, sqr=0, tr4=0, c4=0, b4=0, maxdepth=0;
  for(int a=0;a<ns;a++) for(int b=a;b<ns;b++) for(int c=b;c<ns;c++) for(int y=0;y<ns;y++){ t4++; int ok=1; long k; for(k=0;k<NP;k++){ u64 p=pr[k], *z=w[k]; u64 s=(z[a]+z[b]+z[c]+p-z[y])%p, q=(z[a]*z[a]+z[b]*z[b]+z[c]*z[c]+(p-z[y])*z[y])%p; u64 D=(2*q+p*p-s*s)%p; if(!qr[k][D]){ ok=0; break; } }
    int x[3]={a,b,c}; int isT=(y==a||y==b||y==c), isC=chain4(x,y); if(ok){ sqr++; if(isT) tr4++; else if(isC) c4++; else b4++; } else { if(k>maxdepth) maxdepth=k; if(isT||isC) printf("ERROR: trivial/chain tuple is no square\n"); } }
  printf("Claim E, J=%d: %ld four-tuples, DD is a square in KK for %ld: trivial %ld, chain %ld (12J=%d), other %ld; largest number of primes needed for a non-square: %ld of %d\n",J,t4,sqr,tr4,c4,12*J,b4,maxdepth+1,NP);
  return 0; }
