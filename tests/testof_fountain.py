import teacoder.simulator
from teacoder.simulator import utils
import json
import numpy as np


def testof_fountain():
    f = open("tests/scratch/fountain/dna-fountain-input-files.tar.gz.dna")
    l = f.read().split("\n")
    # print(l[-1])
    l = l[1::2]
    # exit()
    a = teacoder.simulator.error_rate_of_strands.error_rate_of_all_strands_from_list(
        l)
    print(len(a))
    f.close()
    f = open("tests/scratch/fountain/result.json", "w")
    json.dump(a, f)
    f.close()
    pass


def analysis_fountain():
    f = open("tests/scratch/fountain/result.json", "r")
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
    l = l[1::2]
    # exit()
    err_list = teacoder.simulator.error_rate_of_strands.error_rate_of_all_strands_from_list(
        l,
        homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                            0, 0, .2, .5, .8, 1, 1, 1]),
        gc_error=utils.get_error_function(
            [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
    )
    np.savetxt(
        "tests/scratch/fountain/dna-fountain-input-files.tar.gz.err.txt", np.array(err_list))
    print(len(err_list))
    print(np.mean(err_list))
    f.close()
    sys_err = teacoder.simulator.system_error.get_system_error(
        err_list, 53, 52)
    print(sys_err)

    pass


def testof_fountain2_analysis(num_strand=72000, duplicate=1.):
    err_list = np.loadtxt(
        "tests/scratch/fountain/dna-fountain-input-files.tar.gz.err.txt")**duplicate
    print(np.mean(err_list), end=" ")

    err_list = np.concatenate([err_list]*int(num_strand / 72000 + 1))
    assert (err_list.shape[0] >= num_strand)
    err_list = err_list[:num_strand]

    err_ = teacoder.simulator.system_error.simple_system_error(
        err_list, num_strand, 70644)
    print(num_strand, err_)
    return float(err_)
    pass


def testof_fountain2_cluster_analysis(num_strand=72000):
    err_list = np.ones((72000,)) * (1-.81)
    print(np.mean(err_list), end=" ")

    err_list = np.concatenate([err_list]*int(num_strand / 72000 + 1))
    assert (err_list.shape[0] >= num_strand)
    err_list = err_list[:num_strand]

    err_ = teacoder.simulator.system_error.simple_system_error(
        err_list, num_strand, 70644)
    print(num_strand, err_)
    pass


def testof_yyc2():
    f = open("tests/scratch/yyc/dna-fountain-input-files.tar.gz.yycdna")
    l = f.read().split("\n")
    # print(l[-1])
    # l = l [1::2]
    # exit()
    err_list = teacoder.simulator.error_rate_of_strands.error_rate_of_all_strands_from_list(
        l,
        homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                            0, 0, .2, .5, .8, 1, 1, 1]),
        gc_error=utils.get_error_function(
            [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
    )
    np.savetxt(
        "tests/scratch/yyc/dna-fountain-input-files.tar.gz.yycerr.txt", np.array(err_list))
    print(len(err_list))
    print(np.mean(err_list))
    f.close()
    sys_err = teacoder.simulator.system_error.get_system_error(
        err_list, 53, 52)
    print(sys_err)

    pass


def testof_yyc2_analysis(n=30, k=20, dup=1.0):

    num_strand = ((71511-1)//k+1)*n
    err_list = np.loadtxt(
        "tests/scratch/yyc/dna-fountain-input-files.tar.gz.yycerr.txt")**dup
    print(np.mean(err_list), end=" ")

    err_list = np.concatenate([err_list]*int(num_strand / 71511 + 1))
    assert (err_list.shape[0] >= num_strand)
    err_list = err_list[:num_strand]

    err_ = teacoder.simulator.system_error.simple_system_error(err_list, n, k)
    print(n, k, num_strand, err_)
    pass


def testof_wukong2():
    f = open("tests/scratch/wukong/dna-fountain-input-files.tar_dna.fasta")
    l = f.read().split("\n")
    # print(l[-1])
    l = l[2::2]
    # exit()
    err_list = teacoder.simulator.error_rate_of_strands.error_rate_of_all_strands_from_list(
        l,
        homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                            0, 0, .2, .5, .8, 1, 1, 1]),
        gc_error=utils.get_error_function(
            [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
    )
    np.savetxt(
        "tests/scratch/wukong/dna-fountain-input-files.tar.gz.wukongerr.txt", np.array(err_list))
    print(len(err_list))
    print(np.mean(err_list))
    f.close()
    sys_err = teacoder.simulator.system_error.get_system_error(
        err_list, 53, 52)
    print(sys_err)

    pass


def testof_wukong2_analysis():

    # num_strand = ((71511-1)//k+1)*n
    err_list = np.loadtxt(
        "tests/scratch/wukong/dna-fountain-input-files.tar.gz.wukongerr.txt")
    print(np.mean(err_list), end=" ")

    # err_list = np.concatenate([err_list]*int(num_strand / 71511 + 1))
    # assert(err_list.shape[0]>=num_strand)
    # err_list = err_list[:num_strand]

    # err_ = teacoder.simulator.system_error.simple_system_error(err_list, n, k)
    # print(n,k,num_strand, err_)
    pass


def testof_yyc3_analysis(num_strand=72000, duplicate=1.):
    err_list = np.loadtxt(
        "tests/scratch/fountain/dna-fountain-input-files.tar.gz.err.txt")**duplicate
    print(np.mean(err_list), end=" ")

    err_list = np.concatenate([err_list]*int(num_strand / 71511 + 1))
    assert (err_list.shape[0] >= num_strand)
    err_list = err_list[:num_strand]

    err_ = teacoder.simulator.system_error.simple_system_error(
        err_list, num_strand, 70644)
    print(num_strand, err_)
    return float(err_)
    pass


# alltest_fountain()
