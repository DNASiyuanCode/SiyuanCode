# This code is a simple clustering for the sequenced result (not used)
from leven import levenshtein
import Levenshtein
import editdistance
import numpy as np
from sklearn.cluster import dbscan, OPTICS
import time
import os
import sys
import random
import json

with open("tests/scratch/dna-sjtu-logo4_Oligo-Lixin_tru_R2.fastq", "r") as f:
    time1 = time.time()
    pass
    print("ok")
    a = f.read().split("\n")
    a = a[1::4]
    print(len(a))
    # a = a[:10000]
    strands = [s.split(" ")[-1] for s in a]
    # print(strands)

    def lev_metric(x, y):
        i, j = int(x[0]), int(y[0])     # extract indices
        return editdistance.eval(strands[i], strands[j])
        # return Levenshtein.distance(strands[i], strands[j])

    classes = []
    not_classes = []
    
    threshold = 40
    min_sample = 2
    
    for i in range(len(a)):
        if i % 100 == 0:
            print(i, len(classes), time.time()-time1)
            with open("tmp_cluster/cluster%08d.json"%(i,), "w") as f2:
                json.dump(classes, f2, indent=1)
        ss = i
        ok = False
        for j in range(len(classes)):
            sss = classes[j][random.randint(0, len(classes[j])-1)]
            if (editdistance.eval(a[ss],a[sss])<=threshold):
                classes[j].append(ss)
                ok = True
                break
            sss = classes[j][random.randint(0, len(classes[j])-1)]
            if (editdistance.eval(a[ss],a[sss])<=threshold):
                classes[j].append(ss)
                ok = True
                break
        if ok:
            continue
        for j in range(len(not_classes)):
            sss = not_classes[j][random.randint(0, len(not_classes[j])-1)]
            if (editdistance.eval(a[ss],a[sss])<=threshold):
                not_classes[j].append(ss)
                ok = True
                if len(not_classes[j])>=min_sample:
                    classes.append(not_classes[j])
                    not_classes.pop(j)
                break
            sss = not_classes[j][random.randint(0, len(not_classes[j])-1)]
            if (editdistance.eval(a[ss],a[sss])<=threshold):
                not_classes[j].append(ss)
                ok = True
                if len(not_classes[j])>=min_sample:
                    classes.append(not_classes[j])
                    not_classes.pop(j)
                break
        if ok:
            continue
        if len(not_classes)<=10000:
            not_classes.append([ss])
        else:
            random.shuffle(not_classes)
            not_classes = not_classes[::2]
    # print(classes)
    print(len(classes))
    with open("tmp_res.json","w") as f2:
        # classes = [str(i) for i in classes]
        json.dump(classes, f2,)
        
    # for i in classes:
    #     print(i)        
            
        
