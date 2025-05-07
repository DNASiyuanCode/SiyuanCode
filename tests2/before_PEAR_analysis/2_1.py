# This code is to analysis the property of sequenced results (not used)
# from leven import levenshtein
# import Levenshtein
import editdistance
import numpy as np
from sklearn.cluster import dbscan, OPTICS
import time
import os
import sys

with open("tests/scratch/dna-sjtu-logo4_Oligo-Lixin_tru_R2.fastq", "r") as f:
    pass
    print("ok")
    a = f.read().split("\n")
    a = a[1::4]
    print(len(a))
    a = a[:1000]
    strands = [s.split(" ")[-1] for s in a]
    # print(strands)

    def lev_metric(x, y):
        i, j = int(x[0]), int(y[0])     # extract indices
        return editdistance.eval(strands[i], strands[j])
        # return Levenshtein.distance(strands[i], strands[j])

    X = np.arange(len(strands)).reshape(-1, 1)
    d = dbscan(X, metric=lev_metric, eps=40,
            min_samples=2, algorithm='auto', n_jobs=16)
    print(d)
    print(d[1].max())
    print(np.where(d[1]==1))
    for i in range(int(d[1].max())+1):
        print(np.where(d[1]==i))
        pass
    # print(X)
