"""[summary]
"""
import json
from typing import List
import encodingpack as ep
def ListtoStr(l):
    if l is None:
        return None
    ans = ""
    for i in l:
        if i == 0:
            ans += "A"
        if i == 1:
            ans += "T"
        if i == 2:
            ans += "C"
        if i == 3:
            ans += "G"
    return ans
def test():
    """[summary]
    """
    a = ep.trie.Trie(4)
    b = ep.rotationCode.rotationCode(4)

    f = open("data/invalid.json","r")
    l = json.load(f)
    for i in l:
        a.addString(i)
        print(ListtoStr(i))
    for i1 in range(4):
        for i2 in range(4):
            for i3 in range(4):
                for i4 in range(4):
                    for i5 in range(4):
                        for i6 in range(4):
                            for i7 in range(4):
                                for i8 in range(4):
                                    aa = [i1,i2,i3,i4,i5,i6,i7,i8]
                                    bb = [i1//2,i2//2,i3//2,i4//2,i5//2,i6//2,i7//2,i8//2]
                                    if (bb.count(0)>8*.6 or bb.count(1)>8*.6):
                                        # print(ListtoStr(aa))
                                        a.addString(aa)
    for i1 in range(4):
        aa = [i1,i1,i1]
        print(ListtoStr(aa))
        a.addString(aa)
    # a.addOK()
    a.calculateFail()
    a.calculateInvalid()
    a.calculatePress()
    a.calculateDp(9)
    for i in range(0,4**8+2):
        print(
            i-1,
            ListtoStr(a.getStr(i,8)),
            # b.encode(i,3),
            # a.getIndex(a.getStr(i,8)),
            # b.decode(b.encode(i,3)),
        )
if __name__=="__main__":
    """[summary]
    """
    test()