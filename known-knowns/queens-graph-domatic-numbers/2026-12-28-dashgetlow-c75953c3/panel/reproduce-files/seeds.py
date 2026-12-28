from board import *
import ast
grid=load(claim/'candidates/quarter.txt')
classes=[{i for i,c in enumerate(sum(grid,[])) if c==label} for label in range(21)]
doc=ast.parse((claim/'standalone.py').read_text())
F,=[set(ast.literal_eval(stmt.value)) for stmt in doc.body if isinstance(stmt,ast.Assign) and getattr(stmt.targets[0],'id','')=='F']
bases,=[ast.literal_eval(stmt.iter) for stmt in doc.body if isinstance(stmt,ast.For) and getattr(stmt.target,'id','')=='t' and isinstance(stmt.iter,ast.List)]
def turn(team): return {13*(i%13)+(12-i//13) for i in team}
assert F==turn(F)==classes[0]
for j,base in enumerate(bases):
    team=set(base)
    for r in range(4):
        assert team==classes[1+j*4+r]
        team=turn(team)
assert len(bases)==5
print('standalone fixed set, all five bases and their rotations equal the candidate label by label')
