import teacoder.simulator
import json
import numpy as np


def testof_fountain():
    f = open("tests/scratch/dna-fountain-input-files.tar.gz.yycdna")
    l = f.read().split("\n")
    # print(l[-1])
    l = l
    print(l[:10])

    a = teacoder.simulator.error_rate_of_strands.error_rate_of_all_strands_from_list(
        l)
    print(len(a))
    f.close()
    f = open("tests/scratch/fountain/resultyyc.json", "w")
    json.dump(a, f)
    f.close()
    pass


def analysis_fountain():
    f = open("tests/scratch/fountain/resultyyc.json", "r")
    er = json.load(f)
    f.close()
    er = np.array(er)
    print(er.mean())
    pass


def alltest_fountain():
    testof_fountain()
    analysis_fountain()


alltest_fountain()
