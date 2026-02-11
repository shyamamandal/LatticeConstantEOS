from ase.eos import EquationOfState
from .data import fcc_data

def compute_fcc_eos(volumes, energies):
    eos = EquationOfState(volumes, energies, eos='birchmurnaghan')
    v0, e0, B = eos.fit()
    a = (v0 ** (1/3)) / 4  # cubic FCC lattice constant (note factor 4)
    return v0, e0, B, a

def get_fcc_metal_eos(metal_name):
    if metal_name not in fcc_data:
        raise ValueError(f"Metal '{metal_name}' not available in FCC data.")
    volumes, energies = fcc_data[metal_name]
    return compute_fcc_eos(volumes, energies)
