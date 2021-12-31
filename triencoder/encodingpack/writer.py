from . import unit


class Write01fromBytes:

    def __init__(self, filename: str, blocksize: int) -> None:
        """[summary]

        Args:
            filename (str): [description]
            blocksize (int): [description]
        """
        self.filename = filename
        self.file = open(filename, "wb")
        self.blocksize = blocksize
        self.u = unit.Unit(256)

    def writeBytes(self, data):
        self.file.write(data)
