import numpy as np # type: ignore

from . import unit

class Read01toBigNum:

    def __init__(self, filename: str, blocksize: int) -> None:
        """[summary]

        Args:
            filename (str): [description]
            blocksize (int): [description]
        """
        self.filename = filename
        self.file = open(filename,"rb")
        self.blocksize = blocksize
        self.u = unit.Unit(256)

    def readStr(self, blocksize: int = None) -> list:
        """[summary]

        Args:
            blocksize (int, optional): [description]. Defaults to None.

        Returns:
            list: [description]
        """
        if blocksize is None:
            blocksize = self.blocksize
        Data = []
        for i in range(blocksize):
            Data.append(int.from_bytes(self.file.read(1),'little'))
        if (Data[0]==0): Data = None
        print(Data)
        return Data


    def readNum(self, blocksize:int = None) -> int:
        """[summary]

        Args:
            blocksize (int, optional): [description]. Defaults to None.

        Returns:
            int: [description]
        """
        u = self.u
        Data = self.readStr(None)
        ans = u.DataToNum(Data)
        return ans

    def readBoth(self, blocksize:int = None) -> list:
        """[summary]

        Args:
            blocksize (int, optional): [description]. Defaults to None.

        Returns:
            list: [description]
        """
        if blocksize is None:
            blocksize = self.blocksize
        DataStr = self.file.read(blocksize)
        Num = unit.byte_to_int(DataStr)
        Data = list(DataStr)
        while len(Data) < blocksize: Data.append(0)
        return Data, Num

    def readAll(self, blocksize:int = None) -> list:
        if blocksize is None:
            blocksize = self.blocksize
        ans = []
        while True:
            c = self.readBoth()
            if c[1] == 0: break
            ans.append(c[0])
        return np.array(ans, dtype = np.uint8)

class ReadWithErasureCode:

    def __init__(self) -> None:
        raise NotImplementedError
        pass

if __name__ =="__main__":
    # https://www.geeksforgeeks.org/sha-in-python/
    r = Read01toBigNum("k.txt",10)
    print(r.readBoth())
    print(r.readBoth())
    print(r.readBoth())
    print(r.readBoth())
