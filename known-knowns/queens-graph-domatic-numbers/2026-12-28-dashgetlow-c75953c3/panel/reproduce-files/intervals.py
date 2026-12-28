from pathlib import Path
import subprocess as sp,time
claim=Path('../../claim')
for side in 'AB':
    log=Path('interval-'+side+'.log')
    cmd=[str(claim/'tools/drat-trim'),str(claim/f'proof/range/{side}22.cnf'),str(claim/f'proof/lift/{side}-full.drat')]
    print(time.ctime(),cmd,flush=True)
    with log.open('wb') as out:
        rc=sp.run(cmd,timeout=10800, stdout=out,stderr=sp.STDOUT).returncode
    print(time.ctime(),rc,log.read_bytes()[-300:],flush=True)
    assert rc==0 and b's VERIFIED' in log.read_bytes()
