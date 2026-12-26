#ifdef __APPLE__
#include <pthread/qos.h>
#include <sys/resource.h>
#include <cstdio>
#include <cstdlib>
struct Low {
 Low(){int rc=pthread_set_qos_class_self_np(QOS_CLASS_BACKGROUND,0);
 fprintf(stderr,"background qos rc=%d\n",rc);if(rc)exit(10);}
 ~Low(){rusage r{};getrusage(RUSAGE_SELF,&r);fprintf(stderr,"rss bytes %ld\n",r.ru_maxrss);}
} low;
#endif
