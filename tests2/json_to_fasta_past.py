import json
with open("tests/scratch/dna_sjtu_logo4.json", "r") as f:
    a = json.load(f)
    res = ""
    for st in a:
        res = res + ">sample\n"
        res = res + st + "\n"
    with open("tests/scratch/dna_sjtu_logo4.fasta", "w") as f1:
        f1.write(res)
