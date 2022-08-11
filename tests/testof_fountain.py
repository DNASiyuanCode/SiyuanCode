import teacoder.simulator
from teacoder.simulator import utils
import json
import numpy as np
def testof_fountain():
    f = open("tests/scratch/fountain/dna-fountain-input-files.tar.gz.dna")
    l = f.read().split("\n")
    # print(l[-1])
    l = l [1::2]
    # exit()
    a = teacoder.simulator.error_rate_of_strands.error_rate_of_all_strands_from_list(l)
    print(len(a))
    f.close()
    f = open("tests/scratch/fountain/result.json","w")
    json.dump(a, f)
    f.close()
    pass

def analysis_fountain():
    f = open("tests/scratch/fountain/result.json","r")
    er = json.load(f)
    f.close()
    er = np.array(er)
    print(er.mean())
    pass

def alltest_fountain():
    testof_fountain()
    analysis_fountain()


def testof_fountain2():
    f = open("tests/scratch/fountain/dna-fountain-input-files.tar.gz.dna")
    l = f.read().split("\n")
    # print(l[-1])
    l = l [1::2]
    # exit()
    err_list = teacoder.simulator.error_rate_of_strands.error_rate_of_all_strands_from_list(
        l, 
        homo_error = utils.get_error_function([0,2,4,5,6,7,20,1000],[0,0,.2,.5,.8,1,1,1]),
        gc_error = utils.get_error_function([0,30,40,60.17,70,100],[1.,1.,0.,0,1.,1]),  
    )
    print(len(err_list))
    print(np.mean(err_list))
    f.close()
    sys_err = teacoder.simulator.system_error.get_system_error(err_list, 53, 52)
    print(sys_err)
    

    pass



# alltest_fountain()