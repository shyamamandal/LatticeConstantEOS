# LatticeConstantEOS/bcc.py
from ase.eos import EquationOfState
import matplotlib.pyplot as plt
from .data import bcc_data

def plot_eos_bcc(volumes, energies, metal_name):
    eos = EquationOfState(volumes, energies, eos='birchmurnaghan')
    v0, e0, B = eos.fit()
    a = (v0 ** (1/3)) / 3

    plt.figure(figsize=(10,8))
    fig = eos.plot(show=False)
    ax = plt.gca()
    for line in ax.get_lines():
        line.set_linewidth(5)
        line.set_markersize(15)

    plt.xlabel('Volume (Å³)', fontsize=22, fontweight='bold')
    plt.ylabel('Energy (eV)', fontsize=22, fontweight='bold')
    plt.xticks(fontsize=22)
    plt.yticks(fontsize=22)

    ax.text(0.05, 0.95, f'{metal_name} BCC lattice constant: a={a:.3f} Å',
            transform=ax.transAxes, fontsize=20, fontweight='bold',
            verticalalignment='top', bbox=dict(facecolor='white', alpha=0.8))
    plt.tight_layout()
    plt.show()

    return v0, e0, B, a

def compute_bcc_lattice_constant(metal):
    if metal in bcc_data:
        volumes, energies = bcc_data[metal]
        return plot_eos_bcc(volumes, energies, metal)
    else:
        raise ValueError("Metal not recognized! Use BCC metals.")
