#define NO_SWEEP_MAIN
#define DYNAMIC_SOURCES
#define BINARY_ONLY
#include "sweep.cpp"
int main(int argc,char**argv){
 for(int i=3;i<argc;i++){
    Sources=string(argv[i]).find("reverse")!=string::npos?65:42;
    Sweep s(argv[i],stoull(argv[1]));
    s.start();s.local(1);s.local(2);s.walk(atoi(argv[2]),0);
    cout<<"result "<<argv[i]<<" min "<<s.minbound<<" schedule "<<s.best<<" effective V "<<s.best-(Sources-42)<<" picked "<<s.show(s.champion)<<endl;
 }
}
