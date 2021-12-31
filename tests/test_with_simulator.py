import tests
import triencoder
import numpy as np


def test_with_simulator():
    triencoder.encodingpack.invalid_dna_file.txt2json_with_gc_content_and_aaa(window_size=5, bound_1=.2, bound_2=.8)
    tests.test_biosys1.sub_test_biosys1_encode()
    tests.test_biosys1.sub_test_biosys1_decode()
    errors = triencoder.simulator.error_rate_of_strands.error_rate_of_all_strands()
    for i in range(0, len(errors), 104):
        sub_error_list = np.array(errors[i:i+104])
        expected_strands = float(np.sum(1-sub_error_list))
        crt = float(expected_strands - sub_error_list.shape[0] + 2)
        print("%8.2f /%6.1f%10.6f > 0" % (expected_strands, sub_error_list.shape[0], crt))
        assert crt > 0


def test_with_simulator_outputall():
    triencoder.encodingpack.invalid_dna_file.txt2json_with_gc_content_and_aaa(window_size=5, bound_1=.2, bound_2=.8)
    tests.test_biosys1.sub_test_biosys1_encode()
    tests.test_biosys1.sub_test_biosys1_decode()
    errors = triencoder.simulator.error_rate_of_strands.error_rate_of_all_strands()
    for error_ in errors:
        print(error_)
        pass
