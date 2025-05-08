import teacoder.encodingpack.primer_trie as ptrie
import teacoder.encodingpack.trie as trie
import time
print(time.time())
t = ptrie.Trie(4, "ATA", "TAT")
t.add_strand("AAA")
t.add_strand("TTT")
t.add_strand("CCC")
t.add_strand("GGG")
t.add_strand("AATA")
t.add_strand("TATA")
t.add_strand("CATA")
t.add_strand("GATA")
t.add_strand("TATA")
t.add_strand("TATT")
t.add_strand("TATC")
t.add_strand("TATG")

t.calculateFail()
t.calculatePress()
t.calculateInvalid()
t.calculateDp(20)
for i in range(1000):
    r = t.get_strand(i, 3)
    rr = t.get_index(r)
    print(time.time(), i, "ATA", r, "TAT", rr)
