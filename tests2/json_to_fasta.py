# json file -> fasta file (before synthesis)
import json
with open("tests/scratch/samples37z.json","r") as f1:
    ans = ""
    strand_list = json.load(f1)
    i = 0
    for strand in strand_list:
        ans += ">seq%05d\n"%(i,) + strand + "\n"
        i += 1
    with open("tests/scratch/samples.7z.fasta","w") as f2:
        f2.write(ans)
