import encodingpack
import os
filename1 = "data/hamlet.txt"
filename2 = filename1+".decode"

stats = os.stat(filename1)
print('Size of file is', stats.st_size, 'bytes')

bs = encodingpack.DNAseq.BioSys1(FileLength=stats.st_size,DNA_length=500,block_len=121,HashLength=1,k=100,n=101,)

bs.encode(filename=filename1)
bs.decode(filename=filename2)
cmd = "diff %s %s"%(filename1,filename2)
print(cmd)
os.system(cmd)