import teacoder.encodingpack.primer_trie as ptrie
import teacoder.encodingpack.utils as utils

def gc_var(window_size=4, bound_1=.25, bound_2=.75):
    a = [0] * window_size
    base = 4
    ans = []
    while a[0] < base:
        rate = (a.count(2)+a.count(3))/window_size
        if rate > bound_2 or rate < bound_1:
            ans.append(a.copy())
        i = len(a)-1
        a[i] = a[i] + 1
        while (i != 0 and a[i] == base):
            a[i-1] = a[i-1]+1
            a[i] = 0
            i = i-1
    # print(ans)
    return ans


def aaattt(length=3):
    ans = []
    for i in range(4):
        ans.append([i]*length)
    return ans

def primer_invalidor(primer:list):
    ans = []
    base = 4
    for pl, pr in primer:
        pl_list = ptrie.Trie.strand_to_list(pl)
        pr_list = ptrie.Trie.strand_to_list(pr)
        for i in range(base):
            ans.append([i]+pl_list)
            ans.append(pr_list+[i])
            ans.append(utils.complement([i]+pl_list))
            ans.append(utils.complement(pr_list+[i]))
    return ans

            
            