/* NUMERICAL check of Theorem C2 (cocompact analogue), exact integer arithmetic.
 * B = (-1,m)_Q with m in {3,7} (division algebras of discriminant 6 and 14, split at infinity),
 * O = Z<1,i,j,ij>, nrd(x) = x0^2 + x1^2 - m x2^2 - m x3^2,
 * iota(x) = [[x0+sqrt(m)x2, -x1+sqrt(m)x3],[x1+sqrt(m)x3, x0-sqrt(m)x2]],
 * |iota(x)|_F^2 = 2(x0^2+x1^2+m x2^2+m x3^2).
 * Gamma_N = {x in O : nrd x = 1, |iota(x)|_F < N}.  Prints #Gamma_N, E(Gamma_N), E/#^2.
 * Usage: ./qenergy N m
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int main(int argc,char**argv){
  int N=atoi(argv[1]); int m=atoi(argv[2]);
  long N2=(long)N*N; /* condition 2(x0^2+x1^2+m x2^2+m x3^2) < N^2 */
  int A=(int)ceil(N/sqrt(2.0))+1, Bq=(int)ceil(N/sqrt(2.0*m))+1;
  int (*P)[4]=malloc(sizeof(int[4])*(size_t)(40L*N*N+100)); long n=0;
  for(int x2=-Bq;x2<=Bq;x2++)for(int x3=-Bq;x3<=Bq;x3++){
    long t=1+(long)m*((long)x2*x2+(long)x3*x3); /* x0^2+x1^2 = t */
    if(2*(t+(long)m*((long)x2*x2+(long)x3*x3))>=N2) continue;
    for(int x0=-A;x0<=A;x0++){ long r2=t-(long)x0*x0; if(r2<0) continue; long x1=(long)floor(sqrt((double)r2)+0.5);
      for(long s=-1;s<=1;s+=2){ long y=s*x1; if(y*y!=r2) continue; if(x1==0 && s==1) continue;
        P[n][0]=x0;P[n][1]=(int)y;P[n][2]=x2;P[n][3]=x3;n++; } } }
  int R0=2*A, R2=2*Bq; size_t W0=2*R0+1, W2=2*R2+1; size_t tot=W0*W0*W2*W2;
  unsigned short *r=calloc(tot,sizeof(unsigned short)); if(!r){fprintf(stderr,"alloc fail\n");return 1;}
  for(long i=0;i<n;i++)for(long j=0;j<n;j++){
    size_t idx=(((size_t)(P[i][0]+P[j][0]+R0)*W0+(size_t)(P[i][1]+P[j][1]+R0))*W2+(size_t)(P[i][2]+P[j][2]+R2))*W2+(size_t)(P[i][3]+P[j][3]+R2);
    r[idx]++; }
  double E=0; long maxr=0; for(size_t k=0;k<tot;k++){ if(r[k]){ E+=(double)r[k]*r[k]; } }
  /* max over M != 0 */
  size_t zero=(((size_t)R0*W0+R0)*W2+R2)*W2+R2;
  for(size_t k=0;k<tot;k++) if(k!=zero && r[k]>maxr) maxr=r[k];
  printf("m=%d N=%d #Gamma_N=%ld #/N^2=%.4f E=%.0f E/#^2=%.4f max_{M!=0} r=%ld\n",m,N,n,(double)n/N2,E,E/((double)n*n),maxr);
  return 0;
}
