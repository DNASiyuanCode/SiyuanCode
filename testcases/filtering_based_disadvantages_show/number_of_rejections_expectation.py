# This code counts the expected number of rejection and retry loop of filtering based methods.
import tests.test_new_biosys2
import numpy as np
import pandas as pd
# import teacoder
from teacoder.encodingpack.invalid_dna_file import \
    txt2json_with_gc_content_and_aaa,\
    txt2json_with_gc_content_and_aaa_with_primer

txt2json_with_gc_content_and_aaa_with_primer(
    window_size=5, bound_1=0.4, bound_2=0.6,
    jsonfile="data/invalid_with_primer.json", primerfile="data/primer.json", homo_len=4)
ans = tests.test_new_biosys2.sub_count_available(
    dna_length_bound=300,
    primer_l="CTCGTAGACTGCGTACCA",
    primer_r="GACGATGAGTCCTGAGTA",
)
ans = np.array(ans, dtype=np.float64)
# np.arange(ans.shape[0])
ans[:,1] = np.power(4., np.arange(ans.shape[0])) / ans[:,1]
print(ans)

an1 = pd.DataFrame(ans[:,1], columns=["number of retries"], )
print(an1)
an1.to_csv("number of retries GC40 HM4.csv",sep=",", index_label="length")