from setuptools import setup, find_packages

setup(
    name='LatticeConstantEOS',
    version='0.1.0',
    description='Compute and plot BCC, FCC, HCP lattice constants from DFT data',
    author='Shyama Mandal',
    packages=find_packages(),
    install_requires=[
        'numpy',
        'matplotlib',
        'ase'
    ],
    python_requires='>=3.8',
)
