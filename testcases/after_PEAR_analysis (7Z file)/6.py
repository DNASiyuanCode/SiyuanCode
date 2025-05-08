# Preprocessing for 6_1 and 6_2
import teacoder
import json
import editdistance
import numpy as np

dna_filename = "tests/scratch/sample7z/sample3.7z.json"
dna_filename2 = "tests/scratch/samples37z.json"
f = open(dna_filename, "r")
f2 = open(dna_filename2, "r")
f3 = open("tmp_6_py1.txt", "w")
f4 = open("tmp_6_py2.txt", "w")

homo_error1 = teacoder.simulator.utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                    0, 0, .2, .5, .8, 1, 1, 1])
gc_error1 = teacoder.simulator.utils.get_error_function(
    [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1])
inv = teacoder.encodingpack.utils.inv
target = json.load(f2)
readfile = json.load(f)

get = 0

errs = []
# print(b[:10])
editdistances = []
for i in target:
    # print(len(i),i)
    min_dist = 170
    for j in readfile:
        min_dist = min(min_dist, editdistance.eval(i,j), editdistance.eval(inv(i),j))
    # errs.append(min_dist)
    print(min_dist)
    editdistances.append(min_dist)
    if min_dist >= 1:
        errs.append([i, min_dist])
        print(i)

json.dump(editdistances, f3, indent=4)
json.dump(errs, f4, indent=4)
f3.close()
f4.close()
