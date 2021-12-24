from . import homo,kmer,unds,gcct
import json
def calculate_error_rate(data):
    acc = 1.
    res = homo.homopolymer(data)
    for i in res:
        acc = acc * (1-i["errorprob"])
        pass
    res = kmer.kmer_counting(data)
    for i in res:
        acc = acc * (1-i["errorprob"])
        pass
    res = unds.undesired_subsequences(data)
    for i in res:
        acc = acc * (1-i["errorprob"][0])
        pass
    res = gcct.windowed_gc_content(data)
    for i in res:
        if (i["endpos"]-i["startpos"]+1==gcct.default_window_size):
            acc = acc * (1-i["errorprob"])
            pass
    return 1-acc
if __name__=="__main__":
    """尚在测试【2021年12月17日】
    """
    print("Error Rate =%6.1f"%(calculate_error_rate("ATAACTTCGTATAGTATACCTTATACGAAGTTAT")*100)+"%")

