# PEAR-ed fastq file (after sequencing) -> json file
import json
import teacoder.encodingpack.utils as utils
with open("./tests/scratch/sample7z/true.fastq.assembled.fastq", "r") as f1:
    data = f1.read().split("\n")[1::4]
    data = [seq for seq in data if len(seq) == 170 and "N" not in seq]
    print([seq for seq in data if "N" in seq])
    data_inv = [utils.inv(seq) for seq in data]
    data_all = data + data_inv
    with open("./tests/scratch/sample7z/sample3.7z.json", "w") as f2:
        pass
        json.dump(data_all, f2, indent=2)
    pass