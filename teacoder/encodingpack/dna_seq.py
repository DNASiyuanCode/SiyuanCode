import json
import numpy as np  # type: ignore

from teacoder.encodingpack import trie, unit, safe_hash_algo
from teacoder.encodingpack.erasure_code import ErasureCode, ECparam
from teacoder.encodingpack.reader import Read01toBigNum
from teacoder.encodingpack.writer import Write01fromBytes
from teacoder.encodingpack.timer import Timer
from teacoder.encodingpack import primer_trie as ptrie


class BioSys1:
    def __init__(
            self,
            invalid_strand_path="data/invalid.json",
            dna_digits=4,
            block_len=50,
            hash_length=3,
            dna_length=280,
            index_length=2,
            file_length=100000000,
            k=10,
            n=14,
    ) -> None:
        with Timer("init"):
            # Read invalid strands
            with open(invalid_strand_path) as f:
                self.invalid = json.load(f)
                # print(self.invalid)

            # Build a trie
            t = trie.Trie(dna_digits)
            for inv in self.invalid:
                t.add_strand(trie.Trie.list_to_strand(inv))
            t.calculateFail()
            t.calculatePress()
            t.calculateInvalid()
            t.calculateDp(dna_length + 2)

            self.trie = t
            # Record other parameters
            self.ec = ErasureCode(ECparam(k=k, n=n))
            self.block_len = block_len
            self.hash_length = hash_length
            self.dna_length = dna_length
            self.index_length = index_length
            self.file_length = file_length

    def shrink_dna_length(self):
        all_block_length = self.block_len + self.hash_length +\
            self.index_length
        a = 256**(all_block_length) - 1
        new_dna_len = 0
        while self.trie.dp[(new_dna_len, self.trie.root)] < a:
            new_dna_len += 1
        print("- dna length: ", new_dna_len)
        self.dna_length = new_dna_len
        tmp = (self.file_length - 1) // self.block_len + 1
        self.strand_number = (
            ((tmp - 1) // (self.ec.param.k) + 1)
            * (self.ec.param.n - self.ec.param.k)
            + tmp
        )

    def encode_file(self,
                    filename="data/hamlet.txt",
                    dnafilename="data/dna.json",
                    indent=0):

        with Timer("Read Data"):
            data = Read01toBigNum(filename, blocksize=self.block_len).readAll()
            # with open(filename, "rb") as f:
            #     data = f.read()
            # # Chunk the data into blocks.
            # k = self.block_len
            # data = [list(data[i:i+k]) for i in range(0, len(data), k)]
            # # Transfer to np.array
            # data = np.array(data, dtype = np.uint8)
            # print(data)

        list_file = self.encode(data)
        print("# strands: ", len(list_file))
        print(self.strand_number)
        with Timer("Store DNA"):
            with open(dnafilename, "w") as f:
                json.dump(list_file, f, indent=indent)

    def encode(self, binaryData):

        # Erasure code
        with Timer("Erasure Coding"):
            dataEC = self.ec.encode(binaryData)
            # dataEC = binaryData

        list_file = []

        with Timer("DNA Generation"):
            for i in range(dataEC.shape[0]):
                # Read data
                Data = dataEC[i].tolist()

                # Add index
                DataWithIndex = safe_hash_algo.indexPut(
                    Data, i, self.index_length)

                # Add signature
                DataWithSig = safe_hash_algo.hashPut(
                    DataWithIndex, self.hash_length)
                # DataWithSig = DataWithIndex
                
                NumWithSig = unit.list_to_int(DataWithSig)

                # To DNA
                DNA = self.trie.get_strand(NumWithSig, self.dna_length)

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

    def decode_file(self, filename="data/hamlet2.txt",
                    dnafilename="data/dna.json"):
        with Timer("Read DNA"):
            with open(dnafilename) as f:
                list_file = json.load(f)
        data = self.decode(list_file)

        with Timer("Output File"):
            writer = Write01fromBytes(filename, self.block_len)
            for i in range(data.shape[0]):
                # print(bytes(map_file[i]).decode(),end="")
                # print(data[i])
                datai = data[i]
                # datai = datai[datai != 0]
                datai = datai[: self.file_length - i * self.block_len]
                writer.writeBytes(bytes(datai))

    def decode(self, list_file):
        block_len = self.block_len
        HashLength = self.hash_length
        Index_length = self.index_length

        t = self.trie

        map_file = [None]*self.strand_number

        with Timer("DNA Degeneration"):

            for i in range(len(list_file)):
                # Reproduce data
                DNA = list_file[i]
                if DNA is None:
                    continue

                # To binary from DNA
                NumWithSig = t.get_index(DNA)
                if NumWithSig is None:
                    continue
                NumWithSig = NumWithSig
                try:
                    DataWithSig = unit.int_to_list(
                        NumWithSig, block_len + HashLength + Index_length)
                except OverflowError:
                    continue
                # Remove signiture
                DataWithIndex = safe_hash_algo.hashRemove(
                    DataWithSig, HashLength)
                DataWithSig2 = safe_hash_algo.hashPut(
                    DataWithIndex, HashLength)
                if (DataWithSig != DataWithSig2):
                    list_file[i] = None
                    continue

                # Remove index
                index, Data = safe_hash_algo.indexRemove(
                    DataWithIndex, Index_length)

                # # print(DataWithSig)
                # # print(DataWithSig2)
                # print(index, Data)
                # print()
                map_file[index] = Data

            for i in range(len(map_file)):
                if map_file[i] is None:
                    map_file[i] = [0] * block_len

        with Timer("Erasure Coding Checks"):
            dataEC = np.array(map_file, dtype=np.uint8)
            data = self.ec.decode(dataEC)

        # print(data)
        return data


class BioSys2:
    def __init__(
            self,
            invalid_strand_path="data/invalid_primer.json",
            dna_digits=4,
            block_len=50,
            hash_length=3,
            dna_length=280,
            index_length=2,
            file_length=100000000,
            k=10,
            n=14,
            primer_l="",
            primer_r="",
            primer_lib="data/primer.json"
    ) -> None:
        with Timer("init"):
            # Read invalid strands
            with open(invalid_strand_path) as f:
                self.invalid = json.load(f)
                # print(self.invalid)

            # Build a trie
            t = ptrie.Trie(dna_digits, primer_l=primer_l, primer_r=primer_r)
            for inv in self.invalid:
                t.add_strand(ptrie.Trie.list_to_strand(inv))
            t.calculateFail()
            t.calculatePress()
            t.calculateInvalid()
            t.calculateDp(dna_length + 2)

            self.trie = t
            # Record other parameters
            self.ec = ErasureCode(ECparam(k=k, n=n))
            self.block_len = block_len
            self.hash_length = hash_length
            self.dna_length = dna_length
            self.index_length = index_length
            self.file_length = file_length

    def shrink_dna_length(self):
        now = self.trie.root
        for item in self.trie.primer_l_list:
            now = now.press[item]
            if not now.valid:
                print("invalid primer left")

        all_block_length = self.block_len + self.hash_length +\
            self.index_length
        a = 256**(all_block_length) - 1
        new_dna_len = 0
        while self.trie.dp[(new_dna_len, now)] < a:
            new_dna_len += 1
            # print(new_dna_len,self.trie.dp[(new_dna_len, now)])
        print("- dna length: ", new_dna_len)
        self.dna_length = new_dna_len
        tmp = (self.file_length - 1) // self.block_len + 1
        self.strand_number = (
            ((tmp - 1) // (self.ec.param.k) + 1)
            * (self.ec.param.n - self.ec.param.k)
            + tmp
        )

    def encode_file(self,
                    filename="data/hamlet.txt",
                    dnafilename="data/dna.json",
                    indent=0):

        with Timer("Read Data"):
            data = Read01toBigNum(filename, blocksize=self.block_len).readAll()
            # with open(filename, "rb") as f:
            #     data = f.read()
            # # Chunk the data into blocks.
            # k = self.block_len
            # data = [list(data[i:i+k]) for i in range(0, len(data), k)]
            # # Transfer to np.array
            # data = np.array(data, dtype = np.uint8)
            # print(data)

        list_file = self.encode(data)
        print("# strands: ", len(list_file))
        print(self.strand_number)
        with Timer("Store DNA"):
            with open(dnafilename, "w") as f:
                json.dump(list_file, f, indent=indent)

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
                DataWithIndex = safe_hash_algo.indexPut(
                    Data, i, self.index_length)

                # Add signature
                DataWithSig = safe_hash_algo.hashPut(
                    DataWithIndex, self.hash_length)
                NumWithSig = unit.list_to_int(DataWithSig)

                # To DNA
                DNA = self.trie.get_strand(NumWithSig, self.dna_length)

                if DNA is None:
                    exit()

                # # Print Outputs
                # print(Data)
                # # print(Num)
                # print(len(DataWithSig))
                # print(NumWithSig)
                # print(DNA)
                # print()
                # print(NumWithSig, "->", self.trie.primer_l + DNA + self.trie.
                # primer_r)
                list_file.append(self.trie.primer_l + DNA + self.trie.primer_r)

        return list_file

    def decode_file(self, filename="data/hamlet2.txt",
                    dnafilename="data/dna.json",
                    redun=9999):
        with Timer("Read DNA"):
            with open(dnafilename) as f:
                list_file = json.load(f)
        # data = self.decode(list_file)
        data = self.erasure_decode(list_file, redundancy=redun)

        with Timer("Output File"):
            writer = Write01fromBytes(filename, self.block_len)
            for i in range(data.shape[0]):
                # print(bytes(map_file[i]).decode(),end="")
                # print(data[i])
                datai = data[i]
                # datai = datai[datai != 0]
                datai = datai[: self.file_length - i * self.block_len]
                writer.writeBytes(bytes(datai))

    def decode(self, list_file):
        block_len = self.block_len
        HashLength = self.hash_length
        Index_length = self.index_length

        t = self.trie

        map_file = [None]*self.strand_number

        with Timer("DNA Degeneration"):

            for i in range(len(list_file)):
                # Reproduce data
                DNA = list_file[i]
                if DNA is None:
                    continue

                # To binary from DNA
                # print(DNA[len(self.trie.primer_l):-len(self.trie.primer_r)])
                NumWithSig = t.get_index(
                    DNA[len(self.trie.primer_l):
                        len(DNA)-len(self.trie.primer_r)])
                if NumWithSig is None:
                    continue
                NumWithSig = NumWithSig
                try:
                    DataWithSig = unit.int_to_list(
                        NumWithSig, block_len + HashLength + Index_length)
                except OverflowError:
                    continue
                # Remove signiture
                DataWithIndex = safe_hash_algo.hashRemove(
                    DataWithSig, HashLength)
                DataWithSig2 = safe_hash_algo.hashPut(
                    DataWithIndex, HashLength)
                if (DataWithSig != DataWithSig2):
                    list_file[i] = None
                    continue

                # Remove index
                index, Data = safe_hash_algo.indexRemove(
                    DataWithIndex, Index_length)

                # print(DNA, "->", NumWithSig)
                # # print(DataWithSig)
                # # print(DataWithSig2)
                # print(index, Data)
                # print()
                map_file[index] = Data

            for i in range(len(map_file)):
                if map_file[i] is None:
                    map_file[i] = [0] * block_len

        with Timer("Erasure Coding Checks"):
            dataEC = np.array(map_file, dtype=np.uint8)
            data = self.ec.decode(dataEC)

        # print(data)
        return data

    def erasure_decode(self, list_file, redundancy=999):
        block_len = self.block_len
        HashLength = self.hash_length
        Index_length = self.index_length

        t = self.trie

        map_file = [None]*self.strand_number

        with Timer("DNA Degeneration"):

            for i in range(len(list_file)):
                # Reproduce data
                DNA = list_file[i]
                if DNA is None:
                    continue

                # To binary from DNA
                # print(DNA[len(self.trie.primer_l):-len(self.trie.primer_r)])
                try:
                    NumWithSig = t.get_index(
                        DNA[len(self.trie.primer_l):
                            len(DNA)-len(self.trie.primer_r)])
                except ptrie.InvalidStrandException:
                    continue
                if NumWithSig is None:
                    continue
                NumWithSig = NumWithSig
                try:
                    DataWithSig = unit.int_to_list(
                        NumWithSig, block_len + HashLength + Index_length)
                except OverflowError:
                    continue
                # Remove signiture
                DataWithIndex = safe_hash_algo.hashRemove(
                    DataWithSig, HashLength)
                DataWithSig2 = safe_hash_algo.hashPut(
                    DataWithIndex, HashLength)
                if (DataWithSig != DataWithSig2):
                    list_file[i] = None
                    continue

                # Remove index
                index, Data = safe_hash_algo.indexRemove(
                    DataWithIndex, Index_length)

                # print(DNA, "->", NumWithSig)
                # # print(DataWithSig)
                # # print(DataWithSig2)
                # print(index, Data)
                # print()
                
                # if map_file[index] is None and index % self.ec.param.n - self.ec.param.k <= redundancy:
                #     map_file[index] = Data

                tmp = (self.strand_number-1) // self.ec.param.n + 1

                if tmp - 1 == index // self.ec.param.n:
                    size_of_this_block = (self.strand_number - 1) % self.ec.param.n + 1
                else:
                    size_of_this_block = self.ec.param.n
                size_of_this_block2 = size_of_this_block - (self.ec.param.n - self.ec.param.k) + redundancy

                if map_file[index] is None and index % self.ec.param.n < size_of_this_block2:
                    map_file[index] = Data
            # erasure_pos = [[]] * ((self.strand_number - 1) // self.ec.param.n + 1)
            erasure_pos = [[] for i in range(((self.strand_number - 1) // self.ec.param.n + 1))]
            for i in range(len(map_file)):
                if map_file[i] is None:
                    map_file[i] = [0] * block_len
                    erasure_pos[i // self.ec.param.n].append(i % self.ec.param.n)
                    # print(i)
            # print(erasure_pos)

        with Timer("Erasure Coding Checks"):
            dataEC = np.array(map_file, dtype=np.uint8)
            data = self.ec.erasure_decode(dataEC, nonelist=erasure_pos)

        # print(data)
        return data
