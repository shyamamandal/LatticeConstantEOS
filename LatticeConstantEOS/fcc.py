# LatticeConstantEOS/fcc.py

from ase.eos import EquationOfState
import matplotlib.pyplot as plt

def plot_eos_fcc(volumes, energies, metal_name):
    """
    Fit Birch-Murnaghan EOS to FCC metal energy-volume data and
    calculate the cubic lattice constant.

    Parameters:
    -----------
    volumes : list or array
        List of volumes (Å³) for different structures.
    energies : list or array
        Corresponding energies (eV).
    metal_name : str
        Name of the metal (for labeling plots).

    Returns:
    --------
    v0 : float
        Equilibrium volume (Å³).
    e0 : float
        Equilibrium energy (eV).
    B : float
        Bulk modulus (GPa).
    a : float
        FCC lattice constant (Å).
    """
    # Fit EOS
    eos = EquationOfState(volumes, energies, eos='birchmurnaghan')
    v0, e0, B = eos.fit()

    # Compute cubic lattice constant for FCC: V = a^3 / 4 => a = (4*v0)^(1/3)
    a = (4 * v0) ** (1/3)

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
    ax.text(0.05, 0.95, f'{metal_name} FCC lattice constant: a = {a:.3f} Å',
            transform=ax.transAxes, fontsize=16, fontweight='bold',
            verticalalignment='top', bbox=dict(facecolor='white', alpha=0.8))

    plt.tight_layout()
    plt.show()

    return v0, e0, B, a
