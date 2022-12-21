import teacoder.encodingpack.primer_trie as ptrie
import teacoder.encodingpack.trie as trie
import time
import numpy as np
import math
t = ptrie.Trie(4, "","")
t.add_strand("AA")
t.add_strand("TT")
t.add_strand("CC")
t.add_strand("GG")

t.calculateFail()
t.calculatePress()
t.calculateInvalid()
t.calculateDp(2000+1)
# for i in range(1000):
#     r = t.get_strand(i,5)
#     rr = t.get_index(r)
#     print(time.time(),i, "",r,"",rr)
n = 2000
print(math.log(t.dp[(n,t.root)])/n/math.log(2))
# print(t.dp[(n,t.root)])