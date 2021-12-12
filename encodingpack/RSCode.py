# disposed
# import unireedsolomon as rs
import numpy as np
primeNum = 1046527


def inv_element_mod(a:np.ndarray, p:int=1046527):
    b = p-2
    c = a
    ans = 1
    while (b>0):
        if (b % 2 == 1):
            ans = ans * c % p
        b = b // 2
        c = c * c % p
    return ans




def getVMatrix(k:int, n:int, p:int)-> np.ndarray:
    assert k<=n
    assert n<=p
    ans = np.zeros((k,n),dtype=np.int64)
    ans[0] = 1
    ans[1] = (np.arange(n)+1) % p
    for i in range(2,k):
        ans[i] = ans[i-1]*ans[1] % p
    return ans

def getInverse(M:np.ndarray, p:int)-> np.ndarray:
    k1, k2 = M.shape
    assert k1 == k2


    pass

class RSCode:    



    pass


if __name__=="__main__":
    # coder = rs.RSCoder(20000,13000)
    # c = coder.encode("Hello, world!")
    # print(c)
    # print(type(c))
    # r = "\0"*3 + c[3:]
    # s = coder.decode(r)
    # print(s)
    a = 4
    c = inv_element_mod(a,primeNum)
    print(a)
    print(c)
    print(a*c % primeNum)
    
    v = getVMatrix(3,4,5)
    print(v)
    pass
