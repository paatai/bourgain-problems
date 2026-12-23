#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2]={88172645463325252ULL,1234567891234567ULL};
static inline uint64_t rnd(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
/* backward iteration x <- (x+w)/K, row vector r <- r A(x) ; several energies at once */
#define NE 41
int main(int argc,char**argv){
  int K=atoi(argv[1]); double c1=atof(argv[2]), c2=atof(argv[3]); double E0=atof(argv[4]), dE=atof(argv[5]); long N=atol(argv[6]);
  double E[NE],p[NE],q[NE],S[NE],S2[NE],blk[NE]; for(int i=0;i<NE;i++){E[i]=E0+dE*(i-NE/2);p[i]=1;q[i]=0.3;S[i]=0;S2[i]=0;blk[i]=0;}
  double x=0.123456789; long B=200000; long nb=0;
  for(long n=1;n<=N;n++){
    int w=rnd()%K; x=(x+w)/K;
    double f=c1*cos(2*M_PI*x)+c2*cos(2*M_PI*K*x);
    for(int i=0;i<NE;i++){double a=E[i]-f; double np=p[i]*a+q[i]; double nq=-p[i]; p[i]=np;q[i]=nq;}
    if(n%16==0) for(int i=0;i<NE;i++){double r=sqrt(p[i]*p[i]+q[i]*q[i]); blk[i]+=log(r); p[i]/=r;q[i]/=r;}
    if(n%B==0){nb++; for(int i=0;i<NE;i++){double v=blk[i]/B; S[i]+=v;S2[i]+=v*v;blk[i]=0;}}
  }
  for(int i=0;i<NE;i++){double m=S[i]/nb; double sd=sqrt((S2[i]/nb-m*m)/(nb-1)); printf("E=%.4f L=%.6f +- %.6f\n",E[i],m,sd);}
}
