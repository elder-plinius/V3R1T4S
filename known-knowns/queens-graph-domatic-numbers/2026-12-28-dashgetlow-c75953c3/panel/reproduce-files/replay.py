from direct import *
import filecmp
command(['clang++','-O3','-std=c++17','census.cpp','-o','census'])
command(['./census'],0,'census-nodes.log',600)
command(['python3','-B','census.py'],0,'census.log')
run()
for code in ['A','B','range']:Path('proof',code).mkdir(exist_ok=True,parents=True)
for k in ['21','22']:
    for script in ['A/generate','B/lines','A/shade','B/holes','range/A','range/B']:
        command(['python3','-B',claim/f'proof/{script}.py',k])
for script,w in [('A/phase','5'),('B/sign','20')]:
    command(['python3','-B',claim/f'proof/{script}.py',claim/'candidates/quarter.txt',w])
for file in sorted(Path('proof').glob('*/*')):
    if file.suffix in ['.cnf','.json']:
        assert filecmp.cmp(file,claim/file,shallow=False),file
        print('IDENTICAL',file)
print('DIRECT AND REPLAY PASS')
