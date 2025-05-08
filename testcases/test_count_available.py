# This code is to count the number of available suitable strands.
import tests.test_new_biosys2
import numpy as np
import pandas as pd

ans = tests.test_new_biosys2.sub_count_available(
    primer_l="CTCGTAGACTGCGTACCA",
    primer_r="GACGATGAGTCCTGAGTA",
)
ans = np.array(ans, dtype=np.float64)
print(ans)

an1 = pd.DataFrame(ans[:,1], columns=["number of strands"], )
print(an1)
an1.to_csv("number of strands.csv",sep=",", index_label="length")