import numpy as np  # type: ignore

from teacoder.encodingpack.invalid_dna_file import txt2json_with_gc_content_and_aaa
from teacoder.simulator.error_rate_of_strands import error_rate_of_all_strands
from . import test_biosys1


def test_with_simulator():
    txt2json_with_gc_content_and_aaa(window_size=5, bound_1=.2, bound_2=.8)
    test_biosys1.sub_test_biosys1_encode()
    test_biosys1.sub_test_biosys1_decode()
    errors = error_rate_of_all_strands()
    for i in range(0, len(errors), 104):
        sub_error_list = np.array(errors[i:i+104])
        expected_strands = float(np.sum(1-sub_error_list))
        crt = float(expected_strands - sub_error_list.shape[0] + 2)
        print("%8.2f /%6.1f%10.6f > 0" %
              (expected_strands, sub_error_list.shape[0], crt))
        assert crt > 0


def test_with_simulator_outputall():
    txt2json_with_gc_content_and_aaa(window_size=5, bound_1=.2, bound_2=.8)
    test_biosys1.sub_test_biosys1_encode()
    test_biosys1.sub_test_biosys1_decode()
    errors = error_rate_of_all_strands()
    for error_ in errors:
        print(error_)
        pass
