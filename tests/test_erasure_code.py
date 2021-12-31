#!/bin/python3

import triencoder.encodingpack.erasure_code as ec
import reedsolo as rss  # type: ignore
import numpy as np  # type: ignore


def XXtest_code():

    for i in range(250):
        _times = 3
        coder = rss.RSCodec(7 * _times)
        c = coder.encode(("0135024513402" * _times).encode())
        # print(len(c))
        print(c)
        c[0:3*_times] = [0] * (3 * _times)
        s = coder.decode(c)
        print(s)
        # print(s)
        assert 0


def test_erasure_coding():

    plain = np.array([list("01234"), list("56789")],
                     dtype=np.uint8)

    e = ec.ErasureCode()
    # encode
    res = e.encode(plain)
    # then decode
    recovered = e.decode(res)
    # finally, compare
    assert np.array_equal(recovered, plain)
