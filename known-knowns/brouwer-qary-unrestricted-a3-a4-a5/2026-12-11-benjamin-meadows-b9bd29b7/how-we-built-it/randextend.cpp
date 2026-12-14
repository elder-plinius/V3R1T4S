// Extend a ternary linear code by `steps` randomly chosen good-coset canonical reps.
// usage: randextend GEN d seed steps OUT
#include "gf3util.h"
struct LC{int n=0,k=0;vector<vector<int>>rows,H;vector<int>pivots,freecols;};
static bool readgen(const string&path,LC&C){ifstream in(path);string line;while(getline(in,line)){if(line.empty()||line[0]=='#')continue;vector<int>r;for(char ch:line)if(ch>='0'&&ch<='2')r.push_back(ch-'0');else break;if((int)r.size()>1){if(!C.n)C.n=r.size();C.rows.push_back(r);}}C.k=C.rows.size();return C.k;}
static bool analyze(LC&C){auto a=C.rows;int n=C.n,k=C.k,rank=0;vector<int>piv;for(int col=0;col<n&&rank<k;col++){int p=-1;for(int i=rank;i<k;i++)if(a[i][col]){p=i;break;}if(p<0)continue;swap(a[p],a[rank]);int inv=a[rank][col]==1?1:2;for(int j=0;j<n;j++)a[rank][j]=a[rank][j]*inv%3;for(int i=0;i<k;i++)if(i!=rank&&a[i][col]){int z=a[i][col];for(int j=0;j<n;j++){a[i][j]=(a[i][j]-z*a[rank][j])%3;if(a[i][j]<0)a[i][j]+=3;}}piv.push_back(col);rank++;}if(rank!=k)return 0;C.pivots=piv;vector<char>ip(n,0);for(int x:piv)ip[x]=1;C.freecols.clear();for(int j=0;j<n;j++)if(!ip[j])C.freecols.push_back(j);int m=n-k;C.H.assign(m,vector<int>(n,0));for(int fi=0;fi<m;fi++){int f=C.freecols[fi];C.H[fi][f]=1;for(int j=0;j<k;j++)C.H[fi][piv[j]]=(3-a[j][f])%3;}return 1;}
int main(int argc,char**argv){
 if(argc<6)return 2;string gp=argv[1];int d=atoi(argv[2]);uint64_t seed=strtoull(argv[3],0,10);int steps=atoi(argv[4]);string op=argv[5];
 LC C;if(!readgen(gp,C))return 2;int n=C.n;Rng rng(seed);vector<int>chosen;
 for(int st=0;st<steps;st++){
  if(!analyze(C))return 2;int m=n-C.k,Q=1<<(2*m);uint64_t EE=evenmask(m);vector<uint8_t>leader(Q,255);
  vector<uint32_t>cols(n);for(int j=0;j<n;j++){uint32_t x=0;for(int r=0;r<m;r++)x|=(uint32_t)C.H[r][j]<<(2*r);cols[j]=x;}
  vector<uint32_t>qv(1,0);leader[0]=0;size_t head=0;
  while(head<qv.size()){uint32_t x=qv[head++];int nd=leader[x]+1;for(uint32_t co:cols){uint32_t y=add3packed(x,co,EE),z=add3packed(y,co,EE);if(leader[y]==255){leader[y]=nd;qv.push_back(y);}if(leader[z]==255){leader[z]=nd;qv.push_back(z);}}}
  vector<uint32_t>cand;for(int x=1;x<Q;x++)if(leader[x]<255&&leader[x]>=d)cand.push_back(x);
  if(cand.empty()){fprintf(stderr,"no candidates step %d\n",st);return 1;}
  uint32_t syn=cand[rng.mod(cand.size())];chosen.push_back(syn);auto sd=unpackdigits(syn,m);vector<int>rep(n,0);for(int r=0;r<m;r++)rep[C.freecols[r]]=sd[r];C.rows.push_back(rep);C.k++;
 }
 FILE*f=fopen(op.c_str(),"w");fprintf(f,"# random extension of %s d%d seed%llu steps%d syndromes",(gp).c_str(),d,(unsigned long long)seed,steps);for(int x:chosen)fprintf(f," %u",x);fprintf(f,"\n# rebuild: randextend %s %d %llu %d %s\n",gp.c_str(),d,(unsigned long long)seed,steps,op.c_str());for(auto&r:C.rows){for(int z:r)fputc('0'+z,f);fputc('\n',f);}fclose(f);printf("wrote %s k%d chosen",op.c_str(),C.k);for(int x:chosen)printf(" %u",x);printf("\n");
}
