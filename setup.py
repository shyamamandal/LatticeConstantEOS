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
    description="Compute BCC, FCC, and HCP lattice constants using EOS",
    author="Your Name",
    url="https://github.com/yourusername/LatticeConstantEOS",
)
