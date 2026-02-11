from setuptools import setup, find_packages

setup(
    name="LatticeConstantEOS",
    version="0.1",
    packages=find_packages(),
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'lc=LatticeConstantEOS.cli:main',
        ],
    },
)
