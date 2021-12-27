from . import Overall
import json
def error_rate_of_all_strands(strands_path = "tests/scratch/dna.json"):
    cer = Overall.calculate_error_rate
    f = open(strands_path,"r")
    strands = json.load(f)
    # print(strands)
    ans = []
    for strand in strands:
        ans.append(1-Overall.calculate_acc_list(strand)[0])
    return ans