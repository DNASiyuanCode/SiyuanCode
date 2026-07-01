# Build the Cython
from setuptools import setup
from Cython.Build import cythonize

setup(
    name='',
    ext_modules=cythonize(["teacoder/simulator/*.pyx", "teacoder/encodingpack/utils/*.pyx", "teacoder/encodingpack/*.pyx"]),
    # packages = ['teacoder/encodingpack'],
    # extra_compile_args=['-fopenmp'], extra_link_args=['-fopenmp']
)
# run $ python setup.py build_ext --inplace