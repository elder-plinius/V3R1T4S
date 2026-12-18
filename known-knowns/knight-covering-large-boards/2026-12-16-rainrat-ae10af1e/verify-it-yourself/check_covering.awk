BEGIN { FS="[ \t]+"; R=35; C=35; split("1,2 1,-2 -1,2 -1,-2 2,1 2,-1 -2,1 -2,-1", mv, " ") }
/^[ \t]*#/ || NF==0 { next }
{
  if (NF != 2 || $1 !~ /^-?[0-9]+$/ || $2 !~ /^-?[0-9]+$/) { bad++; next }
  r=$1+0; c=$2+0
  if (r<0 || r>=R || c<0 || c>=C) { oob++; next }
  n++; key=r SUBSEP c
  if (seen[key]++) dup++
  cov[key]=1
  for (i=1;i<=8;i++) {
    split(mv[i], d, ","); rr=r+d[1]; cc=c+d[2]
    if (rr>=0 && rr<R && cc>=0 && cc<C) cov[rr SUBSEP cc]=1
  }
}
END {
  cc=0
  for (r=0;r<R;r++) for (c=0;c<C;c++) if ((r SUBSEP c) in cov) cc++
  missing=R*C-cc
  print "awk_knights", n, "awk_distinct", n-dup, "awk_bad", bad+0, "awk_oob", oob+0, "awk_covered", cc, "awk_missing", missing
  if (n==181 && n-dup==181 && bad==0 && oob==0 && cc==1225) { print "AWK_RESULT PASS"; exit 0 }
  print "AWK_RESULT FAIL"; exit 1
}
