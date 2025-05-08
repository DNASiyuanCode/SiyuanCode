# This code is to give statistic on gc content.
# You can comment some parts to run it in the case of [Siyuan Code / YYC / Fountain]
# Make sure you know the meaning before running the code here

import json
import numpy as np

# file_name = "tests/scratch/dna_sjtu_logo4.json"
# file_name = "tests/scratch/dna.json"


# if True:
#     f = open("tests/scratch/yyc/dna-fountain-input-files.tar.gz.yycdna")
#     strands = f.read().split("\n")


# with open(file_name, "r") as f:
#     strands = json.load(f)

if True:
    f = open("tests/scratch/fountain/dna-fountain-input-files.tar.gz.dna")
    strands = f.read().split("\n")
    # print(l[-1])
    strands = strands[1::2]

    ans = []
    for strand in strands:
        strand = str(strand)
        gc_count = strand.count("C")+strand.count("G")
        length = len(strand)
        ans.append(gc_count/length)
    ans.sort()
    # print(ans)
    length = len(ans)
    print(ans[int(length*.005)], ans[int(length*.995)])
    # print(length, length*0.005)
    nn = 100
    cnt = [0]*nn
    for gc_rate in ans:
        cnt[int(gc_rate * nn)] += 1
    cnt = np.array(cnt)
    cnt = cnt / np.sum(cnt)*nn
    # print(cnt)
    # np.savetxt("tests/scratch/dna_sjtu_logo4_gc_content.csv", cnt)
    # np.savetxt("tests/scratch/dna_gc_content.csv", cnt)
    # np.savetxt("tests/scratch/dna_yyc_gc_content.csv", cnt)
    np.savetxt("tests/scratch/dna_fountain_gc_content.csv", cnt)
