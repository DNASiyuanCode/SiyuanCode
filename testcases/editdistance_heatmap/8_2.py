# Heatmap of editdistance: It is to give the editdistance of each 2 strands, and the result is stored in a heatmap. 
# It is to analyze the YYC strands.
# 实现一个 heatmap 是每个的 editdistance
import json
import numpy as np
import editdistance
import random
if True:
    dna_filename = "tests/scratch/yyc/dna-fountain-input-files.tar.gz.yycdna"
    dna_file = open(dna_filename, "r")
    dna_strands = dna_file.read().split("\n")
    random.seed(0)
    np.random.seed(0)
    random.shuffle(dna_strands)
    dna_strands = dna_strands[0:2000]
    # print(dna_strands)
    mat = np.zeros((len(dna_strands), len(dna_strands)), dtype=np.int64)
    for i1 in range(len(dna_strands)):
        if i1 % 100 == 0:
            print(i1)
        for i2 in range(len(dna_strands)):
            mat[i1, i2] = editdistance.eval(dna_strands[i1], dna_strands[i2])
    np.savetxt("heapmap_of_editdistance_yyc.csv", mat, "%d", delimiter="\t")
if True:
    mat = np.loadtxt("heapmap_of_editdistance_yyc.csv", dtype=np.int64, delimiter="\t")
    print(mat)
    import seaborn as sns
    import matplotlib.pylab as plt
    plt.figure(dpi=1200)
    ax = sns.heatmap(mat, )
    plt.savefig("tmp_yyc.png")
    pass
