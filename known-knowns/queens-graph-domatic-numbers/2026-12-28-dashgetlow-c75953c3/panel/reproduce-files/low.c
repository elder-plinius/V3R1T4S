#include <spawn.h>
#include <sys/wait.h>
#include <sys/qos.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
extern char **environ;
extern int posix_spawnattr_set_qos_class_np(posix_spawnattr_t *, qos_class_t, int);
int main(int argc, char **argv) {
    if(argc<2) return 127;
    posix_spawnattr_t a;
    if(posix_spawnattr_init(&a)||posix_spawnattr_set_qos_class_np(&a,QOS_CLASS_BACKGROUND,0))return 126;
    short flags=POSIX_SPAWN_SETEXEC;
    if(posix_spawnattr_setflags(&a,flags))return 125;
    pid_t pid;
    int e=posix_spawnp(&pid,argv[1],NULL,&a,argv+1,environ);
    fprintf(stderr,"spawn error %d\n",e);
    return 124;
}
