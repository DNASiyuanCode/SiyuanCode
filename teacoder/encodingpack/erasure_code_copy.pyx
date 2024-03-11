import reedsolo as rss  # type: ignore
import numpy as np  # type: ignore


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

    def encode(self, filelist: np.ndarray) -> np.ndarray:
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

    def erasure_decode(self, filelist: np.ndarray, nonelist: list) -> np.ndarray:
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
