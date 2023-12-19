from typing import List


def list_to_strand(str_list: list) -> str:
    """Convert a list of integers to a DNA strand string

    Returns the DNA strand string.
    """
    return "".join(["ATCG"[i] for i in str_list])


def strand_to_list(strand: str) -> List[int]:
    """Convert a DNA strand to a list of integers

    Returns the DNA strand string. This might raise an exception if the strand contains invalid nt.
    """
    return ["ATCG".index(nt) for nt in strand]


def complement(str_list: list) -> list:
    ans = [[1,0,3,2][i] for i in str_list]
    ans.reverse()
    return ans


def inv(s):
    # print(s)
    s = s[::-1]
    s = [{"A":"T", "C":"G", "G":"C", "T":"A", "N":"N"}[a] for a in s]
    # print("".join(s))
    return "".join(s)
