from typing import Optional
from fastapi import FastAPI, Request, File, UploadFile
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import numpy as np

import sys
sys.path.insert(0, "..")
from triencoder.encodingpack.dna_seq import BioSys1

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("index.jinja2", {'request': request})

@app.post("/api/do")
async def do_encoding(file: UploadFile = File(...)):
    contents = await file.read()
    print((contents).decode("utf-8"))

    data_str = contents
    k = 121 # the block_len
    # Chunk the data per block_len
    chunked = [data_str[i:i+k] for i in range(0, len(data_str), k)]
    data = np.array(chunked, dtype = np.uint8)

    bs = BioSys1(block_len = k, file_length=len(data_str), invalid_strand_path="../data/invalid.json")
    list_file = bs.encode(data)

    return {'file_size': len(contents), 'dna': list_file}
