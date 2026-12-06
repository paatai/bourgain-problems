/* NUMERICAL checks for CONSTRUCTOR.md (exact integer arithmetic):
 *  - r(M) = #{g in S_N : M-g in S_N} for all M (dense array), max_{M!=0} r(M) / N  (Lemma F4);
 *  - class sums: sum r, sum r^2 over D=det M in {0 (M!=0)}, {4}, other   (Prop. C3b);
 *  - (if third arg = 1) no three collinear points in {g : g, M-g in S_N} when D notin {0,4} (Prop. C3a).
 * S_N uses the strict Frobenius ball a^2+b^2+c^2+d^2 < N^2.
 * Usage: ./rcheck N [collinear_check]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int a,b,c,d; } Mat;
static long gcdl(long x,long y){ if(x<0)x=-x; if(y<0)y=-y; while(y){long t=x%y;x=y;y=t;} return x; }

static int cmp2(const void *x,const void *y){
  const long *p=x,*q=y; if(p[0]<q[0])return -1; if(p[0]>q[0])return 1; return 0; }

int main(int argc,char**argv){
  int N=atoi(argv[1]); int coll=(argc>2)?atoi(argv[2]):0;
  Mat *S=malloc(sizeof(Mat)*20*N*N+100); long n=0;
  for(int a=-N;a<=N;a++)for(int b=-N;b<=N;b++)for(int c=-N;c<=N;c++){
    long ab=(long)a*a+(long)b*b+(long)c*c; if(ab>=(long)N*N) continue;
    for(int d=-N;d<=N;d++){ if(ab+(long)d*d>=(long)N*N) continue; if((long)a*d-(long)b*c!=1) continue;
      S[n].a=a;S[n].b=b;S[n].c=c;S[n].d=d;n++; } }
  int R=2*N-1, W=2*R+1; size_t tot=(size_t)W*W*W*W;
  unsigned short *r=calloc(tot,sizeof(unsigned short));
#define IDX(p,q,s,u) ((((size_t)((p)+R)*W+(size_t)((q)+R))*W+(size_t)((s)+R))*W+(size_t)((u)+R))
  for(long i=0;i<n;i++)for(long j=0;j<n;j++){
    r[IDX(S[i].a+S[j].a,S[i].b+S[j].b,S[i].c+S[j].c,S[i].d+S[j].d)]++; }
  long maxr=0; int mp=0,mq=0,ms=0,mu=0;
  double s1[3]={0,0,0}, s2[3]={0,0,0}; double E=0;
  for(int p=-R;p<=R;p++)for(int q=-R;q<=R;q++)for(int s=-R;s<=R;s++)for(int u=-R;u<=R;u++){
    long v=r[IDX(p,q,s,u)]; if(!v) continue; E+=(double)v*v;
    if(p==0&&q==0&&s==0&&u==0) continue;
    long D=(long)p*u-(long)q*s; int cl=(D==0)?0:((D==4)?1:2);
    s1[cl]+=v; s2[cl]+=(double)v*v;
    if(v>maxr){maxr=v;mp=p;mq=q;ms=s;mu=u;}
  }
  printf("N=%d #S=%ld E=%.0f E/#S^2=%.4f  max_{M!=0} r=%ld (=%.3f N) at M=(%d,%d,%d,%d) det=%ld\n",
    N,n,E,E/((double)n*n),maxr,(double)maxr/N,mp,mq,ms,mu,(long)mp*mu-(long)mq*ms);
  printf("  D=0,M!=0: sum r=%.0f (/N^2 log^2 N=%.3f) sum r^2=%.0f (/N^3=%.3f)\n",s1[0],s1[0]/((double)N*N*__builtin_log(N)*__builtin_log(N)),s2[0],s2[0]/((double)N*N*N));
  printf("  D=4     : sum r=%.0f (/N^2 log^2 N=%.3f) sum r^2=%.0f (/N^3=%.3f)\n",s1[1],s1[1]/((double)N*N*__builtin_log(N)*__builtin_log(N)),s2[1],s2[1]/((double)N*N*N));
  printf("  other   : sum r=%.0f sum r^2=%.0f (/#S^2=%.3f)\n",s1[2],s2[2],s2[2]/((double)n*n));
  if(coll){
    /* list (M index, g index) for M with D notin {0,4}, r(M)>=3 */
    long cnt=0; for(long i=0;i<n;i++)for(long j=0;j<n;j++){
      int p=S[i].a+S[j].a,q=S[i].b+S[j].b,s=S[i].c+S[j].c,u=S[i].d+S[j].d; long D=(long)p*u-(long)q*s;
      if(D==0||D==4) continue; if(r[IDX(p,q,s,u)]>=3) cnt++; }
    long *L=malloc(sizeof(long)*2*(cnt+1)); long m=0;
    for(long i=0;i<n;i++)for(long j=0;j<n;j++){
      int p=S[i].a+S[j].a,q=S[i].b+S[j].b,s=S[i].c+S[j].c,u=S[i].d+S[j].d; long D=(long)p*u-(long)q*s;
      if(D==0||D==4) continue; if(r[IDX(p,q,s,u)]>=3){ L[2*m]=(long)IDX(p,q,s,u); L[2*m+1]=i; m++; } }
    qsort(L,m,2*sizeof(long),cmp2);
    long triples=0, collinear=0, groups=0;
    for(long st=0;st<m;){ long en=st; while(en<m && L[2*en]==L[2*st]) en++; groups++;
      for(long x=st;x<en;x++)for(long y=x+1;y<en;y++)for(long z=y+1;z<en;z++){
        Mat A=S[L[2*x+1]],B=S[L[2*y+1]],C=S[L[2*z+1]];
        long u1[4]={B.a-A.a,B.b-A.b,B.c-A.c,B.d-A.d}, u2[4]={C.a-A.a,C.b-A.b,C.c-A.c,C.d-A.d};
        int dep=1; for(int e=0;e<4&&dep;e++)for(int f=e+1;f<4;f++) if(u1[e]*u2[f]-u1[f]*u2[e]!=0){dep=0;break;}
        triples++; collinear+=dep; }
      st=en; }
    printf("  collinearity (D notin {0,4}, r>=3): groups=%ld triples=%ld collinear=%ld\n",groups,triples,collinear);
  }
  return 0;
}
