import numpy as np # type: ignore
from typing import Optional

class Read01toBigNum:

    def __init__(self, filename: str, blocksize: int) -> None:
        """Record the given filename and blocksize
        """
        self.filename = filename
        self.blocksize = blocksize

    def readAll(self) -> np.array:
        # Read the whole file
        with open(self.filename, "rb") as f:
            all_bytes = f.read()

        return bytes_to_nparray(all_bytes, self.blocksize)

def bytes_to_nparray(all_bytes: bytes, blocksize: int) -> np.array:
    """Chunk the bytes to a row of blocks."""

    res = []
    for start in range(0, len(all_bytes), blocksize):

        # Get the data block
        end = start + blocksize
        block = all_bytes[start:end]

        # Get the data and apply padding if needed
        data: list[int] = list(block)
        while len(data) < blocksize : data.append(0)

        # Add to result
        res.append(data)

    return np.array(res, dtype = np.uint8)

class ReadWithErasureCode:

    def __init__(self) -> None:
        raise NotImplementedError
        pass
