# Heatmap of editdistance: It is to give the editdistance of each 2 strands, and the result is stored in a heatmap.
# 实现一个 heatmap 是每个的 editdistance
import json
import numpy as np
import editdistance
if False:
    dna_filename = "tests/scratch/samples37z.json"
    dna_file = open(dna_filename, "r")
    dna_strands = json.load(dna_file)
    # print(dna_strands)
    mat = np.zeros((len(dna_strands), len(dna_strands)), dtype=np.int64)
    for i1 in range(len(dna_strands)):
        if i1 % 100 == 0:
            print(i1)
        for i2 in range(len(dna_strands)):
            mat[i1, i2] = editdistance.eval(dna_strands[i1], dna_strands[i2])
    np.savetxt("heapmap_of_editdistance.csv", mat, "%d", delimiter="\t")
if True:
    mat = np.loadtxt("heapmap_of_editdistance.csv", dtype=np.int64, delimiter="\t")
    print(mat)
    import seaborn as sns
    import matplotlib.pylab as plt
    plt.figure(dpi=1200)
    ax = sns.heatmap(mat, )
    plt.savefig("tmp.png")
    pass
