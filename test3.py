# Initialization
from reedsolo import RSCodec
rsc = RSCodec(10)  # 10 ecc symbols

# Encoding
rsc.encode([1,2,3,4])
rsc.encode(bytearray([1,2,3,4]))
a = rsc.encode(b'hello1world')
b = rsc.decode(b'heYYo world\xed%T\xc4\xfd\xfd\x89\xf3\xa8\xaa')[0]
c = rsc.decode(b'heXlo worXd\xed%T\xc4\xfdX\x89\xf3\xa8\xaa')[0]     # 3 errors
d = rsc.decode(b'hYXXo worXd\xed%T\xc4\xfdX\x89\xf3\xa8\xaa')[0]     # 5 errors
print(a)
print(b)
print(c)
print(d)
print(len(a))
print(list(a))