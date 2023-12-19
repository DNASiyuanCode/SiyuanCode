"""Unit
"""


class Unit:

    def __init__(self, base: int) -> None:
        self.base = base  # base of the number

    def data_to_num(self, Data: list) -> int:
        """[summary]

        Args:
            Data (list): [description]

        Returns:
            int: [description]
        """
        length = len(Data)
        ans = 0
        for i in range(length - 1, -1, -1):
            ans = ans * self.base + Data[i]
        return ans

    def num_to_data(self, Num: int, length: int) -> list:
        """[summary]

        Args:
            Num (int): [description]
            length (int): [description]

        Returns:
            list: [description]
        """
        Data = []
        num = Num
        for i in range(length):
            Data.append(num % self.base)
            num = num // self.base
        # Data.reverse()

        return Data


def byte_to_int(
    DataStr: bytes) -> int: return int.from_bytes(DataStr, "little")


def int_to_byte(
    Num: int, length: int) -> list: return list(int.to_bytes(Num, length, 'little'))


def list_to_int(
    DataStr: list) -> int: return int.from_bytes(bytes(DataStr), "little")


def int_to_list(
    Num: int, length: int) -> list: return list(int.to_bytes(Num, length, 'little'))
