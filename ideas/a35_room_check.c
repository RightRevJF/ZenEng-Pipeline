#include <stdio.h>
#include <string.h>
/* listener: S states, q symbols, length L, start 0, accept set A. Language = accepted strings.
   good if every single change of an accepted string is rejected. Return max |language| over listeners. */
int S,q,L,clock_;
int delta[8][4][4]; /* [step][state][sym] */
int best=0;
int run(int *w){int s=0;for(int t=0;t<L;t++)s=delta[clock_?t:0][s][w[t]];return s;}
void eval(int acc){
  int w[8],n=1;for(int t=0;t<L;t++)n*=q; int cnt=0,ok=1;
  for(int i=0;i<n&&ok;i++){int x=i;for(int t=0;t<L;t++){w[t]=x%q;x/=q;}
    if(!((acc>>run(w))&1))continue; cnt++;
    for(int t=0;t<L&&ok;t++){int o=w[t];for(int y=0;y<q;y++){if(y==o)continue;w[t]=y;if((acc>>run(w))&1){ok=0;break;}}w[t]=o;}}
  if(ok&&cnt>best)best=cnt;}
void rec(int k,int K){ if(k==K){for(int acc=1;acc<(1<<S);acc++)eval(acc);return;}
  int step=k/(S*q),r=k%(S*q); for(int v=0;v<S;v++){delta[step][r/q][r%q]=v;rec(k+1,K);} }
int main(){
  S=2;q=4;L=4;clock_=0;best=0;rec(0,S*q);printf("q=4 S=2 L=4 clockless: %d\n",best);fflush(stdout);
  S=2;q=4;L=2;clock_=1;best=0;rec(0,S*q*L);printf("q=4 S=2 L=2 with clock: %d\n",best);fflush(stdout);
  S=2;q=2;L=4;clock_=0;best=0;rec(0,S*q);printf("q=2 S=2 L=4 clockless: %d\n",best);fflush(stdout);

}
