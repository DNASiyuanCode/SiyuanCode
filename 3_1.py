# This file is to compare the PEAR-ed data with the target data.
import json
import editdistance


def inv(s):
    s = s[::-1]
    s = [{"A":"T", "C":"G", "G":"C", "T":"A"}[a] for a in s]
    # print("".join(s))
    return "".join(s)
    pass


with open("./tests/scratch/dna_sjtu_logo4.json", "r") as f:
    a = json.load(f)
    errs = []
    with open("./tests/scratch/dna-sjtu-logo4_Oligo-Lixin_tru_R_All.fastq.assembled.fastq") as f1:
        b = f1.read().split("\n")[1::4]
        # print(b[:10])

        # for i in a:
        #     min_dist = 170
        #     for j in b:
        #         min_dist = min(min_dist, editdistance.eval(i,j), editdistance.eval(inv(i),j))
        #     # errs.append(min_dist)
        #     if min_dist >= 1:
        #         errs.append(i)

        for i in a:
            # print(i, end = " ")
            if (i in b or inv(i) in b):
                # print("ok")
                pass
            else:
                # print("err")
                pass
                errs.append(i)
        min_dist_cnt = 0
        for i in errs:
            min_dist = 170
            for j in b:
                min_dist = min(min_dist, editdistance.eval(i,j), editdistance.eval(inv(i),j))
            print(min_dist)
            if min_dist > 2:
                min_dist_cnt += 1
        print(min_dist_cnt)

        print(len(errs))
        print(json.dumps(errs, indent=4))
            
    pass