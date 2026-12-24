// Complete a partial assignment by repeated streaming unit propagation over the hard clauses, then check.
// usage: prop <wcnf.xz> <partial file: lines "lit"> <out.sol> <maxpasses>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
using namespace std;
static char line[1<<20];
int main(int argc,char**argv){
  string inst=argv[1]; int maxp=atoi(argv[4]);
  vector<signed char> val(2000000,0); FILE*pf=fopen(argv[2],"r"); long l; long npart=0;
  while(fscanf(pf,"%ld",&l)==1){ val[labs(l)]= l>0?1:-1; npart++; } fclose(pf);
  long nv=0;
  for(int pass=1;pass<=maxp+1;pass++){
    bool check = (pass==maxp+1);
    string cmd="xz -dc "+inst; FILE*f=popen(cmd.c_str(),"r");
    long changed=0, unsat=0, undecided=0, nh=0, conflict=0; long long cost=0; vector<long> lits;
    while(fgets(line,sizeof line,f)){
      if(line[0]=='c'||line[0]=='\n') continue; char*p=line; bool hard=false; long long w=0;
      if(*p=='h'){hard=true;p++;} else w=strtoll(p,&p,10);
      lits.clear(); while(1){ long x=strtol(p,&p,10); if(!x) break; lits.push_back(x); if(labs(x)>nv) nv=labs(x);}
      bool sat=false; int nun=0; long last=0;
      for(long x:lits){ signed char v=val[labs(x)]; if(v==0){nun++; last=x;} else if((x>0)==(v>0)) {sat=true;break;} }
      if(!hard){ if(!sat) cost+=w; continue; }
      nh++;
      if(sat) continue;
      if(nun==0){ conflict++; continue; }
      if(nun==1 && !check){ val[labs(last)]= last>0?1:-1; changed++; continue; }
      undecided++;
    }
    pclose(f);
    long unassigned=0; for(long v=1;v<=nv;v++) if(!val[v]) unassigned++;
    printf("pass %d: hard %ld changed %ld conflicts %ld undecided_clauses %ld unassigned_vars %ld cost(softs falsified or unassigned) %lld\n",pass,nh,changed,conflict,undecided,unassigned,cost); fflush(stdout);
    if(check) break;
    if(changed==0){ // set unassigned to false and do one checking pass
      for(long v=1;v<=nv;v++) if(!val[v]) val[v]=-1;
      maxp=pass; }
  }
  FILE*o=fopen(argv[3],"w"); fprintf(o,"v"); for(long v=1;v<=nv;v++) fprintf(o," %ld", val[v]>0?v:-v); fprintf(o,"\n"); fclose(o);
}
