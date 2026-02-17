# setup.py
from setuptools import setup, find_packages

setup(
    name="LatticeConstantEOS",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "ase",
        "matplotlib",
        "numpy",
    ],
    python_requires='>=3.8',
    description="Compute BCC, FCC, and HCP lattice constants using EOS. All data is based on beef-vdW functional.",
    author="Shyama Charan Mandal",
    url="https://github.com/shyamamandal/LatticeConstantEOS",
)
