"""
This is a simple local tester
"""
import tests.test_new_biosys2
from teacoder.simulator import homo, gcct, utils


# for block_len, index_len in [(20,3),(44,2),(32,3),(8,3)]:
#     for redun in [2,5,10,15,20,25,30,35,40,45,50]:
#         print(redun)
#         tests.test_new_biosys1.test_with_simulator2(
#             filename1 = "tests/samples/dna-fountain-input-files.tar.gz",
#             filename2 = "tests/scratch/dna-fountain-input-files.tar.gz.decode",
#             dna_filename = "tests/scratch/dna.json",
#             k = 200-redun,
#             n = 200,
#             dna_length_bound = 600,
#             block_len = block_len,
#             hash_length = 1,
#             index_length = index_len,
#             invalid_strand_path = "data/invalid.json",
#             window_size = 5,
#             bound_1 = 0.1,
#             bound_2 = 0.9,
#             homo_error = utils.get_error_function([0,2,4,5,6,7,20,1000],[0,0,.2,.5,.8,1,1,1]),
#             gc_error = utils.get_error_function([0,30,40,60.17,70,100],[1.,1.,0.,0,1.,1]),
#         )
#         print()

# for dup in [1.,5.,445.,]:
#     for block_len, index_len in [(32,3)]:
#         for redun in [2,5,10,15,20,25,30,35,40,45]:
#             print(redun, dup)
#             tests.test_new_biosys1.test_with_simulator2(
#                 filename1 = "tests/samples/dna-fountain-input-files.tar.gz",
#                 filename2 = "tests/scratch/dna-fountain-input-files.tar.gz.decode",
#                 dna_filename = "tests/scratch/dna.json",
#                 k = 200-redun,
#                 n = 200,
#                 dna_length_bound = 600,
#                 block_len = block_len,
#                 hash_length = 1,
#                 index_length = index_len,
#                 invalid_strand_path = "data/invalid.json",
#                 window_size = 5,
#                 bound_1 = 0.1,
#                 bound_2 = 0.9,
#                 homo_error = utils.get_error_function([0,2,4,5,6,7,20,1000],[0,0,.2,.5,.8,1,1,1]),
#                 gc_error = utils.get_error_function([0,30,40,60.17,70,100],[1.,1.,0.,0,1.,1]),
#                 duplicate=dup
#             )
#             print()

for dup in [5.]:
    for block_len, index_len in [(33, 3)]:
        for redun in [2]:
            print(redun, dup)
            tests.test_new_biosys2.test_with_simulator2(
                filename1="tests/samples/sjtu_intro.mp4",
                filename2="tests/scratch/sjtu_intro.mp4",
                dna_filename="tests/scratch/sjtu_intro_mp4.json",
                k=100-redun,
                n=100,
                dna_length_bound=600,
                block_len=block_len,
                hash_length=3,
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
                encode=True,
                decode=True,
                primer_file="data/primer.json",
                primer_l="CTCGTAGACTGCGTACCA",
                primer_r="GACGATGAGTCCTGAGTA",
                error_save_path="tests/scratch/sjtu_en/error.csv",
                redun=0,
                homo_len=3,
            )
            # print()
            # exit(0)


# import tests.testof_fountain
# tests.testof_fountain.alltest_fountain()
