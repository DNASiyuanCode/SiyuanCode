from numpy.lib.utils import deprecate
from . import Reader, trie, Unit, Writer, ErasureCode, SafeHashAlgo, timer
from .timer import Timer
import json
import numpy as np

class BioSys1:
    def __init__(
            self,
            invalid_strand_path = "data/invalid.json",
            dna_digits = 4,
            block_len = 50,
            hash_length = 3,
            dna_length = 280,
            index_length = 2,
            file_length = 100000000,
            k = 10,
            n = 14,
    ) -> None:
        with Timer("init"):
            # Read invalid strands
            with open(invalid_strand_path) as f:
                self.invalid = json.load(f)
                print(self.invalid)

            # Build a trie
            t = trie.Trie(dna_digits)
            for inv in self.invalid:
                t.addString(inv)
            t.calculateFail()
            t.calculatePress()
            t.calculateDp(dna_length + 2)

            self.trie = t
            # Record other parameters
            self.ec = ErasureCode.ErasureCode(ErasureCode.ECparam(k = k, n = n))
            self.block_len = block_len
            self.hash_length = hash_length
            self.dna_length = dna_length
            self.index_length = index_length
            self.file_length = file_length


    def encode_file(self,
                    filename = "data/hamlet.txt",
                    dnafilename = "data/dna.json"):

        with Timer("Read Data"):
            data = reader.Read01toBigNum(filename, blocksize = self.block_len).readAll()

        list_file = encode(self, data)
        print(len(list_file))

        with Timer("Store DNA"):
            with open(dnafilename, "w") as f:
                json.dump(list_file, f)


    def encode(self, binaryData):

        # Erasure code
        with Timer("Erasure Coding"):
            dataEC = self.ec.encode(binaryData)

        list_file = []

        with Timer("DNA Generation"):
            for i in range(dataEC.shape[0]):
                # Read data
                Data = dataEC[i].tolist()

                # Add index
                DataWithIndex = SafeHashAlgo.indexPut(Data, i, self.Index_length)

                # Add signature
                DataWithSig = SafeHashAlgo.hashPut(DataWithIndex, self.HashLength)
                NumWithSig = Unit.list_to_int(DataWithSig)

                # To DNA
                DNA = self.t.getStr(NumWithSig+1, self.DNA_length)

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

        return list_file

    def decodeFile(self,
                   filename = "data/hamlet2.txt",
                   dnafilename = "data/dna.json"):
        with Timer("Read DNA"):
            with open(dnafilename) as f:
                list_file = json.load(f)
        data = self.decode(list_file)

        with Timer("Output File"):
            writer = Writer.Write01fromBytes(filename, self.block_len)
            for i in range(data.shape[0]):
                # print(bytes(map_file[i]).decode(),end="")
                # print(data[i])
                datai = data[i]
                # datai = datai[datai != 0]
                datai = datai[: self.FileLength - i * self.block_len]
                writer.writeBytes(bytes(datai))

    def decode(self, list_file):
        block_len = self.block_len
        HashLength = self.HashLength
        DNA_length = self.DNA_length
        Index_length = self.Index_length

        t = self.t

        map_file = [None]*len(list_file)

        with Timer("DNA Degeneration"):

            for i in range(len(list_file)):
                # Reproduce data
                DNA = list_file[i]
                if DNA == None: continue

                # To binary from DNA
                NumWithSig = t.getIndex(DNA)
                if NumWithSig is None: continue
                NumWithSig = NumWithSig -1
                try:
                    DataWithSig = Unit.int_to_list(NumWithSig,block_len+HashLength+Index_length)
                except OverflowError:
                    continue
                # Remove signiture
                DataWithIndex = SafeHashAlgo.hashRemove(DataWithSig, HashLength)
                DataWithSig2 = SafeHashAlgo.hashPut(DataWithIndex, HashLength)
                if (DataWithSig != DataWithSig2):
                    list_file[i] = None
                    continue

                # Remove index
                index, Data = SafeHashAlgo.indexRemove(DataWithIndex, Index_length)

                # # print(DataWithSig)
                # # print(DataWithSig2)
                # print(index, Data)
                # print()
                map_file[index] = Data

            for i in range(len(map_file)):
                if map_file[i] is None:
                    map_file[i] = [0] * block_len

        with Timer("Erasure Coding Checks"):
            dataEC = np.array(map_file,dtype=np.uint8)
            data = self.ec.decode(dataEC)

        print(data)
        return data
