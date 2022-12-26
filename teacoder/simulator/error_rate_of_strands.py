from teacoder.simulator import homo
from . import overall
import json
from . import utils, homo, gcct


def error_rate_of_all_strands(
    strands_path="tests/scratch/dna.json",
    homo_error=homo.default_error_function,
    gc_error=gcct.default_error_function,
):
    """_summary_

    Args:
        strands_path (str, optional): _description_. Defaults to "tests/scratch/dna.json".
        homo_error (_type_, optional): _description_. Defaults to homo.default_error_function.
        gc_error (_type_, optional): _description_. Defaults to gcct.default_error_function.

    Returns:
        _type_: _description_
    """

    f = open(strands_path, "r")
    strands = json.load(f)

    # print(strands)
    ans = []
    for strand in strands:
        ans.append(1 - overall.calculate_acc_list(strand,
                   homo_error=homo_error, gc_error=gc_error)[0])
    return ans


def print_gc_of_all_strands(strands_path="tests/scratch/dna.json"):
    f = open(strands_path, "r")
    strands = json.load(f)
    # print(strands)
    ans = []
    for strand in strands:
        print((str(strand).count("C")+str(strand).count("G"))
              / (str(strand).count("A")+str(strand).count("T")+str(strand).count("C")+str(strand).count("G")))


def error_rate_of_all_strands_from_list(
    strands,
    homo_error=homo.default_error_function,
    gc_error=gcct.default_error_function,
):
    # print(strands)
    ans = []
    for strand in strands:
        ans.append(1 - overall.calculate_acc_list(strand,
                   homo_error=homo_error, gc_error=gc_error)[0])
    return ans
