# import unireedsolomon as rs
import reedsolo as rss

import numpy as np
class ECparam:
    def __init__(self, k=13, n=20) -> None:
        self.type = "RS Simple"
        self.k = k
        self.n = n

class ErasureCode:
    def __init__(self, param = ECparam()) -> None:
        self.param:ECparam = param
        if self.param.type == "RS Simple":
            # self.coder = rs.RSCoder(self.param.n,self.param.k)
            self.coder = rss.RSCodec(self.param.n-self.param.k)
    def encode(self, filelist:np.ndarray):
        # for i in list:
        flist = np.array(filelist,dtype=np.uint8)
        flist = flist.T
        ans = []
        for i in range(flist.shape[0]):
            partlist = []
            for j in range(0,flist.shape[1],self.param.k):
                tmp = self.coder.encode( flist[i,j:j+self.param.k].tobytes() )
                # print(len(list(tmp)),list(tmp))
                partlist += tmp
            # print(len(partlist))
            ans.append(partlist)
        # print(ans)
        return np.array(ans,dtype=np.uint8).T

    def decode(self, filelist:np.ndarray):
        flist = np.array(filelist,dtype=np.uint8)
        flist = flist.T
        ans = []
        for i in range(flist.shape[0]):
            partlist = []
            for j in range(0,flist.shape[1],self.param.n):
                tmp = self.coder.decode( flist[i,j:j+self.param.n].tobytes() )[0]
                # print(len(list(tmp)),list(tmp))
                partlist += tmp
            # print(partlist)
            ans.append(partlist)
        # print(ans)
        return np.array(ans,dtype=np.uint8).T



if __name__=="__main__":
    e = ErasureCode()

    for i in range(250):
        _times = 3
        coder = rss.RSCodec(7*_times)
        c = coder.encode(("0135024513402"*_times).encode())
        # print(len(c))
        c[0:3*_times] = [0]*(3*_times)
        s = coder.decode(c)
        # print(s)