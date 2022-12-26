import encodingpack
import random

block_len = 50
reader = encodingpack.Reader.Read01toBigNum("hamlet.txt", block_len)
writer = encodingpack.Writer.Write01fromBytes("hamlet2.txt", block_len)
HashLength = 3
DNA_length = 280
Index_length = 2

t = encodingpack.trie.Trie(4)
t.addString([0, 0])
t.addString([1, 1])
t.addString([2, 2])
t.addString([3, 3])
t.calculateFail()
t.calculatePress()
t.calculateDp(DNA_length+2)

list_file = []
map_file = {}

for i in range(400000):
    # Read data
    Data, Num = reader.readBoth()

    # Add index
    DataWithIndex = encodingpack.SafeHashAlgo.indexPut(Data, i, Index_length)

    # Add signiture
    DataWithSig = encodingpack.SafeHashAlgo.hashPut(DataWithIndex, HashLength)
    NumWithSig = encodingpack.Unit.list_to_int(DataWithSig)

    # To DNA
    DNA = t.getStr(NumWithSig+1, DNA_length)

    if Num == 0:
        break

    if DNA is None:
        exit()

    # # Print Outputs
    # print(Data)
    # # print(Num)
    # print(len(DataWithSig))
    # print(NumWithSig)
    # print(DNA)
    # print()

    list_file.append(DNA)

random.shuffle(list_file)

for i in range(len(list_file)):
    # Reproduce data
    DNA = list_file[i]

    # To binary from DNA
    NumWithSig = t.getIndex(DNA)-1
    DataWithSig = encodingpack.Unit.int_to_list(
        NumWithSig, block_len+HashLength+Index_length)

    # Remove signiture
    DataWithIndex = encodingpack.SafeHashAlgo.hashRemove(
        DataWithSig, HashLength)
    DataWithSig2 = encodingpack.SafeHashAlgo.hashPut(DataWithIndex, HashLength)
    if (DataWithSig != DataWithSig2):
        list_file[i] = None
        continue

    # Remove index
    index, Data = encodingpack.SafeHashAlgo.indexRemove(
        DataWithIndex, Index_length)

    # # print(DataWithSig)
    # # print(DataWithSig2)
    # print(index, Data)
    # print()

    map_file[index] = Data

for i in range(len(list_file)):
    # print(bytes(map_file[i]).decode(),end="")
    writer.writeBytes(bytes(map_file[i]))
