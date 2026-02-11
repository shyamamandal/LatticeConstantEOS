from setuptools import setup, find_packages

setup(
    name="LatticeConstantEOS",
    version="0.1",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "numpy",
        "matplotlib",
        "ase"
    ],
    entry_points={
        "console_scripts": [
            "LatticeConstantEOS=scripts.lattice_constant_cli:main"
        ]
    },
)
