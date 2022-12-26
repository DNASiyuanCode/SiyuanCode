"""
This is a simple local tester
"""
import tests.test_new_biosys2
from teacoder.simulator import homo, gcct, utils


for dup in [5.]:
    for block_len, index_len in [(70, 1)]:
        for redun in [3]:
            print(redun, dup)
            tests.test_new_biosys2.test_with_simulator2(
                filename1="tests/samples/river.svg",
                filename2="tests/scratch/river.decode.svg",
                dna_filename="tests/scratch/river_svg.json",
                k=200-redun,
                n=200,
                dna_length_bound=600,
                block_len=block_len,
                hash_length=1,
                index_length=index_len,
                invalid_strand_path="data/invalid_with_primer.json",
                window_size=5,
                bound_1=0.0,
                bound_2=1.0,
                homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                                    0, 0, .2, .5, .8, 1, 1, 1]),
                gc_error=utils.get_error_function(
                    [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
                duplicate=dup,
                test_eval=True,
                primer_file="data/primer.json",
                primer_l="",
                primer_r="",
            )
            # print()
            # exit(0)


# import tests.testof_fountain
# tests.testof_fountain.alltest_fountain()
