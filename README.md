# LatticeConstantEOS

A Python package to calculate lattice constants of FCC, BCC, and HCP metals using equation-of-state (EOS) fitting from DFT energy–volume data. All the data is based on the beef-vdW functional in VASP.

## Installation

```bash
git clone https://github.com/shyamamandal/LatticeConstantEOS.git
cd LatticeConstantEOS
pip install .
or
pip install -e . # Developer version
```

Example

```python
from LatticeConstantEOS import compute_bcc_lattice_constant, compute_fcc_lattice_constant, compute_hcp_lattice_constant

v0, e0, B, a = compute_bcc_lattice_constant("Ti")
v0, e0, B, a = compute_fcc_lattice_constant("Cu")
v0, e0, B, a, _, c = compute_hcp_lattice_constant("Ti")
```

## Citation

Contributors:
Shyama Charan Mandal and Frank Abild-Pedersen
