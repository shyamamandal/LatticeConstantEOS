# LatticeConstantEOS/fcc.py
from ase.eos import EquationOfState
import matplotlib.pyplot as plt
from .data import metal_data

def run_fcc(metal_name):
    if metal_name not in metal_data:
        print(f"Metal '{metal_name}' not recognized.")
        return

    volumes, energies = metal_data[metal_name]

    eos = EquationOfState(volumes, energies, eos="birchmurnaghan")
    v0, e0, B = eos.fit()

    plt.figure(figsize=(8,6))
    eos.plot()
    plt.title(f"{metal_name} (FCC)")
    plt.xlabel("Volume (Å³)")
    plt.ylabel("Energy (eV)")
    plt.show()

    print(f"{metal_name} results (FCC):")
    print(f"V0 = {v0:.2f} Å³")
    print(f"E0 = {e0:.6f} eV")
    print(f"B  = {B:.2f} GPa")

    return v0, e0, B
