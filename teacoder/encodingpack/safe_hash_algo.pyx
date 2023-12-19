import hashlib
from . import unit


def hashPut(Data: list, length: int):
    a = hashlib.sha1(bytes(Data))
    _SHA = list(a.digest())[:length]
    return Data+_SHA


def hashRemove(Data: list, length: int):
    return Data[:-length]


def hashExamine(Data: list, length: int):
    d = Data[length:]
    d2 = hashPut(d, length)
    return d2 == Data


def indexPut(Data: list, index: int, length: int):
    a = unit.int_to_list(index, length)
    return a + Data


def indexRemove(Data: list, length: int):
    index = unit.list_to_int(Data[:length])
    return index, Data[length:]


if __name__ == "__main__":
    print(hashPut([48, 49, 50], 6))
