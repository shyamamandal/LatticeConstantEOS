# LatticeConstantEOS/hcp.py

from ase.eos import EquationOfState
import matplotlib.pyplot as plt

def plot_eos_hcp(volumes, energies, metal_name, c_over_a=1.633):
    """
    Fit Birch-Murnaghan EOS to HCP metal energy-volume data and
    calculate the lattice constants a and c.

    Parameters:
    -----------
    volumes : list or array
        List of volumes (Å³) for different structures.
    energies : list or array
        Corresponding energies (eV).
    metal_name : str
        Name of the metal (for labeling plots).
    c_over_a : float, optional
        Ratio of c/a for HCP lattice (default 1.633).

    Returns:
    --------
    v0 : float
        Equilibrium volume (Å³) per unit cell.
    e0 : float
        Equilibrium energy (eV).
    B : float
        Bulk modulus (GPa).
    a : float
        HCP lattice constant a (Å).
    c : float
        HCP lattice constant c (Å).
    """
    # Fit EOS
    eos = EquationOfState(volumes, energies, eos='birchmurnaghan')
    v0, e0, B = eos.fit()

    # Compute HCP lattice constants
    # Volume per unit cell for HCP: V = (sqrt(3)/2) * a^2 * c => a = (2*v0 / (sqrt(3)*c_over_a))^(1/3)
    import numpy as np
    a = (2 * v0 / (np.sqrt(3) * c_over_a)) ** (1/3)
    c = c_over_a * a

    # Plot EOS
    plt.figure(figsize=(10, 8))
    eos.plot(show=False)

    # Customize line width and markers
    ax = plt.gca()
    for line in ax.get_lines():
        line.set_linewidth(3)
        line.set_markersize(8)

    # Axis labels
    plt.xlabel('Volume (Å³)', fontsize=18, fontweight='bold')
    plt.ylabel('Energy (eV)', fontsize=18, fontweight='bold')
    plt.xticks(fontsize=16)
    plt.yticks(fontsize=16)

    # Add lattice constant text
    ax.text(0.05, 0.95,
            f'{metal_name} HCP lattice constants:\na = {a:.3f} Å, c = {c:.3f} Å',
            transform=ax.transAxes, fontsize=16, fontweight='bold',
            verticalalignment='top', bbox=dict(facecolor='white', alpha=0.8))

    plt.tight_layout()
    plt.show()

    return v0, e0, B, a, c
