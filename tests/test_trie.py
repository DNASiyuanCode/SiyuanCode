import triencoder.encodingpack as ep
from triencoder.encodingpack.rotation_code import RotationCode

def test_trie():
    a = ep.trie.Trie(4)
    b = RotationCode(4)
    a.addString([0,0])
    a.addString([1,1])
    a.addString([2,2])
    a.addString([3,3])
    a.calculateFail()
    a.calculatePress()
    a.calculateDp(4)
    for i in range(0,4*3*3+2):
        print(
            a.getStr(i,3),
            b.encode(i,3),
            a.getIndex(a.getStr(i,3)),
            b.decode(b.encode(i,3)),
        )
    assert 0
