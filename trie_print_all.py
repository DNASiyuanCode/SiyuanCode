import json
import numpy as np  # type: ignore

from teacoder.encodingpack import trie, unit, safe_hash_algo
from teacoder.encodingpack.erasure_code import ErasureCode, ECparam
from teacoder.encodingpack.reader import Read01toBigNum
from teacoder.encodingpack.writer import Write01fromBytes
from teacoder.encodingpack.timer import Timer
from teacoder.encodingpack import primer_trie as ptrie


invalid_strand_path = "data/invalid_with_primer.json"
with open(invalid_strand_path) as f:
    invalid = json.load(f)
    # print(self.invalid)

# Build a trie
t = ptrie.Trie(4, primer_l="", primer_r="")
for inv in invalid:
    t.add_strand(ptrie.Trie.list_to_strand(inv))
t.calculateFail()
t.calculatePress()
t.calculateInvalid()
t.calculateDp(20 + 2)

_len = 8
for i in range(0, 4):
    s = t.get_strand(i, _len)
    print(s, i)

for i in range(t.dp[(_len, t.root)]-4, t.dp[(_len, t.root)]):
    s = t.get_strand(i, _len)
    print(s, i)


for i in range(2**15-2, 2**15+2):
    s = t.get_strand(i, _len)
    print(s, i)
