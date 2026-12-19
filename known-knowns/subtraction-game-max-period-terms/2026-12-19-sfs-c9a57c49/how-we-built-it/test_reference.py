"""Pre-run calibration on Rui Yao's n=3 examples and a hand-checkable dense case."""
from reference import exact, compare
for moves, expected in [((3,),6), ((1,3),2), ((2,3),5), ((1,2,3),4), ((3,2),5), ((1,),2), (tuple(range(1,19)),19)]:
    result=exact(moves)
    assert result[1]==expected
    assert compare(moves, max(moves),expected)
    print(moves, result, "period accepted", expected)
for moves, n, expected in [((1,2,3),3,8), ((2,3),3,4), ((1,2),3,3), ((0,1),1,2), ((1,1),1,2)]:
    assert not compare(moves,n,expected)
    print("rejected",moves,n,expected)
print("calibration passed")
