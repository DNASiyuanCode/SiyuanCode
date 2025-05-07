# This code is to count how many strands are not successfully sequenced.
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
    with open("./tests/scratch/dna-sjtu-logo4_measure.json", "r") as f1:
        # b = f1.read().split("\n")[1::4]
        b = json.load(f1)
        # print(b[:10])
        
        # for i in a:
        #     min_dist = 170
        #     for j in b:
        #         min_dist = min(min_dist, editdistance.eval(i,j), editdistance.eval(inv(i),j))
        #     # errs.append(min_dist)
        #     if min_dist >= 1:
        #         errs.append(i)
                
        cnt = 0
        for i in a:
            # print(i, end = " ")
            if (i in b or inv(i) in b):
                # print("ok")
                pass
            else:
                # print("err")
                pass
                errs.append((i, cnt))
            cnt += 1
        min_dist_cnt = 0
        for i, ic in errs:
            min_dist = 170
            for j in b:
                min_dist = min(min_dist, editdistance.eval(i,j), editdistance.eval(inv(i),j))
            # print(min_dist)
            if min_dist > 2:
                min_dist_cnt += 1
                print(i,ic, min_dist)
        print(min_dist_cnt)
        print(len(errs))
        # print(json.dumps(errs, indent=4))
        
    pass