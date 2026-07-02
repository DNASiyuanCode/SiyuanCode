from teacoder.encodingpack.dna_seq import BioSys2
import os
from teacoder.encodingpack.invalid_dna_file import \
    txt2json_with_gc_content_and_aaa,\
    txt2json_with_gc_content_and_aaa_with_primer
from teacoder.simulator.error_rate_of_strands import error_rate_of_all_strands
from teacoder.simulator import gcct, homo, system_error
import numpy as np
import json

def get_visual_trie(
    filename1="tests/samples/SJTU_zip/samples3.7z",
    # filename2="tests/scratch/sjtu_en/samples3.decode.7z",
    # dna_filename: str = "tests/scratch/dna_primer.json",
    k: int = 100-3,
    n: int = 100,
    dna_length_bound: int = 600,
    block_len: int = 32,
    hash_length: int = 1,
    index_length: int = 3,
    invalid_strand_source_txt: str = "data/empty_invalid.txt",
    invalid_strand_path: str = "data/empty_invalid_with_primer.json",
    window_size: int = 5,
    bound_1: float = .0,
    bound_2: float = 1.,
    primer_file="data/empty_primer.json",
    primer_l="CTCGTAGACTGCGTACCA",
    primer_r="GACGATGAGTCCTGAGTA",
    homo_len=3,
):

    txt2json_with_gc_content_and_aaa_with_primer(
        window_size=window_size,
        bound_1=bound_1,
        bound_2=bound_2,
        txtfile=invalid_strand_source_txt,
        jsonfile=invalid_strand_path,
        primerfile=primer_file,
        homo_len=homo_len,
    )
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
    return bs.trie.get_trie_edge_structure(depth = 100)

ans = get_visual_trie(
    filename1="tests/samples/SJTU_zip/samples3.7z",
    # filename2="tests/scratch/sjtu_en/samples3.decode.7z",
    # dna_filename: str = "tests/scratch/dna_primer.json",
    k = 100-3,
    n = 100,
    dna_length_bound = 600,
    block_len = 32,
    hash_length = 1,
    index_length = 3,
    invalid_strand_source_txt = "data/invalid.txt",
    invalid_strand_path = "data/invalid_with_primer.json",
    window_size = 5,
    bound_1 = .0,
    bound_2 = 1.,
    primer_file="data/primer.json",
    primer_l="CTCGTAGACTGCGTACCA",
    primer_r="GACGATGAGTCCTGAGTA",
    homo_len=3,
)
with open("visualize.json", "w") as f_vis:
    json.dump(ans, f_vis, indent=4)