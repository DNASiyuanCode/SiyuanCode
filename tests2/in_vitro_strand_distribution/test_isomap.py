#This code is to draw the isomap of strand distribution
import sklearn
import random
import numpy as np
from sklearn.manifold import Isomap as mod
# from sklearn.manifold import MDS as mod
import json
import matplotlib.pyplot as plt

import editdistance

import pandas

s = 2
random.seed(s)
np.random.seed(s)

n_c = 5
emb = mod(n_components=n_c, metric="precomputed")


dna_json = "tests/scratch/sample7z/sample3.7z.json"
f = open(dna_json, "r")
data = json.load(f)
# print(data)
print(len(data))
# for st in data:
#     print("%4d %s"%(len(st), st))
random.shuffle(data)
n = 1000
dist_ = np.ones((n,n),dtype=np.float64)
for i in range(n):
    for j in range(i+1):
        dist_[i,j] = editdistance.eval(data[i],data[j])
        dist_[j,i] = dist_[i,j]
print(dist_)
x_transformed = emb.fit_transform(dist_)
print(x_transformed)
print(np.var(x_transformed,axis=0))
d = pandas.DataFrame(x_transformed,columns=["s1","s2","s3","s4","s5"])
d.to_csv("isomap1.csv")

plt.figure()
plt.scatter(x_transformed[:,0], x_transformed[:,1],color="red")
plt.scatter(x_transformed[:,0], x_transformed[:,2],color="green")
plt.scatter(x_transformed[:,0], x_transformed[:,3],color="blue")
plt.savefig("isomap1.png")
plt.figure()
plt.scatter(x_transformed[:,1], x_transformed[:,2],color="green")
plt.scatter(x_transformed[:,1], x_transformed[:,3],color="blue")
plt.savefig("isomap2.png")
plt.figure()
plt.scatter(x_transformed[:,2], x_transformed[:,3],color="blue")
plt.savefig("isomap3.png")
# editdistance.eval(strands[i], strands[j])
if False:
    x = np.random.randn(100,50)
    dist = x.reshape((-1,1,50))- x.reshape((1,-1,50))
    dist = np.sum(dist*dist,axis=2)
    print(dist)
    x_transformed = emb.fit_transform(x)
    dist2 = x_transformed.reshape((-1,1,n_c))- x_transformed.reshape((1,-1,n_c))
    dist2 = np.sum(dist2*dist2,axis=2)
    print(dist2)
    # print(x_transformed)
    