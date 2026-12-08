# Siyuan Code for DNA storage

Siyuan Code is an efficient and flexible encoder that transforms binary data to DNA sequences so that the data can be stored in form of DNA.

## Citation

Li, J., Dong, M., Qi, Z. & Guan, H. Towards density-optimal DNA storage with practical bijective coding. *Nature Communications* **17**, 10261 (2026). https://doi.org/10.1038/s41467-026-77024-y

Advantage:

- High speed ( ~ 1MB/s on personal computer)
- Low error rate (Examined with mesa simulator)
- Customized requirements in error avoidance
- High in-vitro density 41 EB/gram (Examined with real-world in-vitro experiments) 
- Theoretical optimal information density (No waste in suitable codewords)
- Working with strict constraints
- Stable and robust (No randomness)
- 192× denser & 63× faster than Fountain code
- 18× denser & 435× faster than Yin-yang code
- Embarrassingly parallel across strands (see the PPoPP 2027 tutorial for the parallelization angle)

## Links

- Paper (Nature Communications): https://www.nature.com/articles/s41467-026-77024-y
- DOI: https://doi.org/10.1038/s41467-026-77024-y
- Project homepage: https://topcs.sjtu-edu.top/SiyuanCode/
- PPoPP 2027 Tutorial: https://topcs.sjtu-edu.top/SiyuanCode/ppopp27/
- Code (GitHub): https://github.com/DNASiyuanCode/SiyuanCode
- Code (Gitea): https://gitea.sjtu-edu.top/SiyuanCode/SiyuanCode
- Sequencing data (GitHub): https://github.com/DNASiyuanCode/SiyuanCodeSequencing
- Sequencing data (Gitea): https://gitea.sjtu-edu.top/SiyuanCode/SiyuanCodeSequencing
- Code Ocean capsule: https://codeocean.com/capsule/4952245/tree/v1
- Zenodo: https://doi.org/10.5281/zenodo.21357059

## Preparation and Requirements

- Anaconda
- Linux (WSL or VM is also okay)
- Python 3.10 install with conda (Newer version is okay)
<!-- - Python Packages (You can use conda's or pip's auto installation) -->


  <!-- - numpy
  - reedsolo
  - regex
  - Cython
  - editdistance
  - Levenshtein
  - matplotlib
  - pandas
  - pillow
  - scipy
  - scikit-learn
  - flake8 -->


<!-- ## Test and development

```bash
pip install -r requirements.txt
pip install -r test_requirements.txt # for testing
pip install -r dev_requirements.txt  # for dev

pytest # run test
``` -->

## Project structure

- `teacoder`: the main package (Siyuan Code System using TriE Automaton (TEA) and DP Coder Algorithm)
  <!-- - `compressionpack`: a Huffman coding is implemented -->
  - `encodingpack`: the main implementation of teacoder
  - `simulator`: a simulation modified from [MESA - MOSLA Error Simulator](https://github.com/umr-ds/mesa_dna_sim)
    
    The previous MESA simulates the error rate of a single strand. Our modified version estimates the error rate of multiple strands decoding correctly based on the single strand error rate. 
- `tests`: where the test utils stay
    
    Siyuan Code Core's Interface Encapsulation

    It is a library that helps you quickly and easily form a Siyuan Code program. You can use this library to deal with the interface of Siyuan Code Core in `teacoder` folder.  
- `testcases`: where the tests stay
- `webui`: a web interface to use the encoder/decoder

<!-- Some example programs are put directly under the main package -->

**NOTE1: the simulator is publicly available but without any LICENSE! As a result, we can only use the project internally without redistribution. We'd like to contact the simulator authors for the license issue.**

**NOTE2: our Siyuan Code is independent of the MESA simulator. The modified version of MESA is just the Benchmarking Metrics. Our Code can encode and decode without the MESA error rate simulator.**

## Contribution Authors

- [Jiasen Li](https://topcs.sjtu-edu.top/JiasenLi/) <lijiasen0921@sjtu.edu.cn> · [Homepage](https://topcs.sjtu-edu.top/JiasenLi/)
- Mingkai Dong <mk@dong.mk>
- Zhengwei Qi <qizhwei@sjtu.edu.cn>

## Corresponding Authors

- Haibing Guan <hbguan@sjtu.edu.cn> 
  
  See [webpage](https://www.cs.sjtu.edu.cn/~hbguan/index.html)


## Tutorial of fast reproduction

If you are too busy to check our program line-by-line, you can make a simple reproduction of the result following the guides in the tutorial. 

*Note that you should get the source code of previous methods from their own repos.*

*If you have the time, we invite you to feel the mental amusement of reading the code of the smart design given in the `encodingpack`.*

### Installation

The first step is to install the requirements of our program. Setting up is to compile the Cython part of our Siyuan Code. In order to be fair when comparing the running speed, an implementation of our Siyuan Code algorithm is not in the form of c/c++. 

```bash
pip install -r requirements.txt # install the packages listed in 'requirements.txt'
# Note that some default packages from anaconda is not listed here
# You should copy the corresponding code (testcases/setup.py) from the directory to the root directory
cp testcases/setup.py setup.py
python setup.py build_ext --inplace # set up the Cython code
```

### In silico experiments

In-silico experiments refer to the simulations based on the simulator. Our simulator gives the error rate of successful decoding. The error rate is directly outputted in the terminal. In fact, you can replace the parameters with any number you want. 

```bash
# You should copy the corresponding code from the directory (testcases/in_silico_experiments) to the root directory (./)
cp -r testcases/in_silico_experiments/* ./
# Siyuan Code
python simple_tester5.py # Siyuan Code with molecular copy number exactly 1
python simple_tester5_tea_dup.py # Siyuan Code with molecular copies set as 5
python simple_tester5_tea_dup2_multicompete.py # Multi-core Siyuan Code with primer as a condition
# Fountain Code
python simple_tester4.py # Fountain Code with molecular copy number exactly 1
python simple_tester4_fountain_dup.py # Fountain Code with molecular copies set as 5
# Yin-yang Code
python simple_tester4_yyc.py # YYC-RS Code with molecular copy number exactly 1
python simple_tester4_yyc_dup_rs.py # YYC-RS Code with molecular copies set as 5
```

### In vitro experiments

The encoded file can be downloaded [here](https://poland.sjtu-edu.top/data_1415424598/samples3.7z). You can encode it with the following command. 

```bash
# You should copy the corresponding code from the directory (testcases/in_vitro_experiments) to the root directory (./)
cp -r testcases/in_vitro_experiments/* ./
python tea_bio_06.py # encode the compressed file
```

You can then synthesize the generated `samples37z.json` file. You can contact companies like GenScript to synthesize the DNA strands with a chip. You can set the molecular copy number as 6 to reproduce our experiments. 

You can sequence the DNA and get sequenced results. 

You can download our result files in the form of `fastq` and our encoded file and put them in `./tests/scratch/sample7z/`:

- [C077V805GO_shenhongkang_tru_R1.fastq](https://poland.sjtu-edu.top/data_1415424598/C077V805GO_shenhongkang_tru_R1.fastq)
- [C077V805GO_shenhongkang_tru_R2.fastq](https://poland.sjtu-edu.top/data_1415424598/C077V805GO_shenhongkang_tru_R2.fastq)
- [samples3.7z](https://poland.sjtu-edu.top/data_1415424598/samples3.7z)

and merge it with [PEAR](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3933873/) and get `./tests/scratch/sample7z/true.fastq.assembled.fastq`. 

Or you can download [true.fastq.assembled.fastq](https://poland.sjtu-edu.top/data_1415424598/true.fastq.assembled.fastq)

You can decode the merged result with the following command.
```bash
# You should copy the corresponding code from the directory (testcases/file_convert_json_fasta_q) to the root directory (./)
cp -r testcases/file_convert_json_fasta_q/* ./
python fastq_to_json.py # convert fastq file to json file
python tea_bio_06_dec.py # decode the compressed file
# Note that the implementation of our method given in this repo needs the file size known. Our program directly gets the file size from the meta data of the compressed original file. Our decoding program does not depend on the data in the compressed original file. 
```
You can see `Check Correct!` when the decoded file is the same as the original file. 

The in-vitro data file is chosen casually. It is not specially selected for a good performance. You can see the description of the data in the paper. 

### Speedtest

In order to test the speed, the data should be large enough, so that the running time is not negligibly short. 
```bash
python tea_bio_07_speedtest02.py # Siyuan Code
python tea_bio_07_speedtest03.py # Siyuan Code
```
Note that the speed can be affected by many factors like the CPU workload, the CPU version and the RAM capacity. The speed comparison between our method and previous methods is all based on our machine with controlled variables. 

### Other reproduction questions

All the source codes are in this repo. If you can not quickly get/find the part of the program you want from this repo, you can ask us in the [issue](https://github.com/DNASiyuanCode/SiyuanCode/issues) anonymously. Also, you can email the corresponding author or the first author for help. 