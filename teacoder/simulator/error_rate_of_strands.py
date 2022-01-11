from . import overall
import json


def error_rate_of_all_strands(strands_path="tests/scratch/dna.json"):
    f = open(strands_path, "r")
    strands = json.load(f)
    # print(strands)
    ans = []
    for strand in strands:
        ans.append(1 - overall.calculate_acc_list(strand)[0])
    return ans


def error_rate_of_all_strands_from_list(strands):
    # print(strands)
    ans = []
    for strand in strands:
        ans.append(1 - overall.calculate_acc_list(strand)[0])
    return ans
