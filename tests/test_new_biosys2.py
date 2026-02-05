from teacoder.encodingpack.dna_seq import BioSys2
import os
from teacoder.encodingpack.invalid_dna_file import \
    txt2json_with_gc_content_and_aaa,\
    txt2json_with_gc_content_and_aaa_with_primer
from teacoder.simulator.error_rate_of_strands import error_rate_of_all_strands
from teacoder.simulator import gcct, homo, system_error
import numpy as np

filename1 = "tests/samples/dna-fountain-input-files.tar.gz"
filename2 = "tests/scratch/dna-fountain-input-files.tar.gz.decode"
dna_filename = "tests/scratch/dna.json"


def sub_test_biosys1_encode(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=100-3,
    n=100,
    dna_length_bound=600,
    block_len=32,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    primer_l="",
    primer_r="",
):
    stats = os.stat(filename1)
    print('Size of file is', stats.st_size, 'bytes')

    bs = BioSys2(
        invalid_strand_path=invalid_strand_path,
        file_length=stats.st_size,
        dna_length=dna_length_bound,
        block_len=block_len,
        hash_length=hash_length,
        k=k,
        index_length=index_length,
        n=n,
        primer_l=primer_l,
        primer_r=primer_r,
    )
    bs.shrink_dna_length()

    bs.encode_file(filename=filename1, dnafilename=dna_filename)
    # bs.decode_file(filename=filename2, dnafilename=dna_filename)

    # with open(filename1, "rb") as f:
    #     f1=f.read()


def sub_test_biosys1_init(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=100-3,
    n=100,
    dna_length_bound=600,
    block_len=32,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    primer_l="",
    primer_r="",
    print_invalid_size=True,
):
    stats = os.stat(filename1)
    print('Size of file is', stats.st_size, 'bytes')

    bs = BioSys2(
        invalid_strand_path=invalid_strand_path,
        file_length=stats.st_size,
        dna_length=dna_length_bound,
        block_len=block_len,
        hash_length=hash_length,
        k=k,
        index_length=index_length,
        n=n,
        primer_l=primer_l,
        primer_r=primer_r,
    )
    # bs.shrink_dna_length()
    if print_invalid_size:
        pass
        # print(bs.invalid)
        print("Total length of constraints:", sum([len(s) for s in bs.invalid]))
        


def sub_count_available(
    dna_length_bound=200,
    invalid_strand_path="data/invalid_with_primer.json",
    primer_l="",
    primer_r="",
    change_trie=False,
):
    if change_trie:
        pass
    
    bs = BioSys2(
        invalid_strand_path=invalid_strand_path,
        # file_length=None,
        dna_length=dna_length_bound,
        block_len=100,
        # hash_length=None,
        # k=None,
        # index_length=None,
        # n=None,
        primer_l=primer_l,
        primer_r=primer_r,
    )
    # bs.shrink_dna_length()
    
    now = bs.trie.root
    for item in bs.trie.primer_l_list:
        now = now.press[item]
        if not now.valid:
            print("invalid primer left")
    left_primer = now
    ans = []
    for i in range(bs.dna_length):
        ans.append([i, bs.trie.dp[(i,left_primer)]])
    return ans


def sub_test_biosys1_decode(
    filename1="tests/samples/dna-fountain-input-files.tar.gz",
    filename2="tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename="tests/scratch/dna.json",
    k=100-3,
    n=100,
    dna_length_bound=600,
    block_len=32,
    hash_length=1,
    index_length=3,
    invalid_strand_path="data/invalid.json",
    primer_l="",
    primer_r="",
    redun=9999,
    duplicate=6,
):
    stats = os.stat(filename1)
    print('Size of file is', stats.st_size, 'bytes')

    bs = BioSys2(
        invalid_strand_path=invalid_strand_path,
        file_length=stats.st_size,
        dna_length=dna_length_bound,
        block_len=block_len,
        hash_length=hash_length,
        k=k,
        index_length=index_length,
        n=n,
        primer_l=primer_l,
        primer_r=primer_r,
    )
    bs.shrink_dna_length()

    tmp = (bs.file_length - 1) // bs.block_len + 1
    print("Infomation: %d strands"%(tmp))
    print("Number of blocks: %d"%((tmp - 1) // (k) + 1))
    
    print("Dna length %d with primer"%(bs.dna_length+len(primer_l)+len(primer_r),))

    usd_str = (
        ((tmp - 1) // (k) + 1)
        * min(n - k, redun)
        + tmp
    )

    print("Used Strand: %d / %d" % (usd_str, bs.strand_number, ))
    print("redundancy: %.2f %%"%(100- 100* k/(k+min(redun,n-k)),))
    
    m_weight = 617.96*(bs.dna_length+len(primer_l)+len(primer_r)) / 6.02214e23 * duplicate * usd_str /2
    
    m_all = 617.96*(bs.dna_length+len(primer_l)+len(primer_r)) / 6.02214e23 * duplicate * bs.strand_number /2
    
    print("ssDNA Physics density: %.2f EByte / g"%(bs.file_length/m_weight/1024**6,))
    print("dsDNA Physics density: %.2f EByte / g"%(bs.file_length/m_weight/1024**6 /2,))
    

    # bs.encode_file(filename=filename1, dnafilename=dna_filename)
    bs.decode_file(filename=filename2, dnafilename=dna_filename, redun=redun)

    with open(filename1, "rb") as f:
        f1 = f.read()
    with open(filename2, "rb") as f:
        f2 = f.read()
    # print(f2)
    assert f1 == f2
    print("File %s %s Check Correct! " %( filename1, filename2 ) )

def test_with_simulator(
    filename1: str = "tests/samples/dna-fountain-input-files.tar.gz",
    filename2: str = "tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename: str = "tests/scratch/dna.json",
    k: int = 100-3,
    n: int = 100,
    dna_length_bound: int = 600,
    block_len: int = 32,
    hash_length: int = 1,
    index_length: int = 3,
    invalid_strand_path: str = "data/invalid.json",
    window_size: int = 5,
    bound_1: float = .2,
    bound_2: float = 1.,
    homo_error=homo.default_error_function,
    gc_error=gcct.default_error_function,
):
    """_summary_

    Args:
        filename1 (str, optional): Input file.
         Defaults to "tests/samples/dna-fountain-input-files.tar.gz".
        filename2 (str, optional): Decoded file.
         Defaults to "tests/scratch/dna-fountain-input-files.tar.gz.decode".
        dna_filename (str, optional): Encoded dna file.
         Defaults to "tests/scratch/dna.json".
        k (int, optional): RS code k. Defaults to 100-3.
        n (int, optional): RS code n. Defaults to 100.
        dna_length_bound (int, optional): the bound of the possible dna length.
         Defaults to 600.
        block_len (int, optional): block length (bytes). Defaults to 32.
        hash_length (int, optional): _description_. Defaults to 1.
        index_length (int, optional): _description_. Defaults to 3.
        invalid_strand_path (str, optional): _description_.
         Defaults to "data/invalid.json".
        window_size (int, optional): _description_. Defaults to 5.
        bound_1 (float, optional): _description_. Defaults to .2.
        bound_2 (float, optional): _description_. Defaults to 1..
    """
    txt2json_with_gc_content_and_aaa(
        window_size=window_size, bound_1=bound_1, bound_2=bound_2)

    sub_test_biosys1_encode(
        filename1=filename1,
        filename2=filename2,
        dna_filename=dna_filename,
        k=k,
        n=n,
        dna_length_bound=dna_length_bound,
        block_len=block_len,
        hash_length=hash_length,
        index_length=index_length,
        invalid_strand_path=invalid_strand_path,
    )
    sub_test_biosys1_decode(
        filename1=filename1,
        filename2=filename2,
        dna_filename=dna_filename,
        k=k,
        n=n,
        dna_length_bound=dna_length_bound,
        block_len=block_len,
        hash_length=hash_length,
        index_length=index_length,
        invalid_strand_path=invalid_strand_path,
    )

    errors = error_rate_of_all_strands(
        strands_path=dna_filename,
        homo_error=homo_error,
        gc_error=gc_error,
    )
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
        # print("%8.2f /%6.1f =%8.4f Group Err=%8.12f" % (expected_strands,
        # sub_error_list.shape[0], mean_acc, 1-acc))
    print(np.array(err_list_for_groups).mean())
    print(np.array(mean_acc_list).mean())


def test_with_simulator2(
    filename1: str = "tests/samples/dna-fountain-input-files.tar.gz",
    filename2: str = "tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename: str = "tests/scratch/dna_primer.json",
    k: int = 100-3,
    n: int = 100,
    dna_length_bound: int = 600,
    block_len: int = 32,
    hash_length: int = 1,
    index_length: int = 3,
    invalid_strand_path: str = "data/invalid_with_primer.json",
    error_save_path: str = None,
    window_size: int = 5,
    bound_1: float = .2,
    bound_2: float = 1.,
    homo_error=homo.default_error_function,
    gc_error=gcct.default_error_function,
    duplicate=1.,
    test_eval=True,
    primer_file="data/primer.json",
    primer_l="",
    primer_r="",
    encode=True,
    decode=True,
    redun=9999,
    homo_len = 3,
):
    """_summary_

    Args:
        filename1 (str, optional): Input file.
         Defaults to "tests/samples/dna-fountain-input-files.tar.gz".
        filename2 (str, optional): Decoded file.
         Defaults to "tests/scratch/dna-fountain-input-files.tar.gz.decode".
        dna_filename (str, optional): Encoded dna file.
         Defaults to "tests/scratch/dna.json".
        k (int, optional): RS code k. Defaults to 100-3.
        n (int, optional): RS code n. Defaults to 100.
        dna_length_bound (int, optional): the bound of the possible dna length.
         Defaults to 600.
        block_len (int, optional): block length (bytes). Defaults to 32.
        hash_length (int, optional): _description_. Defaults to 1.
        index_length (int, optional): _description_. Defaults to 3.
        invalid_strand_path (str, optional): _description_.
         Defaults to "data/invalid.json".
        window_size (int, optional): _description_. Defaults to 5.
        bound_1 (float, optional): _description_. Defaults to .2.
        bound_2 (float, optional): _description_. Defaults to 1..
    """
    txt2json_with_gc_content_and_aaa_with_primer(
        window_size=window_size, bound_1=bound_1, bound_2=bound_2,
        jsonfile=invalid_strand_path, primerfile=primer_file, homo_len=homo_len)

    if encode:
        sub_test_biosys1_encode(
            filename1=filename1,
            filename2=filename2,
            dna_filename=dna_filename,
            k=k,
            n=n,
            dna_length_bound=dna_length_bound,
            block_len=block_len,
            hash_length=hash_length,
            index_length=index_length,
            invalid_strand_path=invalid_strand_path,
            primer_l=primer_l,
            primer_r=primer_r,
        )

    if decode:
        sub_test_biosys1_decode(
            filename1=filename1,
            filename2=filename2,
            dna_filename=dna_filename,
            k=k,
            n=n,
            dna_length_bound=dna_length_bound,
            block_len=block_len,
            hash_length=hash_length,
            index_length=index_length,
            invalid_strand_path=invalid_strand_path,
            primer_l=primer_l,
            primer_r=primer_r,
            redun=redun
        )

    if not test_eval:
        return

    errors = error_rate_of_all_strands(
        strands_path=dna_filename,
        homo_error=homo_error,
        gc_error=gc_error,
    )

    if error_save_path is not None:
        np.savetxt(error_save_path, errors)

    print("single_error", np.mean(errors))
    errors = np.array(errors, dtype=np.float64)**duplicate

    sys_err = system_error.get_system_error(err_list=errors, n=n, k=k)
    print("system_error", sys_err)
    print("single_error", np.mean(errors))


def test_with_init(
    filename1: str = "tests/samples/dna-fountain-input-files.tar.gz",
    filename2: str = "tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename: str = "tests/scratch/dna_primer.json",
    k: int = 100-3,
    n: int = 100,
    dna_length_bound: int = 600,
    block_len: int = 32,
    hash_length: int = 1,
    index_length: int = 3,
    invalid_strand_path: str = "data/invalid_with_primer.json",
    window_size: int = 5,
    bound_1: float = .2,
    bound_2: float = 1.,
    primer_file="data/primer.json",
    primer_l="",
    primer_r="",
    homo_len=3,
):
    """_summary_

    Args:
        filename1 (str, optional): Input file.
         Defaults to "tests/samples/dna-fountain-input-files.tar.gz".
        filename2 (str, optional): Decoded file.
         Defaults to "tests/scratch/dna-fountain-input-files.tar.gz.decode".
        dna_filename (str, optional): Encoded dna file.
         Defaults to "tests/scratch/dna.json".
        k (int, optional): RS code k. Defaults to 100-3.
        n (int, optional): RS code n. Defaults to 100.
        dna_length_bound (int, optional): the bound of the possible dna length.
         Defaults to 600.
        block_len (int, optional): block length (bytes). Defaults to 32.
        hash_length (int, optional): _description_. Defaults to 1.
        index_length (int, optional): _description_. Defaults to 3.
        invalid_strand_path (str, optional): _description_.
         Defaults to "data/invalid.json".
        window_size (int, optional): _description_. Defaults to 5.
        bound_1 (float, optional): _description_. Defaults to .2.
        bound_2 (float, optional): _description_. Defaults to 1..
    """
    txt2json_with_gc_content_and_aaa_with_primer(
        window_size=window_size, bound_1=bound_1, bound_2=bound_2,
        jsonfile=invalid_strand_path, primerfile=primer_file, homo_len=homo_len)

    sub_test_biosys1_init(
        filename1=filename1,
        filename2=filename2,
        dna_filename=dna_filename,
        k=k,
        n=n,
        dna_length_bound=dna_length_bound,
        block_len=block_len,
        hash_length=hash_length,
        index_length=index_length,
        invalid_strand_path=invalid_strand_path,
        primer_l=primer_l,
        primer_r=primer_r,
    )
    print("- dna length: ", dna_length_bound)


def test_rotation_with_simulator2(
    filename1: str = "tests/samples/dna-fountain-input-files.tar.gz",
    filename2: str = "tests/scratch/dna-fountain-input-files.tar.gz.decode",
    dna_filename: str = "tests/scratch/dna.json",
    k: int = 100-3,
    n: int = 100,
    dna_length_bound: int = 600,
    block_len: int = 32,
    hash_length: int = 1,
    index_length: int = 3,
    invalid_strand_path: str = "data/invalid2.json",
    window_size: int = 5,
    bound_1: float = .2,
    bound_2: float = 1.,
    homo_error=homo.default_error_function,
    gc_error=gcct.default_error_function,
):
    """_summary_

    Args:
        filename1 (str, optional): Input file.
         Defaults to "tests/samples/dna-fountain-input-files.tar.gz".
        filename2 (str, optional): Decoded file.
         Defaults to "tests/scratch/dna-fountain-input-files.tar.gz.decode".
        dna_filename (str, optional): Encoded dna file.
         Defaults to "tests/scratch/dna.json".
        k (int, optional): RS code k. Defaults to 100-3.
        n (int, optional): RS code n. Defaults to 100.
        dna_length_bound (int, optional): the bound of the possible dna length.
         Defaults to 600.
        block_len (int, optional): block length (bytes). Defaults to 32.
        hash_length (int, optional): _description_. Defaults to 1.
        index_length (int, optional): _description_. Defaults to 3.
        invalid_strand_path (str, optional): _description_.
         Defaults to "data/invalid.json".
        window_size (int, optional): _description_. Defaults to 5.
        bound_1 (float, optional): _description_. Defaults to .2.
        bound_2 (float, optional): _description_. Defaults to 1..
    """
    # txt2json_with_gc_content_and_aaa(window_size=window_size,
    # bound_1=bound_1, bound_2=bound_2, jsonfile=invalid_strand_path)

    sub_test_biosys1_encode(
        filename1=filename1,
        filename2=filename2,
        dna_filename=dna_filename,
        k=k,
        n=n,
        dna_length_bound=dna_length_bound,
        block_len=block_len,
        hash_length=hash_length,
        index_length=index_length,
        invalid_strand_path=invalid_strand_path,
    )

    sub_test_biosys1_decode(
        filename1=filename1,
        filename2=filename2,
        dna_filename=dna_filename,
        k=k,
        n=n,
        dna_length_bound=dna_length_bound,
        block_len=block_len,
        hash_length=hash_length,
        index_length=index_length,
        invalid_strand_path=invalid_strand_path,
    )

    errors = error_rate_of_all_strands(
        strands_path=dna_filename,
        homo_error=homo_error,
        gc_error=gc_error,
    )

    sys_err = system_error.get_system_error(err_list=errors, n=n, k=k)
    print("system_error", sys_err)
    print("single_error", np.mean(errors))
