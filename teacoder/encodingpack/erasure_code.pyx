import reedsolo as rss  # type: ignore
import numpy as np  # type: ignore
import multiprocessing
from multiprocessing import Pipe
multiprocessing .set_start_method('fork', force=True)
num_workers:int = 8

class ECparam:
    def __init__(self, k=13, n=20) -> None:
        self.type = "RS Simple"
        self.k = k
        self.n = n


class ErasureCode:

    def __init__(self, param=ECparam()) -> None:
        self.param = param
        if self.param.type == "RS Simple":
            # self.coder = rs.RSCoder(self.param.n,self.param.k)
            self.coder = rss.RSCodec(self.param.n - self.param.k)

    def sub_encode(self, flist, return_list):
        # print("Start EC sub_encode")
        ans = []
        #print(flist.shape)

        for i in range(flist.shape[0]):
            partlist = []
            for j in range(0, flist.shape[1], self.param.k):
                partlist += self.coder.encode(flist[i, j:j+self.param.k]
                                              .tobytes())
            ans.append(partlist)
        #print(np.array(ans, dtype=np.uint8).shape)
        return_list.put(ans)

    def encode(self, filelist: np.ndarray) -> np.ndarray:
        """Encode the given matrix

        Each row in the input matrix presents an chunked DNA strand.
        The function will generate `N-K` strands for each K strands.

        Returns a matrix, in which each row is a DNA strand.
        Some of the strands are original data, the others are generated
        for error correction.
        """
        # print("Start EC encode")
        # Duplicate and transpose
        flist = np.array(filelist, dtype=np.uint8).T
        #print(flist.shape)
        my_argv = []
        my_process = []
        for i in range(num_workers):
            my_argv.append(
                [
                    flist[ ((flist.shape[0]-1)//num_workers+1) * i : ((flist.shape[0]-1)//num_workers+1) *(i+1) ],
                    multiprocessing.Queue(),
                ]
            )
            my_process.append(multiprocessing.Process(target=self.sub_encode, args=(my_argv[i][0], my_argv[i][1]) ) )
            my_process[i].start()
            # print("End EC encode")
        ans = []
        for i in range(num_workers):
            tmp = my_argv[i][1].get()
            ans.extend(tmp)
            my_process[i].join()
        #print(np.array(ans, dtype=np.uint8).shape)
        return np.array(ans, dtype=np.uint8).T


    def slow_encode(self, filelist: np.ndarray) -> np.ndarray:
        """Encode the given matrix

        Each row in the input matrix presents an chunked DNA strand.
        The function will generate `N-K` strands for each K strands.

        Returns a matrix, in which each row is a DNA strand.
        Some of the strands are original data, the others are generated
        for error correction.
        """

        # Duplicate and transpose
        flist = np.array(filelist, dtype=np.uint8).T

        ans = []
        for i in range(flist.shape[0]):
            partlist = []
            for j in range(0, flist.shape[1], self.param.k):
                partlist += self.coder.encode(flist[i, j:j+self.param.k]
                                              .tobytes())
            ans.append(partlist)

        return np.array(ans, dtype=np.uint8).T

    def decode(self, filelist: np.ndarray) -> np.ndarray:
        """Decode the given matrix

        Reverse operation of the encode.
        """
        flist = np.array(filelist, dtype=np.uint8).T
        ans = []
        for i in range(flist.shape[0]):
            partlist = []
            for j in range(0, flist.shape[1], self.param.n):
                partlist += self.coder.decode(flist[i, j:j+self.param.n]
                                              .tobytes())[0]

            ans.append(partlist)

        return np.array(ans, dtype=np.uint8).T

    def sub_erasure_decode(self, flist, return_list, nonelist):
        ans = []
        for i in range(flist.shape[0]):
            partlist = []
            for j in range(0, flist.shape[1], self.param.n):
                partlist += self.coder.decode(
                    flist[i, j:j+self.param.n].tobytes(),
                    erase_pos=nonelist[j//self.param.n],
                    only_erasures=True,
                )[0]

            ans.append(partlist)
        return_list.put(ans)        


    def erasure_decode(self, filelist: np.ndarray, nonelist: list) -> np.ndarray:
        """Decode the given matrix

        Reverse operation of the encode.
        """

        flist = np.array(filelist, dtype=np.uint8).T
        my_argv = []
        my_process = []
        #print("Mult Start")
        for i in range(num_workers):
            my_argv.append(
                [
                    flist[ ((flist.shape[0]-1)//num_workers+1) * i : ((flist.shape[0]-1)//num_workers+1) *(i+1) ],
                    multiprocessing.Queue(),
                    nonelist,
                ]
            )
            my_process.append(multiprocessing.Process(target=self.sub_erasure_decode, args=(my_argv[i][0], my_argv[i][1], my_argv[i][2]) ) )
            my_process[i].start()
        ans = []
        for i in range(num_workers):
            tmp = my_argv[i][1].get()
            ans.extend(tmp)
            my_process[i].join()
        return np.array(ans, dtype=np.uint8).T

    def slow_erasure_decode(self, filelist: np.ndarray, nonelist: list) -> np.ndarray:
        """Decode the given matrix

        Reverse operation of the encode.
        """
        flist = np.array(filelist, dtype=np.uint8).T
        ans = []
        for i in range(flist.shape[0]):
            partlist = []
            for j in range(0, flist.shape[1], self.param.n):
                partlist += self.coder.decode(
                    flist[i, j:j+self.param.n].tobytes(),
                    erase_pos=nonelist[j//self.param.n],
                    only_erasures=True,
                )[0]

            ans.append(partlist)

        return np.array(ans, dtype=np.uint8).T
