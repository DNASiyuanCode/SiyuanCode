# TriEncoder for DNA storage

TriEncoder is an efficient and flexible encoder that transforms binary data to DNA sequences so that the data can be stored in form of DNA.


## Test and development

```bash
pip install -r requirements.txt
pip install -r test_requirements.txt # for testing
pip install -r dev_requirements.txt  # for dev

pytest # run test
```

## Project structure

- `triencoder`: the main package
  - `compressionpack`: a Huffman coding is implemented
  - `encodingpack`: the main implementation of triencoder
  - `simulator`: a simulation from [MESA - MOSLA Error Simulator](https://github.com/umr-ds/mesa_dna_sim)
- `tests`: where all test files stay
- `webui`: a web interface to use the encoder/decoder

**NOTE: the simulator is publicly available but without any LICENSE! As a result, we can only use the project internally without redistribution. We'd like to contact the simulator authors for the license issue.**


## Authors

- Jiasen Li <lijiasen0921@sjtu.edu.cn>
- Mingkai Dong <mk@dong.mk>
