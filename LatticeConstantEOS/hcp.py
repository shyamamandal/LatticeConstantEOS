# LatticeConstantEOS/hcp.py
from ase.eos import EquationOfState
import matplotlib.pyplot as plt
import numpy as np
from .data import metal_data, metal_data_lattice

def run_hcp(metal_name):
    if metal_name not in metal_data:
        print(f"Metal '{metal_name}' not recognized.")
        return

    volumes, energies = metal_data[metal_name]
    a0, c0 = metal_data_lattice[metal_name]

    eos = EquationOfState(volumes, energies, eos="birchmurnaghan")
    v0, e0, B = eos.fit()

    plt.figure(figsize=(8,6))
    eos.plot()
    plt.title(f"{metal_name} (HCP)")
    plt.xlabel("Volume (Å³)")
    plt.ylabel("Energy (eV)")
    plt.show()

    print(f"{metal_name} results (HCP):")
    print(f"V0 = {v0:.2f} Å³")
    print(f"E0 = {e0:.6f} eV")
    print(f"B  = {B:.2f} GPa")
    print(f"a = b = {a0:.3f} Å, c = {c0:.3f} Å")

    return v0, e0, B, a0, c0
