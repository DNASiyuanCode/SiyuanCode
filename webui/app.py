from typing import cast
from fastapi import FastAPI, Request, File, UploadFile
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import sys
sys.path.insert(0, "..")
from triencoder.encodingpack.dna_seq import BioSys1
from triencoder.encodingpack import unit
from triencoder.encodingpack.reader import bytes_to_nparray
from triencoder.simulator.Overall import calculate_acc_list

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("index.jinja2", {'request': request})


@app.post("/api/do")
async def do_encoding(file: UploadFile = File(...)):
    contents = await file.read()

    if type(contents) == str:
        contents = bytes(cast(str, contents), "utf-8")
    else:
        contents = cast(bytes, contents)

    k = 121  # the block_size
    k = 50  # the block_size
    data = bytes_to_nparray(contents, k)

    bs = BioSys1(block_len = k,
                 file_length=len(contents),
                 invalid_strand_path="../data/invalid.json")
    list_file = bs.encode(data)

    list_file = [ {
        'strand': strand,
        'error_rates': [1 - x for x in calculate_acc_list(strand)]
    } for strand in list_file ]

    return {'file_size': len(contents),
            'file_content': str(contents, "utf-8"),
            'dna': list_file}
