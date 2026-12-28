#include <array>
#include <bitset>
#include <cstdlib>
#include <iostream>
#include <fstream>
#include <cassert>
using namespace std;
using B=bitset<169>;
int main(){
    B sees[169];
    for(int x=0;x<169;x++) for(int y=0;y<169;y++){
        int r=x/13-y/13,s=x%13-y%13;
        sees[x][y]=r==0||s==0||abs(r)==abs(s);
    }
    for(int k=7;k<=9;++k){
        ifstream f("../../claim/data/pivot-13-"+to_string(k)+".bin",ios::binary);
        assert(f);
        array<unsigned char,9> previous={},row={};
        long count=0;
        while(f.read((char*)row.data(),k)){
            assert(previous<row);
            B covered;
            for(int j=0;j<k;++j){
                int p=row[j];
                assert(p<169&&(!j||row[j-1]<p)&&!covered[p]);
                covered|=sees[p];
            }
            assert(covered.all());
            previous=row;count++;
        }
        assert(f.eof()&&!f.gcount());
        cout<<k<<" "<<count<<" geometry and strict order verified"<<endl;
    }
}
