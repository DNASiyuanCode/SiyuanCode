# This file is to compare the new data with the origin strands
# Compare the error rates (in-silico vs in-vitro)
import teacoder
import json
import numpy as np
dna_filename = "tests/scratch/sample7z/sample3.7z.json"
dna_filename2 = "tests/scratch/samples37z.json"
f = open(dna_filename, "r")
f2 = open(dna_filename2, "r")

homo_error1 = teacoder.simulator.utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                    0, 0, .2, .5, .8, 1, 1, 1])
gc_error1 = teacoder.simulator.utils.get_error_function(
    [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1])
inv = teacoder.encodingpack.utils.inv
target = json.load(f2)
readfile = json.load(f)

get = 0

for s in target:
    if s in readfile or inv(s) in readfile:
        get += 1

print(get)
print(len(target))
print("%.6f" % (get / len(target)))
for i in range((len(target)-1)//100+1):
    n = min(len(target) - i*100, 100)
    redun = 42
    k = n - redun
    print(n, k, redun, end=" ")
    collected = 0
    group_acc = []
    for j in range(n):
        if target[i*100+j] in readfile or inv(target[i*100+j]) in readfile:
            collected += 1
        if collected == k:
            print(j+1, end=" ")
            jj = j+1
        group_acc.append(teacoder.simulator.overall.calculate_acc_list(
            target[i*100+j],
            homo_error=homo_error1,
            gc_error=gc_error1,
        )[0])
    # print(group_acc)
    print("%.9f %.9f %.9f %.9f" % (collected / n, jj/k -1, collected*jj/n/k, np.array(group_acc).mean()))
