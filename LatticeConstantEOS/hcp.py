# LatticeConstantEOS/hcp.py
from ase.eos import EquationOfState
import matplotlib.pyplot as plt
from .data import hcp_data

def plot_eos_hcp(volumes, energies, metal_name, a0, c0):
    eos = EquationOfState(volumes, energies, eos='birchmurnaghan')
    v0, e0, B = eos.fit()
    supercell_factor = 27
    scale_step = 0.0030
    n_values = np.arange(0, 21)

    results = []
    for n in n_values:
        for sign, s in [("minus", 1.0 - scale_step * n),
                        ("plus",  1.0 + scale_step * n)]:

            a = a0 * s
            c = c0 * s

            V_hcp = (np.sqrt(3) / 2.0) * a**2 * c
            V_super = V_hcp * supercell_factor

            results.append([n, sign, s, a, c, V_super])

    results = np.array(results, dtype=object)

    volumes_super = results[:, 5].astype(float)
    idx = np.argmin(np.abs(volumes_super - v0))

    n_closest, sign_closest, s_closest, a, c, V_closest = results[idx]
    b = a

    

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

    ax.text(
        0.05, 0.95,
        f"{metal_name} (HCP)\n"
        f"a = b = {a:.3f} Å\n"
        f"c = {c:.3f} Å\n"
        f"c/a = {c/a:.3f}",
        transform=ax.transAxes,
        fontsize=18,
        verticalalignment="top",
        bbox=dict(
            facecolor="white",
            alpha=0.85,
            boxstyle="round,pad=0.25"
        ),
    )

    plt.tight_layout()
    plt.show()

    return v0, e0, B, a, b, c



def compute_hcp_lattice_constant(metal):
    if metal_input in metal_data:
        volumes, energies = hcp_data[metal]
        a0, c0 = metal_hcp_lattice[metal_input]

        v0, e0, B, a, b, c = plot_eos_with_lattice_constant_hcp(
            volumes, energies, metal_input, a0, c0)
    else:
        raise ValueError("Metal not recognized! Use HCP metals.")
