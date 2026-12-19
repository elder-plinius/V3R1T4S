    // Every emitted sign here is provisional. The support schedule is lifted in Python.
    using Key=pair<uint64_t,uint64_t>;
    W hashValues[Limit]={};
    mt19937_64 PR(651995);
    W multiplier[65];for(auto &a:multiplier)a=PR();
    for(int i=0;i<n;i++)for(int j=0;j<Sources;j++)if(xs[i][j]&1)hashValues[i]^=multiplier[j];
    vector<int> head(Bucket,-1);vector<Pair> vals;vals.reserve(n*n/2);
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
      W x=hashValues[i]^hashValues[j];assert(x);int b=hashkey(x);
      vals.push_back({i,j,1,head[b],x});head[b]=vals.size()-1;
    }
    auto supports=[&](int i,int j,int k,W x){
       for(int p=head[hashkey(x)];p>=0;p=vals[p].nxt){
         auto t=vals[p];if(t.j>=i||t.h!=x)continue;
         Edge e;e.push(t.i,1);e.push(t.j,1);e.push(i,1);if(j>=0)e.push(j,1);if(k>=0)e.push(k,1);
         bool eq=true;
         for(int d=0;d<Sources;d++){
           int s=0;for(int h=0;h<e.n;h++)s^=xs[e.v[h]][d];
           if(s&1){eq=false;break;}
         }
         if(eq)edges.push_back(e);
       }
    };
    for(int i=0;i<n;i++)supports(i,-1,-1,hashValues[i]);
    bounds[1]=edges.size();
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)supports(i,j,-1,hashValues[i]^hashValues[j]);
    bounds[2]=edges.size();
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)supports(i,j,k,hashValues[i]^hashValues[j]^hashValues[k]);
