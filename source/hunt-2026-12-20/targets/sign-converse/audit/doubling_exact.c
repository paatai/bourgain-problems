/* AUDIT (sign-converse, P028).  Exact check, straight from the definition, that an explicit set of 28 vectors of
   {-1,0,1}^8 is sign-shattered in T^8 (28 = 3.5 * 8 > 3 * 8).

   Construction ("doubling", independent of Theorem K): if E in Z^r is sign-shattered, so is
       D(E) = {(a,a) : a in E} u {(a,-a) : a in E} u {(e_i,0) : i <= r}  in Z^{2r},
   because theta1 + theta2 = p and theta1 - theta2 = q can be prescribed, and adding pi to the i-th coordinate of BOTH
   theta1 and theta2 changes p by 2 pi e_i, leaves q unchanged and flips sign sin(theta1_i).
   Here r = 4 and E = E4, the record's certified shattered 12-set (witness file certificates.json).

   What is checked, for each of the 2^28 = 268435456 sign patterns s on D(E4): the explicit point x (theta = pi x), with
   coordinates in 2^{-27} Z, satisfies  <f,x> not an integer and (-1)^{floor <f,x>} = s_f  for all 28 vectors f.
   All arithmetic is in 64-bit integers.  sign sin(pi q) = (-1)^{floor q} for q not an integer.

   Input (stdin): produced by doubling_exact.py (12 vectors of E4, then 4096 witnesses U, theta = pi U / 2^19).
   Build: gcc -O3 -fopenmp doubling_exact.c -o doubling_exact                                                     */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define R 4
#define NE 12
#define NF (2*NE+R)
#define ONE ((int64_t)1<<27)          /* the integer 1 in units of 2^-27 */

int main(void){
  static int E[NE][R]; static int64_t U[1<<NE][R]; static int F[NF][2*R];
  for(int j=0;j<NE;j++) for(int i=0;i<R;i++) if(scanf("%d",&E[j][i])!=1) return 1;
  for(int c=0;c<(1<<NE);c++) for(int i=0;i<R;i++){ long long t; if(scanf("%lld",&t)!=1) return 1; U[c][i]=t; }
  /* the 28 vectors, written out once and for all; the check below uses only F */
  memset(F,0,sizeof F);
  for(int j=0;j<NE;j++) for(int i=0;i<R;i++){ F[j][i]=E[j][i]; F[j][R+i]=E[j][i]; F[NE+j][i]=E[j][i]; F[NE+j][R+i]=-E[j][i]; }
  for(int i=0;i<R;i++) F[2*NE+i][i]=1;
  /* structural conditions: entries in {-1,0,1}, nonzero, pairwise distinct, no antipodal pair */
  for(int a=0;a<NF;a++){ int nz=0; for(int i=0;i<2*R;i++){ if(F[a][i]<-1||F[a][i]>1){puts("BAD ENTRY");return 2;} nz|=F[a][i]; }
    if(!nz){puts("ZERO VECTOR");return 2;}
    for(int b=0;b<a;b++){ int same=1,opp=1; for(int i=0;i<2*R;i++){ if(F[a][i]!=F[b][i]) same=0; if(F[a][i]!=-F[b][i]) opp=0; }
      if(same||opp){puts("REPEATED OR ANTIPODAL");return 2;} } }
  printf("the %d vectors of {-1,0,1}^%d:\n",NF,2*R);
  for(int a=0;a<NF;a++){ printf("  ("); for(int i=0;i<2*R;i++) printf("%d%s",F[a][i],i<2*R-1?",":")"); putchar(a%4==3?'\n':' '); }
  long long good=0,bad=0;
  #pragma omp parallel for reduction(+:good,bad) schedule(dynamic,16)
  for(int c1=0;c1<(1<<NE);c1++) for(int c2=0;c2<(1<<NE);c2++) for(int d=0;d<(1<<R);d++){
    /* target pattern: bit j of c1 = 1 <-> sign + on (a_j,a_j); c2 on (a_j,-a_j); d on (e_i,0) */
    int64_t x[2*R];
    for(int i=0;i<R;i++){
      /* p = U[c1]/2^19 + 2^-26, q = U[c2]/2^19;  x1 = (p+q)/2 + v, x2 = (p-q)/2 + v  in units of 2^-27 */
      int64_t s=(U[c1][i]+U[c2][i])*128+1, t=(U[c1][i]-U[c2][i])*128+1;
      int64_t fl=s>>27;                          /* floor((p_i+q_i)/2), arithmetic shift */
      int plus=((fl&1)==0);                      /* sign of sin(pi x1_i) before the flip */
      int want=(d>>i)&1;
      int64_t v=(plus!=want)?ONE:0;
      x[i]=s+v; x[R+i]=t+v;
    }
    int ok=1;
    for(int a=0;a<NF;a++){
      int64_t w=0; for(int i=0;i<2*R;i++) w+=F[a][i]*x[i];
      if((w&(ONE-1))==0){ok=0;break;}            /* integral value: sign undefined */
      int sgn=(((w>>27)&1)==0);                  /* 1 iff sin(pi w/2^27) > 0 */
      int want=(a<NE)?((c1>>a)&1):(a<2*NE)?((c2>>(a-NE))&1):((d>>(a-2*NE))&1);
      if(sgn!=want){ok=0;break;}
    }
    if(ok) good++; else bad++;
  }
  printf("patterns verified: %lld of 2^%d = %lld; failures: %lld\n",good,NF,1LL<<NF,bad);
  puts(bad==0&&good==(1LL<<NF)?"ALL PATTERNS REALIZED: the 28-element set is sign-shattered in T^8, so V(8) >= 28.":"FAILED");
  return bad?3:0;
}
