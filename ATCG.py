"""[summary]
"""
import encodingpack as ep
def test():
    """[summary]
    """
    a = ep.trie.Trie(4)
    b = ep.rotationCode.rotationCode(4)
    a.addString([0,0])
    a.addString([1,1])
    a.addString([2,2])
    a.addString([3,3])
    a.calculateFail()
    a.calculatePress()
    a.calculateDp(10000)

    
    ss = (open("./compressionpack/encoded.txt","r").read())
    s = str(int(ss))
    c = ep.rotationCode.BinaryUnit(2)
    small_index = 1
    while (s is not ""):
        mylen = len(s[:1000])
        i = int(s[:1000])
        print("source:",s[:1000])
        i = [int(ii) for ii in str(i)]
        j = c.decode(i)
        print("number:",j)
        encoded =  a.getStr(j,632)
        smalli = b.encode(small_index,10)
        print("encoded:",smalli+encoded)
        print("index(encoded):",smalli)
        print("index(decoded):",b.decode(smalli))
        decoded = a.getIndex(encoded)
        output = 0
        print("decoded number:",decoded)
        k = c.encode(decoded, mylen)
        # print(mylen)
        print("decoded info:",("".join([str(kk) for kk in k])))
        # print(a.getIndex(j,1000))
        small_index += 1
        s = s[1000:]

if __name__=="__main__":
    """[summary]
    """
    test()
    #000010011000111100011001011011000110100