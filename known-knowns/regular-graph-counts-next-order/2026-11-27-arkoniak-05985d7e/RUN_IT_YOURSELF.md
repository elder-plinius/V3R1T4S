# Run it yourself

From this folder, in a fresh shell (Python 3, gcc):

    sh verify-it-yourself/run_checks.sh

Expected output: five lines (1) to (5), each ending True or with an empty mismatch list [], then `PASS` (verify-it-yourself/RECEIPTS.md has the real output).

Rebuild the object: method D over every cycle type of N=26 (two lanes), then the sum against method A:

    mkdir SCRATCH && cp how-we-built-it/methodD/* how-we-built-it/methodA/engine.py how-we-built-it/methodA/A_terms_d7.txt SCRATCH/ && cd SCRATCH
    gcc -O2 -DNL=2 -o svdphist svdphist.c && gcc -O2 -o svdphist_n10 svdphist.c && gcc -O2 -o svdp svdp.c && gcc -O2 -DNL=2 -o svdp_n2 svdp.c
    python3 -I runDd.py --d 7 --N 26 --tcap 2400 --clearmb 630 --symL 1 --noA --vdp --cvdp --out Dd7_N26_lane0.txt --lane 0 --lanes 2
    python3 -I runDd.py --d 7 --N 26 --tcap 2400 --clearmb 630 --symL 1 --noA --vdp --cvdp --out Dd7_N26_lane1.txt --lane 1 --lanes 2
    python3 -I crtfill.py 7 26 . 2600
    python3 -I dsumcheck.py 26 A_terms_d7.txt Dd7_N26_lane0.txt Dd7_N26_lane1.txt

dsumcheck must print `N=26 types=2436 U_D=48422701495843457540123234150878434335 U_A=48422701495843457540123234150878434335 AGREE` (a few hours on 2 cores). Method A: `gcc -O2 -o cubic cubic.c && python3 -I driver.py --bin ./cubic --deg 7 --nmax 26 --nprimes 8 --pivot max --dumpU`.
