// pwalk: prize-collecting local search for a positive covered exchange.
// State A is an independent set of outside candidates.  Selecting candidate i removes all incumbent
// words blocking it; score(A)=|A|-|union of those blockers|.  A positive score is an exact improvement.
// Unlike gainwalk, episodes are seeded with q=5 anchors (mandatory for any improvement after the exact
// q<=4 proof), use an explicit candidate conflict graph, exact incremental marginal gains, and tabu search.
// usage: pwalk3 code canddump outfile --seed S --steps N --epsteps E --depth D --tenure T --noise P
#include "/inputs/src/cwlib64.hpp"
#include <sstream>

struct Cand{u64 x;int q;int id[5];};

int main(int argc,char**argv){
 init_binom();Cell C=make_cell(25,6,11);
 if(argc<4){fprintf(stderr,"usage: pwalk code canddump outfile --seed S --steps N --epsteps E --depth D --tenure T --noise P\n");return 2;}
 u64 seed=1;long long steps=1000000,epsteps=20000;int depth=12,tenure=12;double noise=0.02;long long refill=1000,anchorcap=0;
 for(int i=4;i+1<argc;i+=2){
   string a=argv[i];
   if(a=="--seed")seed=strtoull(argv[i+1],0,10);
   else if(a=="--steps")steps=atoll(argv[i+1]);
   else if(a=="--epsteps")epsteps=atoll(argv[i+1]);
   else if(a=="--depth")depth=atoi(argv[i+1]);
   else if(a=="--tenure")tenure=atoi(argv[i+1]);
   else if(a=="--noise")noise=atof(argv[i+1]);
   else if(a=="--refill")refill=atoll(argv[i+1]);
   else if(a=="--anchorcap")anchorcap=atoll(argv[i+1]);
   else{fprintf(stderr,"bad option %s\n",a.c_str());return 2;}
 }
 if((argc-4)%2){fprintf(stderr,"bad trailing options\n");return 2;}
 vector<u64> code;string er;if(!read_code(argv[1],C,code,er)||!check_code(C,code,er)){fprintf(stderr,"bad code\n");return 2;}
 sort(code.begin(),code.end());int M=code.size();
 ifstream cf(argv[2]);if(!cf){fprintf(stderr,"cannot open canddump\n");return 2;}
 vector<Cand> cs;string line;
 while(getline(cf,line)){
   if(line.empty()||line[0]=='#')continue;istringstream ss(line);string hx;int q;ss>>hx>>q;
   Cand c;c.x=strtoull(hx.c_str(),0,16);c.q=q;for(int z=0;z<q;z++)ss>>c.id[z];
   if(q>=1&&q<=5)cs.push_back(c);
 }
 int NC=cs.size();printf("M %d candidates %d\n",M,NC);fflush(stdout);
 // Hypergraph rows by shared 9-subsets, then explicit deduplicated adjacency.
 int NR=BIN[25][9];vector<vector<int>> rows(NR);
 for(int i=0;i<NC;i++)for_subsets(cs[i].x,9,[&](u64 s){rows[rank_word(s)].push_back(i);return true;});
 vector<vector<int>> adj(NC);long long rawpairs=0;
 for(auto&r:rows)if(r.size()>=2){
   for(int a=0;a+1<(int)r.size();a++)for(int b=a+1;b<(int)r.size();b++){
     adj[r[a]].push_back(r[b]);adj[r[b]].push_back(r[a]);rawpairs++;
   }
 }
 rows.clear();rows.shrink_to_fit();
 long long E=0,maxdeg=0;
 for(int i=0;i<NC;i++){sort(adj[i].begin(),adj[i].end());adj[i].erase(unique(adj[i].begin(),adj[i].end()),adj[i].end());E+=adj[i].size();maxdeg=max(maxdeg,(long long)adj[i].size());}
 E/=2;printf("graph E %lld mean %.1f maxdeg %lld rawpairs %lld\n",E,(double)E*2/NC,maxdeg,rawpairs);fflush(stdout);
 mt19937_64 rng(seed);
 vector<int> anchors;for(int i=0;i<NC;i++)if(cs[i].q==5)anchors.push_back(i);
 vector<vector<int>> inv(M);long long incid=0;
 for(int c=0;c<NC;c++)for(int z=0;z<cs[c].q;z++){inv[cs[c].id[z]].push_back(c);incid++;}
 printf("incidences %lld meanperblocker %.1f\n",incid,(double)incid/M);fflush(stdout);
 sort(anchors.begin(),anchors.end(),[&](int a,int b){
   long long wa=0,wb=0;for(int z=0;z<cs[a].q;z++)wa+=inv[cs[a].id[z]].size();for(int z=0;z<cs[b].q;z++)wb+=inv[cs[b].id[z]].size();
   return wa>wb;
 });
 if(anchorcap>0&&anchorcap<(long long)anchors.size())anchors.resize(anchorcap);
 long long awmin=0,awmax=0;for(int z=0;anchors.size()&&z<cs[anchors[0]].q;z++)awmax+=inv[cs[anchors[0]].id[z]].size();
 if(!anchors.empty())for(int z=0;z<cs[anchors.back()].q;z++)awmin+=inv[cs[anchors.back()].id[z]].size();
 printf("anchors usable %zu weightrange %lld..%lld\n",anchors.size(),awmin,awmax);fflush(stdout);
 vector<unsigned char> inA(NC,0);vector<unsigned short> selnb(NC,0),covercnt(M,0);
 vector<int> A,pos(NC,-1),tabu(NC,0),Uvec,Upos(M,-1),poolseen(NC,0);long long Ucount=0;int poolstamp=0;
 auto score=[&](){return (long long)A.size()-Ucount;};
 auto addcand=[&](int c){
   inA[c]=1;pos[c]=A.size();A.push_back(c);
   for(int v:adj[c])selnb[v]++;
   for(int z=0;z<cs[c].q;z++){int b=cs[c].id[z];if(covercnt[b]++==0){Ucount++;Upos[b]=Uvec.size();Uvec.push_back(b);}}
 };
 auto remcand=[&](int c){
   int p=pos[c],l=A.back();A[p]=l;pos[l]=p;A.pop_back();pos[c]=-1;inA[c]=0;
   for(int v:adj[c])selnb[v]--;
   for(int z=0;z<cs[c].q;z++){int b=cs[c].id[z];if(--covercnt[b]==0){Ucount--;int p=Upos[b],l=Uvec.back();Uvec[p]=l;Upos[l]=p;Uvec.pop_back();Upos[b]=-1;}}
 };
 auto clearstate=[&]{while(!A.empty())remcand(A.back());};
 auto newblockers=[&](int c){int n=0;for(int z=0;z<cs[c].q;z++)if(covercnt[cs[c].id[z]]==0)n++;return n;};
 auto uniqueblockers=[&](int c){int n=0;for(int z=0;z<cs[c].q;z++)if(covercnt[cs[c].id[z]]==1)n++;return n;};
 auto makeoutput=[&](const char*path){
   vector<char> rem(M,0);
   for(int b=0;b<M;b++)if(covercnt[b])rem[b]=1;
   vector<u64> out;for(int i=0;i<M;i++)if(!rem[i])out.push_back(code[i]);
   for(int c:A)out.push_back(cs[c].x);
   sort(out.begin(),out.end());string er2;
   if(!check_code(C,out,er2)){fprintf(stderr,"BUG invalid positive exchange: %s\n",er2.c_str());exit(5);}
   write_code(path,C,out,"pwalk positive exchange seed "+to_string(seed));
 };
 long long maxseen=-1000000,episodebest=-1000000;int episodes=0;long long lastreport=0;
 long long step=0,epstart=1;
 vector<int> lindex(NC,-1);long long bestmargin=-1000000,refines=0,adopts=0;
 auto support_refine=[&](long long rsteps){
   // Exact candidate window supported by the current blocker union.  Replacing A by a same-size or
   // larger independent set is nonworsening because the new blocker union is a subset of the old one.
   vector<int> sup;
   for(int b:Uvec)for(int c:inv[b]){
     bool ok=true;for(int z=0;z<cs[c].q;z++)if(!covercnt[cs[c].id[z]]){ok=false;break;}
     if(ok&&lindex[c]<0){lindex[c]=sup.size();sup.push_back(c);}
   }
   if(sup.empty())return;
   vector<pair<int,int>> edges;
   for(int c:sup){
     int lc=lindex[c];
     for(int v:adj[c])if(v>c&&lindex[v]>=0)edges.push_back({lc,lindex[v]});
   }
   Graph gr=graph_from_edges((int)sup.size(),edges);
   vector<int> start;
   for(int c:A)if(lindex[c]>=0)start.push_back(lindex[c]);
   vector<int> I=max_independent(gr,start,rng,rsteps);
   refines++;bestmargin=max(bestmargin,(long long)I.size()-Ucount);
   bool differs=I.size()!=A.size();
   if(!differs){
     vector<int> aa=A,bb=I;sort(aa.begin(),aa.end());sort(bb.begin(),bb.end());
     // compare global ids in solution order through local indices
     vector<int> ag,bg;for(int c:A)ag.push_back(c);for(int li:I)bg.push_back(sup[li]);
     sort(ag.begin(),ag.end());sort(bg.begin(),bg.end());differs=ag!=bg;
   }
   if(I.size()>=A.size()&&differs){
     clearstate();
     for(int li:I)addcand(sup[li]);adopts++;
   }
   for(int c:sup)lindex[c]=-1;
 };
 auto restart=[&](long long now){
   clearstate();episodes++;epstart=now;episodebest=-1000000;
   int a=anchors[rng()%anchors.size()];addcand(a);tabu[a]=now+2;episodebest=score();
 };
 restart(1);
 for(step=1;step<=steps;step++){
   long long sc=score();
   if(sc>0){
     printf("RESULT positive score %lld A %zu U %lld step %lld episodes %d\n",sc,A.size(),Ucount,step,episodes);fflush(stdout);
     makeoutput(argv[3]);return 0;
   }
   if(sc>maxseen)maxseen=sc;
   if(sc>episodebest)episodebest=sc;
   if(sc<-depth||step-epstart>=epsteps){if(refill>0)support_refine(1500);if(score()>0)continue;restart(step);continue;}
   if(refill>0&&step%refill==0)support_refine(800);
   // Scan additions overlapping the incumbent-blocker union (plus a few global samples) and all removals.
   // Disjoint additions are almost always dominated, while overlap is exactly what can reduce marginal cost.
   int bestd=-1000000,bestc=-1;long long ties=0;bool bestadd=true;
   long long cur=score();
   poolstamp++;vector<int> pool;
   for(int b:Uvec)for(int c:inv[b])if(!inA[c]&&poolseen[c]!=poolstamp){poolseen[c]=poolstamp;pool.push_back(c);}
   for(int z=0;z<16;z++){int c=rng()%NC;if(!inA[c]&&poolseen[c]!=poolstamp){poolseen[c]=poolstamp;pool.push_back(c);}}
   auto consider=[&](int c,int d,bool add){
     bool isTabu=tabu[c]>step;
     if(isTabu&&cur+d<=maxseen)return; // aspiration: improving the best score ever seen breaks tabu
     if(d>bestd){bestd=d;bestc=c;bestadd=add;ties=1;}
     else if(d==bestd){ties++;if(rng()%ties==0){bestc=c;bestadd=add;}}
   };
   for(int c:pool)if(!selnb[c])consider(c,1-newblockers(c),true);
   for(int c:A)consider(c,-1+uniqueblockers(c),false);
   if(bestc<0){restart(step);continue;}
   // Occasional noisy compatible addition, to diversify among equal plateaus without destroying the anchor structure.
   if(noise>0&&(rng()/(double)UINT64_MAX)<noise){
     int bc=-1,tn=0;
     for(int z=0;z<24;z++){
       int c=rng()%NC;
       if(!inA[c]&&!selnb[c]&&tabu[c]<=step){tn++;if(rng()%tn==0)bc=c;}
     }
     if(bc>=0){bestc=bc;bestadd=true;bestd=1-newblockers(bc);}
   }
   if(bestadd)addcand(bestc);else remcand(bestc);
   tabu[bestc]=step+tenure+(int)(rng()%max(1,tenure));
   if(step-lastreport>=10000){
     lastreport=step;printf("step %lld score %lld maxseen %lld A %zu U %lld move %s%d episodes %d bestmargin %lld refines %lld adopts %lld\n",step,score(),maxseen,A.size(),Ucount,bestadd?"+":"-",bestd,episodes,bestmargin,refines,adopts);fflush(stdout);
   }
 }
 printf("RESULT no positive maxseen %lld steps %lld episodes %d finalA %zu U %lld bestmargin %lld refines %lld adopts %lld\n",maxseen,steps,episodes,A.size(),Ucount,bestmargin,refines,adopts);
 return 0;
}
