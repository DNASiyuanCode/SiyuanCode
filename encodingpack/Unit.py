class Unit:

    def __init__(self, k: int) -> None:
        """[summary]

        Args:
            k (int): [description]
        """
        self.k = k
    def DataToNum(self, Data: list) -> int:
        """[summary]

        Args:
            Data (list): [description]

        Returns:
            int: [description]
        """
        k = self.k
        length = len(Data)
        ans = 0
        for i in range(length-1,-1,-1):
            ans = ans * k + Data[i]
        return ans

    def NumToData(self, Num: int, length: int) -> list:
        """[summary]

        Args:
            Num (int): [description]
            length (int): [description]

        Returns:
            list: [description]
        """
        k = self.k
        Data = []
        num = Num
        for i in range(length):
            Data.append(num % k)
            num = num // k
        # Data.reverse()
        return Data

def byte_to_int(DataStr:bytes)-> int:
    Num = int.from_bytes(DataStr, "little")
    return Num
def int_to_byte(Num:int,length:int)-> list:
    DataStr = int.to_bytes(Num,length,'little')
    return DataStr
def list_to_int(DataStr:list)-> int:
    Num = int.from_bytes(bytes(DataStr), "little")
    return Num
def int_to_list(Num:int,length:int)-> list:
    DataStr = int.to_bytes(Num,length,'little')
    return list(DataStr)


if __name__=="__main__":
    u = Unit(3)
    for i in range(3**10):
        data = u.NumToData(i,12)
        n = u.DataToNum(data)
        print(n,i,data)