# Siyuan Code for DNA storage

Siyuan Code is an efficient and flexible encoder that transforms binary data to DNA sequences so that the data can be stored in form of DNA.

Advantage:

- High speed ( ~ 1MB/s on personal computer)
- Low error rate (Examined with mesa simulator)
- Customized requirements in error avoidance
- High in-vitro density 41 EB/gram (Examined with real-world in-vitro experiments) 
- Theoretical optimal information density (No waste in valid codewords)

## Preparation and Requirements

- Anaconda
- Linux (WSL or VM is also okay)
- Python 3.10 install with conda



<!-- ## Test and development

```bash
pip install -r requirements.txt
pip install -r test_requirements.txt # for testing
pip install -r dev_requirements.txt  # for dev

pytest # run test
``` -->

## Project structure

- `teacoder`: the main package
  <!-- - `compressionpack`: a Huffman coding is implemented -->
  - `encodingpack`: the main implementation of teacoder
  - `simulator`: a simulation from [MESA - MOSLA Error Simulator](https://github.com/umr-ds/mesa_dna_sim)
- `tests`: where all test files stay
- `webui`: a web interface to use the encoder/decoder

**NOTE: the simulator is publicly available but without any LICENSE! As a result, we can only use the project internally without redistribution. We'd like to contact the simulator authors for the license issue.**


## Contribution Authors

- Jiasen Li <lijiasen0921@sjtu.edu.cn>
- Mingkai Dong <mk@dong.mk>
- Zhengwei Qi <qizhwei@sjtu.edu.cn>

## Corresponding Authors

- Haibing Guan <hbguan@sjtu.edu.cn> 
  
  See [webpage](https://www.cs.sjtu.edu.cn/~hbguan/index.html)