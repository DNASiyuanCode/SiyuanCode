# Statistics for strand error (strand count vs edit distance)
import teacoder
import json
import editdistance
import numpy as np

dna_filename = "tests/scratch/sample7z/sample3.7z.json"
dna_filename2 = "tests/scratch/samples37z.json"
f = open(dna_filename, "r")
f2 = open(dna_filename2, "r")
f3 = open("tmp_6_py1.txt", "r")
f4 = open("tmp_6_py2.txt", "r")

dist_ = json.load(f3)
for i in range(62):
    print(len([ss for ss in dist_ if ss == i]))
# print(max(dist_))