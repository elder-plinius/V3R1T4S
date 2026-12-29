// Strict decimal, space-separated, LF-terminated rows. Column triples in increasing order.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define Q 11
#define CODES (Q*Q*Q)
static unsigned char columns[192][3971];
static unsigned short prefix[3971];
int main(int argc,char **argv) {
    if(argc!=3) return 2;
    int ref=!strcmp(argv[1],"yuan");
    if(!ref && strcmp(argv[1],"claim")) return 2;
    int width=ref ? 192 : 146, n=ref ? 3971 : 3970;
    FILE *fp=fopen(argv[2],"rb");
    if(!fp) return 3;
    for(int r=0;r<n;r++) for(int i=0;i<width;i++){
        int a=fgetc(fp)-'0',d=fgetc(fp);
        if(a<0 || a>9) return 4;
        if(a==1 && d=='0'){a=10; d=fgetc(fp);}
        if(d!=(i==width-1?'\n':' ')) return 5;
        columns[i][r]=(unsigned char)a;
    }
    if(fgetc(fp)!=EOF || ferror(fp) || fclose(fp)) return 6;
    uint64_t hist[3972]={0}, reads=0, tests=0, hits=0;
    int low=n, high=0, first=0;
    for(int j=1;j<width-1;j++) for(int i=0;i<j;i++){
        for(int r=0;r<n;r++) prefix[r]=Q*(Q*columns[i][r]+columns[j][r]);
        for(int k=j+1;k<width;k++) {
            unsigned short freq[CODES]={0};
            for(int r=0;r<n;r++) ++freq[prefix[r]+columns[k][r]];
            reads+=n; tests++;
            for(int code=0;code<CODES;code++) {
                int h=freq[code]; ++hist[h];
                if(h==0 && !first++){
                    printf("missing columns %d %d %d tuple %d %d %d\n",i,j,k,code/Q/Q,code/Q%Q,code%Q);
                }
                if(h<low) low=h;
                if(h>high) high=h;
                hits+=h;
            }
        }
    }
    uint64_t total=0;
    for(int i=0;i<=high;i++) total+=hist[i];
    printf("shape=%dx%d triples=%llu rowsChecked=%llu demands=%llu min=%d max=%d missing=%llu exactlyOnce=%llu\n",n,width,
           (unsigned long long)tests,(unsigned long long)reads,(unsigned long long)total,low,high,(unsigned long long)hist[0],(unsigned long long)hist[1]);
    if(tests!=(uint64_t)width*(width-1)*(width-2)/6 || total!=tests*CODES || hits!=reads || reads!=tests*n) return 7;
    if(!ref && low) for(int m=1;m<=high;m++) if(hist[m]) printf("%d %llu\n",m,(unsigned long long)hist[m]);
    return low==0 ? 8:0;
}
