/* i.i.d. potential lambda*cos(2 pi U): L divided by lambda^2/(4(4-E^2)). E=0 shows the Kappus-Wegner anomaly. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2]; static inline uint64_t nx(void){uint64_t a=s[0],b=s[1]; s[0]=b; a^=a<<23; s[1]=a^b^(a>>17)^(b>>26); return s[1]+b;}
int main(int c,char**v){ double lam=atof(v[1]),E=atof(v[2]); long N=atol(v[3]); s[0]=1234567+atoi(v[4]); s[1]=987654321ULL*(1+atoi(v[4])); for(int i=0;i<50;i++)nx();
  static double tab[65536]; for(int i=0;i<65536;i++) tab[i]=lam*cos(2*M_PI*(i+0.5)/65536);
  int B=20; double sum=0,sq=0; double p=1,q=0; for(int b=0;b<B;b++){ double g=0; for(long n=0;n<N/B;n+=16){ for(int k=0;k<16;k++){ double w=tab[nx()>>48]; double r=(E-w)*p-q; q=p; p=r; } double m=sqrt(p*p+q*q); g+=log(m); p/=m; q/=m; } g/=N/B; sum+=g; sq+=g*g; }
  double L=sum/B, se=sqrt((sq/B-L*L)/(B-1)); double Ls=lam*lam/(4*(4-E*E)); printf("iid lam=%.3f E=%.3f L/L_*=%.4f (%.4f)\n",lam,E,L/Ls,se/Ls); }
