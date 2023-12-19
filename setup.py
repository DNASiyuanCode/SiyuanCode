from setuptools import setup
from Cython.Build import cythonize

setup(
    name='',
    ext_modules=cythonize(["teacoder/simulator/*.pyx", "teacoder/encodingpack/utils/*.pyx", "teacoder/encodingpack/*.pyx"]),
    # packages = ['teacoder/encodingpack'],
)