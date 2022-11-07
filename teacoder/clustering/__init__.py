from leven import levenshtein       
import numpy as np
from sklearn.cluster import dbscan, OPTICS
import time


class clustering:


    def lev_metric(self, x, y):
        i, j = int(x[0]), int(y[0])     # extract indices
        return levenshtein(self.data[i], self.data[j])
    
    def __init__(self, length, num) -> None:
        self.length = length
        self.num = num
    
    def input_strands(self, dna:list) -> None:
        self.data = dna

    def get_center(self) -> list:
        # dna = self.dna
        X = np.arange(len(self.data)).reshape(-1, 1)
        
        d = dbscan(X, metric=self.lev_metric, eps=5, min_samples=2, algorithm='auto', n_jobs=16)
        # print(d)
        self.y = d
        return d
    
        
    def __call__(self):
        pass