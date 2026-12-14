#include <stdio.h>
#include <stdlib.h>
#include <string.h>
/* online range-frequency judgment of a sequence of section levels; brute force over all sequences */
int T, K; double w;
double J(int *x, int t){ /* judge x[t] against context x[0..t] */
  int mn=x[0], mx=x[0]; for(int i=0;i<=t;i++){ if(x[i]<mn)mn=x[i]; if(x[i]>mx)mx=x[i]; }
  double R = (mx==mn)?0.5:(double)(x[t]-mn)/(mx-mn);
  double below=0, tie=0; for(int i=0;i<=t;i++){ if(x[i]<x[t])below++; else if(x[i]==x[t])tie++; }
  double F = (t==0)?0.5:(below+0.5*(tie-1))/t;  /* mid-rank among the others */
  return w*R+(1-w)*F;
}
double Jret(int *x, int t){ /* judge x[t] against the whole song */
  int mn=x[0], mx=x[0]; for(int i=0;i<T;i++){ if(x[i]<mn)mn=x[i]; if(x[i]>mx)mx=x[i]; }
  double R = (mx==mn)?0.5:(double)(x[t]-mn)/(mx-mn);
  double below=0, tie=0; for(int i=0;i<T;i++){ if(x[i]<x[t])below++; else if(x[i]==x[t])tie++; }
  double F = (below+0.5*(tie-1))/(T-1);
  return w*R+(1-w)*F;
}
int main(int argc,char**argv){
  T=atoi(argv[1]); K=atoi(argv[2]); w=atof(argv[3]); int obj=atoi(argv[4]); int x0=atoi(argv[5]);
  int x[16]; long N=1; for(int i=0;i<T;i++)N*=K;
  double best=-1; int bx[16]; int nbest=0;
  for(long n=0;n<N;n++){ long m=n; for(int i=0;i<T;i++){x[i]=m%K; m/=K;} if(x0>=0 && x[0]!=x0) continue;
    double v=0;
    if(obj==0){ for(int t=0;t<T;t++) v+=J(x,t); v/=T; }               /* mean of online judgments */
    else if(obj==1){ /* peak-end, retrospective (whole-song context) */
      int pk=0; for(int t=1;t<T;t++) if(Jret(x,t)>Jret(x,pk)) pk=t; v=0.5*(Jret(x,pk)+Jret(x,T-1)); }
    else { /* peak-end of online judgments */
      double pj=-1; for(int t=0;t<T;t++){double j=J(x,t); if(j>pj)pj=j;} v=0.5*(pj+J(x,T-1)); }
    if(v>best+1e-12){best=v; memcpy(bx,x,sizeof(x)); nbest=1;} else if(v>best-1e-12) nbest++;
  }
  printf("T %d K %d w %.2f obj %d: best %.4f (%d sequences tie) e.g.", T,K,w,obj,best,nbest);
  for(int i=0;i<T;i++)printf(" %d",bx[i]); printf("\n");
}
