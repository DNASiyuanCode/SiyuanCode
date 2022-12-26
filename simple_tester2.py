"""
This is a simple local tester
"""
import tests
from teacoder.simulator import homo, gcct, utils
# tests.test_erasure_code.test_erasure_coding()
# tests.test_trie.test_trie()
# tests.test_unit.test_unit()
# tests.test_trie.test_trie_internal1()
# tests.test_trie.test_trie_internal2()
# tests.test_biosys1.test_biosys1()
# tests.test_biosys1.test_seperated_file()
# tests.test_with_simulator.test_with_simulator_outputall()
# tests.test_with_simulator.test_with_simulator()
# tests.test_with_simulator_with_fountain_data.test_with_simulator_with_fountain_data()
# tests.test_biosys1_with_sjtu_data.sub_test_biosys1_encode()
# tests.test_biosys1_with_sjtu_data.sub_test_biosys1_decode()


# tests.test_with_simulator_with_sjtu_data.test_with_simulator()
# tests.test_with_simulator_with_sjtu_data.test_with_simulator_non_tight()


# tests.test_with_simulator_with_fountain_data.test_with_simulator_with_fountain_data()

# tests.test_rotation_with_simulator_with_fountain_data.test_with_simulator_with_fountain_data()

# tests.test_new_biosys1.test_with_simulator(
#     filename1 = "tests/samples/dna-fountain-input-files.tar.gz",
#     filename2 = "tests/scratch/dna-fountain-input-files.tar.gz.decode",
#     dna_filename = "tests/scratch/dna.json",
#     k = 200-20,
#     n = 200,
#     dna_length_bound = 600,
#     block_len = 20,
#     hash_length = 1,
#     index_length = 3,
#     invalid_strand_path = "data/invalid.json",
#     window_size = 5,
#     bound_1 = .2,
#     bound_2 = 1.,
#     homo_error = homo.default_error_function,
#     gc_error = gcct.default_error_function,
# )

tests.test_new_biosys1.test_with_simulator(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=200-20,
    n=200,
    dna_length_bound=600,
    block_len=20,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    window_size=5,
    bound_1=.2,
    bound_2=1.,
    homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                        0, 0, .2, .5, .8, 1, 1, 1]),
    gc_error=utils.get_error_function(
        [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
)


tests.test_new_biosys1.test_with_simulator(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=200-20,
    n=200,
    dna_length_bound=600,
    block_len=20,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    window_size=5,
    bound_1=.2,
    bound_2=1.,
    homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                        0, 0, .2, .5, .8, 1, 1, 1]),
    gc_error=utils.get_error_function(
        [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
)

tests.test_new_biosys1.test_with_simulator(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=200-20,
    n=200,
    dna_length_bound=600,
    block_len=20,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    window_size=5,
    bound_1=.2,
    bound_2=1.,
    homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                        0, 0, .2, .5, .8, 1, 1, 1]),
    gc_error=utils.get_error_function(
        [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
)

tests.test_new_biosys1.test_with_simulator(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=200-20,
    n=200,
    dna_length_bound=600,
    block_len=20,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    window_size=5,
    bound_1=.2,
    bound_2=1.,
    homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                        0, 0, .2, .5, .8, 1, 1, 1]),
    gc_error=utils.get_error_function(
        [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
)

tests.test_new_biosys1.test_with_simulator(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=200-20,
    n=200,
    dna_length_bound=600,
    block_len=20,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    window_size=5,
    bound_1=.2,
    bound_2=1.,
    homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                        0, 0, .2, .5, .8, 1, 1, 1]),
    gc_error=utils.get_error_function(
        [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
)

tests.test_new_biosys1.test_with_simulator(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=200-20,
    n=200,
    dna_length_bound=600,
    block_len=20,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    window_size=5,
    bound_1=.2,
    bound_2=1.,
    homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                        0, 0, .2, .5, .8, 1, 1, 1]),
    gc_error=utils.get_error_function(
        [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
)

tests.test_new_biosys1.test_with_simulator(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=200-20,
    n=200,
    dna_length_bound=600,
    block_len=20,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    window_size=5,
    bound_1=.2,
    bound_2=1.,
    homo_error=utils.get_error_function([0, 2, 4, 5, 6, 7, 20, 1000], [
                                        0, 0, .2, .5, .8, 1, 1, 1]),
    gc_error=utils.get_error_function(
        [0, 30, 40, 60.17, 70, 100], [1., 1., 0., 0, 1., 1]),
)
# import tests.testof_fountain
# tests.testof_fountain.alltest_fountain()
