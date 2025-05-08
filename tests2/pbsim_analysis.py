# just for fun, not needed testcase
from leven import levenshtein
import json
import numpy as np

with open("tests/scratch/dna_sjtu_logo4.json", "r") as f:
    a = json.load(f)
    res = ""
    for i in range(len(a)):
        st = a[i]
        # print(st)
        with open("pbsim_res/sd_%04d.maf" % (i+1,), "r") as f1:
            b = f1.read().split("\n")
            c = []
            ll = 0
            for j in range(len(b)//4):
                st1 = b[j*4+1].split(" ")
                st2 = b[j*4+2].split(" ")
                # print(levenshtein(st1[-1], st2[-1]), st1[-1], st2[-1])
                
                tmp1 = levenshtein(st1[-1], st2[-1])
                c.append(tmp1)
                ll += len(st1)
            tmp2 = float(np.mean(np.array(c)))
            print(i, tmp2/ll)
            # exit(0)
        pass
