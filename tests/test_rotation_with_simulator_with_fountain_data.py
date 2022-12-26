import numpy as np  # type: ignore

from teacoder.encodingpack.invalid_dna_file import txt2json_with_gc_content_and_aaa
from teacoder.simulator.error_rate_of_strands import error_rate_of_all_strands
from . import test_rotation_with_fountain_data as test_biosys1


def test_with_simulator_with_fountain_data():
    # txt2json_with_gc_content_and_aaa(window_size=5, bound_1=.2, bound_2=1.)
    n = 200
    k = 200-120
    test_biosys1.sub_test_biosys1_encode()
    test_biosys1.sub_test_biosys1_decode()
    errors = error_rate_of_all_strands()
    fact = [1]
    for i in range(200):
        fact.append(fact[-1]*(i+1))
    err_list_for_groups = []
    mean_acc_list = []
    for i in range(0, len(errors), n):
        sub_error_list = np.array(errors[i:i+n])
        expected_strands = float(np.sum(1-sub_error_list))
        nn = int(sub_error_list.shape[0])
        kk = nn - n + k
        mean_acc = float(expected_strands / nn)
        mean_acc_list.append(mean_acc)
        # crt = float(expected_strands - sub_error_list.shape[0] + 2)
        acc = 0
        for j in range(nn-kk+1):
            acc = acc + fact[nn]//fact[nn-j]//fact[j] * \
                (mean_acc**(nn-j)) * ((1-mean_acc)**j)
        err_list_for_groups.append(1-acc)
        # print("%8.2f /%6.1f =%8.4f Group Err = %8.12f" % (expected_strands,
        # sub_error_list.shape[0], mean_acc, 1-acc))
    print(np.array(err_list_for_groups).mean())
    print(np.array(mean_acc_list).mean())


def test_with_simulator_outputall_with_fountain_data():
    # txt2json_with_gc_content_and_aaa(window_size=5, bound_1=.2, bound_2=1.)
    test_biosys1.sub_test_biosys1_encode()
    test_biosys1.sub_test_biosys1_decode()
    errors = error_rate_of_all_strands()
    for error_ in errors:
        print(error_)
        pass
