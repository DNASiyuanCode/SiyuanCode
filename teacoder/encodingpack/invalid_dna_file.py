import json
from teacoder.encodingpack.invalid_substring_loader import gc_var, aaattt


def txt2json(txtfile="data/invalid.txt", jsonfile="data/invalid.json"):
    ftxt = open(txtfile, "r")
    fjson = open(jsonfile, "w")
    all = ftxt.read().split("\n")
    for i in range(all.count("")):
        all.remove("")
    print(all)
    ans = []
    for ss in all:
        _list = []
        for i in ss:
            if i in ["A", "a"]:
                _list.append(0)
            if i in ["T", "t"]:
                _list.append(1)
            if i in ["C", "c"]:
                _list.append(2)
            if i in ["G", "g"]:
                _list.append(3)
        ans.append(_list)
    json.dump(ans, fjson)
    ftxt.close()
    fjson.close()


def txt2json_with_gc_content_and_aaa(txtfile="data/invalid.txt", jsonfile="data/invalid.json",
                                     window_size=5, bound_1=.4, bound_2=.6, homo_len=3):
    ftxt = open(txtfile, "r")
    fjson = open(jsonfile, "w")
    all = ftxt.read().split("\n")

    for i in range(all.count("")):
        all.remove("")

    # print(all)
    ans = []

    for ss in all:
        _list = []
        for i in ss:
            if i in ["A", "a"]:
                _list.append(0)
            if i in ["T", "t"]:
                _list.append(1)
            if i in ["C", "c"]:
                _list.append(2)
            if i in ["G", "g"]:
                _list.append(3)
        ans.append(_list)

    ans += gc_var(window_size=window_size, bound_1=bound_1, bound_2=bound_2) + aaattt(length=homo_len)

    json.dump(ans, fjson)
    ftxt.close()
    fjson.close()
