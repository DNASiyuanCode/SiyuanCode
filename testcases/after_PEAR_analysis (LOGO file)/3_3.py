# This file is to find the center of the clusters.
import json
import numpy as np
import random
with open("./tmp_cluster3/cluster%08d.json" % (73300,), "r") as f:
    a = json.load(f)
    b = [i for i in a if len(i) >= 3]
    print(len(b))
    with open("./tests/scratch/dna-sjtu-logo4_Oligo-Lixin_tru_R_All.fastq.assembled.fastq", "r") as f1:
        c = f1.read().split("\n")
        c = c[1::4]
        d = [i for i in c if len(i)>=168 and len(i)<=172]
        # print(d[:10])
        ans = []
        for i in b[:]:
            # ss = []
            # ss = [{None: 1} for c in d[i[1]]]
            random.shuffle(i)
            ss = [{c: 1} for c in d[i[0]]]
            cnt = 0
            for j in i[1:1000]:
                cnt += 1
                sss = d[j]
                # print(d[i[1]])
                # print(d[j])
                dp = np.zeros((len(ss)+1, len(sss)+1),dtype=np.int64)
                dp[0] = np.arange(len(sss)+1, dtype=np.int64)
                dp[:, 0] = np.arange(len(ss)+1, dtype=np.int64)
                for i1 in range(1,len(ss)+1):
                    for i2 in range(1,len(sss)+1):
                        dp[i1,i2] = 100000
                        if (sss[i2-1] in ss[i1-1]):
                            dp[i1,i2] = min(dp[i1-1,i2-1], dp[i1,i2])
                        if (None in ss[i1-1]):
                            dp[i1,i2] = min(dp[i1-1,i2], dp[i1,i2])
                        dp[i1,i2] = min(dp[i1-1,i2]+1,dp[i1,i2-1]+1,dp[i1,i2],dp[i1-1,i2-1]+1)
                # print(dp[len(ss), len(sss)])
                i1 = len(ss)
                i2 = len(sss)
                # continue
                while (i1>0 or i2>0):
                    if i1>0 and i2>0 and sss[i2-1] in ss[i1-1] and dp[i1,i2] == dp[i1-1,i2-1]:
                        ss[i1-1][sss[i2-1]] += 1
                        i1 -= 1
                        i2 -= 1
                        continue
                    if i1>0 and i2>0 and dp[i1,i2] == dp[i1-1,i2-1]+1:
                        ss[i1-1][sss[i2-1]] = 1
                        i1 -= 1
                        i2 -= 1
                        continue                        
                    if (i1>0 and None in ss[i1-1] and dp[i1,i2]==dp[i1-1,i2]):
                        ss[i1-1][None] += 1
                        i1 -= 1
                    if (i1>0 and dp[i1,i2]==dp[i1-1,i2]+1):
                        ss[i1-1][None] = 1
                        i1 -= 1
                    if (i2>0 and dp[i1,i2]==dp[i1,i2-1]+1):
                        ss.insert(i1,{sss[i2-1]:1, None:cnt})
                        i2 -= 1
            # print(ss)
            s = ""
            for i4 in ss:
                # i4.pop(None)
                # if None in i4: i4[None] //=2
                v = max(i4.values())
                k = [j4 for j4 in i4 if i4[j4] == v]
                # print(k)
                if k[0] is not None:
                    s += k[0]
            print(len(s), s)
            ans.append(s)
        with open("tests/scratch/dna-sjtu-logo4_measure.json", "w") as f2:
            json.dump(ans, f2, indent=4)
        pass
