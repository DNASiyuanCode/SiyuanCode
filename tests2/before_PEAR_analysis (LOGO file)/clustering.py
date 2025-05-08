# This code is an example of how to use dbscan and OPTICS in sklearn to cluster DNA strands.
from leven import levenshtein
import numpy as np
from sklearn.cluster import dbscan, OPTICS
import time

a = time.time()
# print(edit_distance("CAGTCAGACTCTCATTCATCAATGGCGGTACGTGTGTTGAGTGACGTGGCGCAGCCTGACTTCGGTGCGAAGTATAGACACACAGAGGAGGCCACGAGCACTACT","CAGTCAGATCTCATTCATCAATGGCGGTACGTGTGTTGAGTGACGTGGCGCAGCCTAACTCGGTGCGAAGTATAGACAACACGGAGGAGGCCACGAGCACTACT"))
print(levenshtein("CAGTCAGACTCTCATTCATCAATGGCGGTACGTGTGTTGAGTGACGTGGCGCAGCCTGACTTCGGTGCGAAGTATAGACACACAGAGGAGGCCACGAGCACTACT",
      "CAGTCAGATCTCATTCATCAATGGCGGTACGTGTGTTGAGTGACGTGGCGCAGCCTAACTCGGTGCGAAGTATAGACAACACGGAGGAGGCCACGAGCACTACT"))
print(time.time()-a)


data = ["ACCTCCTAGAAG", "ACCTCCTAGAAG",
        "ACCTACTAGAAGTT", "GAATATTAGGCCGA", "GAATATTAGGCCGA"]


def lev_metric(x, y):
    i, j = int(x[0]), int(y[0])     # extract indices
    return levenshtein(data[i], data[j])


X = np.arange(len(data)).reshape(-1, 1)
print(X)
d = dbscan(X, metric=lev_metric, eps=5,
           min_samples=2, algorithm='auto', n_jobs=16)
