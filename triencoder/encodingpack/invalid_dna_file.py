import json
def txt2json(txtfile = "data/invalid.txt", jsonfile = "data/invalid.json"):
    ftxt = open(txtfile,"r")
    fjson = open(jsonfile,"w")
    all = ftxt.read().split("\n")
    for i in range(all.count("")):
        all.remove("")
    print(all)
    ans = []
    for ss in all:
        l = []
        for i in ss:
            if i in ["A","a"]:
                l.append(0)
            if i in ["T","t"]:
                l.append(1)
            if i in ["C","c"]:
                l.append(2)
            if i in ["G","g"]:
                l.append(3)
        ans.append(l)
    json.dump(ans,fjson)
    ftxt.close()
    fjson.close()
