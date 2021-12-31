import encodingpack as ep
import numpy as np  # type: ignore

a = ep.Reader.Read01toBigNum("hamlet.txt", blocksize=10)
e = ep.ErasureCode.ErasureCode()
b = a.readAll()
print(b)
c = e.encode(b)
d = e.decode(c)
print(c)
print(d)
print(np.array_equal(b, d))
# for i in b.T:
#     print(i)
