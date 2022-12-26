from teacoder.encodingpack.dna_seq import BioSys1
import os

filename1 = "tests/samples/dna-fountain-input-files.tar.gz"
filename2 = "tests/scratch/dna-fountain-input-files.tar.gz.decode"
dna_filename = "tests/scratch/dna.json"


def test_biosys1_with_fountain_data():
    stats = os.stat(filename1)
    print('Size of file is', stats.st_size, 'bytes')

    bs = BioSys1(file_length=stats.st_size,
                 dna_length=550,
                 block_len=120,
                 hash_length=1,
                 k=94,
                 n=104)
    bs.shrink_dna_length()

    bs.encode_file(filename=filename1, dnafilename=dna_filename)
    bs.decode_file(filename=filename2, dnafilename=dna_filename)

    with open(filename1, "rb") as f:
        f1 = f.read()
    with open(filename2, "rb") as f:
        f2 = f.read()

    assert f1 == f2


def sub_test_biosys1_encode():
    stats = os.stat(filename1)
    print('Size of file is', stats.st_size, 'bytes')

    bs = BioSys1(file_length=stats.st_size,
                 dna_length=600,
                 block_len=26,
                 hash_length=1,
                 k=200-120,
                 index_length=3,
                 n=200,
                 invalid_strand_path="data/rotation_invalid.json")
    bs.shrink_dna_length()

    bs.encode_file(filename=filename1, dnafilename=dna_filename)
    # bs.decode_file(filename = filename2, dnafilename = dna_filename)

    # with open(filename1, "rb") as f:
    #     f1 = f.read()


def sub_test_biosys1_decode():
    stats = os.stat(filename1)
    print('Size of file is', stats.st_size, 'bytes')

    bs = BioSys1(file_length=stats.st_size,
                 dna_length=600,
                 block_len=26,
                 hash_length=1,
                 k=200-120,
                 index_length=3,
                 n=200,
                 invalid_strand_path="data/rotation_invalid.json")
    bs.shrink_dna_length()

    # bs.encode_file(filename = filename1, dnafilename = dna_filename)
    bs.decode_file(filename=filename2, dnafilename=dna_filename)

    with open(filename1, "rb") as f:
        f1 = f.read()
    with open(filename2, "rb") as f:
        f2 = f.read()
    # print(f2)
    assert f1 == f2


def test_seperated_file():
    sub_test_biosys1_encode()
    sub_test_biosys1_decode()
