from ase.eos import EquationOfState
from .data import bcc_data

def compute_bcc_eos(volumes, energies):
    eos = EquationOfState(volumes, energies, eos='birchmurnaghan')
    v0, e0, B = eos.fit()
    a = (v0 ** (1/3)) / 3  # cubic BCC lattice constant
    return v0, e0, B, a

def get_bcc_metal_eos(metal_name):
    if metal_name not in bcc_data:
        raise ValueError(f"Metal '{metal_name}' not available in BCC data.")
    volumes, energies = bcc_data[metal_name]
    return compute_bcc_eos(volumes, energies)
