#!/usr/bin/perl
# cap1.pl SECONDS cmd...: run cmd as one child; after SECONDS send SIGTERM (then SIGKILL) to that single positive
# child PID only (RUN_PROMPT item J: no negative ids, no group kills). Exit 124 on timeout.
use strict; my $s = shift; my $pid = fork();
die "fork" unless defined $pid;
if ($pid == 0) { exec @ARGV or die "exec: $!"; }
die "bad pid" unless $pid =~ /^[1-9][0-9]*$/;
local $SIG{ALRM} = sub { kill 'TERM', $pid; sleep 10; kill 'KILL', $pid; print STDERR "cap1: time limit $s s reached\n"; exit 124 };
alarm $s; waitpid($pid, 0); my $rc = $? >> 8; alarm 0; exit $rc;
