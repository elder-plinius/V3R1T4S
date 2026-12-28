from direct import *
import shutil
Path('data').mkdir(exist_ok=True)
for k in range(7,10):
    src=claim/f'data/pivot-13-{k}.bin'
    shutil.copyfile(src, Path('data')/src.name)
command(['clang++','-O3','-std=c++17',claim/'attempts/cover/code/orbit.cpp','-o','orbit'])
command(['./orbit','4','131341','10000000','10000','regenerated.txt'],0,'orbit.log',300)
assert Path('regenerated.txt').read_bytes()==(claim/'candidates/quarter.txt').read_bytes()
print('Rebuilt from supplied catalogues. Exact bytes. Classes',check(load(Path('regenerated.txt'))))
command(['clang++','-O3','-std=c++17','verify-data.cpp','-o','verify-data'])
command(['./verify-data'],0,'verify-data.log')
command(['python3','-B','signcheck.py'],0,'signcheck.log')
