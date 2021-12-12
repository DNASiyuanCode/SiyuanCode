from numpy.lib.utils import deprecate
from . import Reader,trie,Unit,Writer,ErasureCode,SafeHashAlgo
import json
import numpy as np
import time

class BioSys1:
    def __init__(
            self, 
            invalidPath = "data/invalid.json",
            dnaDigits = 4,
            block_len = 50,
            HashLength = 3,
            DNA_length = 280,
            Index_length = 2,
            FileLength = 100000000,
            k = 10,
            n = 14,
    ) -> None:
        self.time = time.time()
        f = open(invalidPath)
        self.invalid = json.load(f)
        print(self.invalid)
        f.close()
        t = trie.Trie(dnaDigits)
        for inv in self.invalid:
            t.addString(inv)
        t.calculateFail()
        t.calculatePress()
        t.calculateDp(DNA_length+2)
        self.t = t
        self.ec = ErasureCode.ErasureCode(ErasureCode.ECparam(k=k,n=n))
        self.block_len = block_len
        self.HashLength = HashLength
        self.DNA_length = DNA_length
        self.Index_length = Index_length
        self.FileLength = FileLength
        print("init",time.time()-self.time)

    def encode(
            self,
            filename = "data/hamlet.txt",
            dnafilename = "data/dna.json",
    ):
        block_len = self.block_len
        HashLength = self.HashLength
        DNA_length = self.DNA_length
        Index_length = self.Index_length
        
        # Erasure code
        self.time = time.time()
        reader = Reader.Read01toBigNum(filename,blocksize=block_len)
        data = reader.readAll()
        print("input file",time.time()-self.time)
        print(data)

        self.time = time.time()
        dataEC = self.ec.encode(data)
        print("EC",time.time()-self.time)

        t = self.t

        list_file = []
        map_file = {}

        self.time = time.time()
        for i in range(dataEC.shape[0]):
            # Read data
            Data = dataEC[i].tolist()

            # Add index
            DataWithIndex = SafeHashAlgo.indexPut(Data,i,Index_length)
            
            # Add signiture
            DataWithSig = SafeHashAlgo.hashPut(DataWithIndex,HashLength)
            NumWithSig = Unit.list_to_int(DataWithSig)
            
            # To DNA
            DNA = t.getStr(NumWithSig+1,DNA_length)
            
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

        print("DNA gen",time.time()-self.time)
        print(len(list_file))

        self.time = time.time()
        f = open(dnafilename,"w")
        json.dump(list_file,f)
        f.close()
        print("Store DNA",time.time()-self.time)

    def decode(
            self,
            filename = "data/hamlet2.txt",
            dnafilename = "data/dna.json",
    ):
        block_len = self.block_len
        HashLength = self.HashLength
        DNA_length = self.DNA_length
        Index_length = self.Index_length

        t = self.t

        self.time = time.time()
        f = open(dnafilename)
        list_file = json.load(f)
        f.close()
        print("Read DNA",time.time()-self.time)

        
        self.time = time.time()
        map_file = [None]*len(list_file)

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

        print("DNA gen",time.time()-self.time)
        self.time = time.time()
        dataEC = np.array(map_file,dtype=np.uint8)
        data = self.ec.decode(dataEC)
        print("EC",time.time()-self.time)
        print(data)
        self.time = time.time()
        writer = Writer.Write01fromBytes(filename,block_len)
        for i in range(data.shape[0]):
            # print(bytes(map_file[i]).decode(),end="")
            # print(data[i])
            datai = data[i]
            # datai = datai[datai != 0]
            datai = datai[:self.FileLength-i*block_len]
            writer.writeBytes(bytes(datai))        
        print("output file",time.time()-self.time)




class BioSys1_without_EC:
    def __init__(
            self, 
            invalidPath = "data/invalid.json",
            dnaDigits = 4,
            block_len = 50,
            HashLength = 3,
            DNA_length = 280,
            Index_length = 2,
            FileLength = 100000000,
            k = 10,
            n = 14,
    ) -> None:
        self.time = time.time()
        f = open(invalidPath)
        self.invalid = json.load(f)
        print(self.invalid)
        f.close()
        t = trie.Trie(dnaDigits)
        for inv in self.invalid:
            t.addString(inv)
        t.calculateFail()
        t.calculatePress()
        t.calculateDp(DNA_length+2)
        self.t = t
        self.ec = ErasureCode.ErasureCode(ErasureCode.ECparam(k=k,n=n))
        self.block_len = block_len
        self.HashLength = HashLength
        self.DNA_length = DNA_length
        self.Index_length = Index_length
        self.FileLength = FileLength
        print("init",time.time()-self.time)

    def encode(
            self,
            filename = "data/hamlet.txt",
            dnafilename = "data/dna.json",
    ):
        block_len = self.block_len
        HashLength = self.HashLength
        DNA_length = self.DNA_length
        Index_length = self.Index_length
        
        # Erasure code
        self.time = time.time()
        reader = Reader.Read01toBigNum(filename,blocksize=block_len)
        data = reader.readAll()
        print("input file",time.time()-self.time)
        print(data)

        self.time = time.time()
        dataEC = self.ec.encode(data)
        print("EC",time.time()-self.time)

        t = self.t

        list_file = []
        map_file = {}

        self.time = time.time()
        for i in range(dataEC.shape[0]):
            # Read data
            Data = dataEC[i].tolist()

            # Add index
            DataWithIndex = SafeHashAlgo.indexPut(Data,i,Index_length)
            
            # Add signiture
            DataWithSig = SafeHashAlgo.hashPut(DataWithIndex,HashLength)
            NumWithSig = Unit.list_to_int(DataWithSig)
            
            # To DNA
            DNA = t.getStr(NumWithSig+1,DNA_length)
            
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

        print("DNA gen",time.time()-self.time)
        print(len(list_file))

        self.time = time.time()
        f = open(dnafilename,"w")
        json.dump(list_file,f)
        f.close()
        print("Store DNA",time.time()-self.time)

    def decode(
            self,
            filename = "data/hamlet2.txt",
            dnafilename = "data/dna.json",
    ):
        block_len = self.block_len
        HashLength = self.HashLength
        DNA_length = self.DNA_length
        Index_length = self.Index_length

        t = self.t

        self.time = time.time()
        f = open(dnafilename)
        list_file = json.load(f)
        f.close()
        print("Read DNA",time.time()-self.time)

        
        self.time = time.time()
        map_file = [None]*len(list_file)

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

        print("DNA gen",time.time()-self.time)
        self.time = time.time()
        dataEC = np.array(map_file,dtype=np.uint8)
        data = self.ec.decode(dataEC)
        print("EC",time.time()-self.time)
        print(data)
        self.time = time.time()
        writer = Writer.Write01fromBytes(filename,block_len)
        for i in range(data.shape[0]):
            # print(bytes(map_file[i]).decode(),end="")
            # print(data[i])
            datai = data[i]
            # datai = datai[datai != 0]
            datai = datai[:self.FileLength-i*block_len]
            writer.writeBytes(bytes(datai))        
        print("output file",time.time()-self.time)

