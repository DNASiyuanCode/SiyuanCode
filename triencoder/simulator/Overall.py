from triencoder.simulator import homo, kmer, unds, gcct


def calculate_error_rate(data):
    raise NotImplementedError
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
        if i["endpos"] - i["startpos"] + 1 == gcct.default_window_size:
            acc = acc * (1-i["errorprob"])
            pass
    return 1-acc


def calculate_acc_list(data):
    acc_homo = 1.
    acc_kmer = 1.
    acc_unds = 1.
    acc_gcct = 1.
    acc_ovgc = 1.
    res = homo.homopolymer(data)
    # print(res)
    for i in res:
        acc_homo = acc_homo * (1-i["errorprob"])
        pass
    res = kmer.kmer_counting(data)
    for i in res:
        acc_kmer = acc_kmer * (1-i["errorprob"])
        pass
    res = unds.undesired_subsequences(data)
    for i in res:
        acc_unds = acc_unds * (1-i["errorprob"][0])
        pass
    res = gcct.windowed_gc_content(data)
    # print(json.dumps(res,indent=4))
    for i in res:
        if i["endpos"] - i["startpos"] + 1 == gcct.default_window_size:
            acc_gcct = acc_gcct * (1-i["errorprob"])
            pass
    res = gcct.overall_gc_content(data)
    for i in res:
        acc_ovgc = acc_ovgc * (1-i["errorprob"])
        pass
    acc = acc_kmer*acc_homo*acc_ovgc*acc_unds
    return acc, acc_homo, acc_kmer, acc_unds, acc_gcct, acc_ovgc


if __name__ == "__main__":
    """尚在测试【2021年12月17日】
    """
    print("Error Rate =%6.1f" % (calculate_error_rate("ATAACTTCGTATAGTATACCTTATACGAAGTTAT")*100) + "%")
