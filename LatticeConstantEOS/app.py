import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
from ase.eos import EquationOfState

matplotlib.rcParams.update({
    "font.family": "sans-serif",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

# ── inline data (mirrors your data.py exactly) ───────────────────────────────
from data import bcc_data, fcc_data, hcp_data, metal_hcp_lattice

STRUCTURES = {
    "BCC": bcc_data,
    "FCC": fcc_data,
    "HCP": hcp_data,
}

# ── EOS fitting helpers ───────────────────────────────────────────────────────

def fit_bcc(metal):
    vols, ens = bcc_data[metal]
    eos = EquationOfState(vols, ens, eos="birchmurnaghan")
    v0, e0, B = eos.fit()
    a = (v0 ** (1 / 3)) / 3
    return v0, e0, B, a, eos

def fit_fcc(metal):
    vols, ens = fcc_data[metal]
    eos = EquationOfState(vols, ens, eos="birchmurnaghan")
    v0, e0, B = eos.fit()
    a = (v0 ** (1 / 3)) / 3
    return v0, e0, B, a, eos

def fit_hcp(metal):
    vols, ens = hcp_data[metal]
    eos = EquationOfState(vols, ens, eos="birchmurnaghan")
    v0, e0, B = eos.fit()

    a0, c0 = metal_hcp_lattice[metal]
    scale_step = 0.0030
    n_values = np.arange(0, 21)
    results = []
    for n in n_values:
        for sign, s in [("minus", 1.0 - scale_step * n), ("plus", 1.0 + scale_step * n)]:
            a = a0 * s
            c = c0 * s
            V_hcp = (np.sqrt(3) / 2.0) * a ** 2 * c
            V_super = V_hcp * 27
            results.append([a, c, V_super])

    results = np.array(results, dtype=float)
    idx = np.argmin(np.abs(results[:, 2] - v0))
    a, c = results[idx, 0], results[idx, 1]
    return v0, e0, B, a, c, eos

def plot_eos(eos, metal, structure, annotations):
    """Return a matplotlib figure with the fitted EOS curve."""
    v_fit, e_fit = eos.getplotdata()[1], eos.getplotdata()[3]
    vols = eos.v
    ens  = eos.e

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter(vols, ens, color="#1D9E75", zorder=5, s=60, label="DFT points")
    ax.plot(v_fit, e_fit, color="#0F6E56", linewidth=2.5, label="Birch–Murnaghan fit")

    ax.set_xlabel("Volume (Å³)", fontsize=13)
    ax.set_ylabel("Energy (eV)", fontsize=13)
    ax.tick_params(labelsize=11)

    # annotation box
    ax.text(
        0.04, 0.97, "\n".join(annotations),
        transform=ax.transAxes,
        fontsize=11,
        verticalalignment="top",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="white", edgecolor="#d0d0d0", alpha=0.92),
    )

    ax.legend(fontsize=10, frameon=False)
    fig.tight_layout()
    return fig


# ── page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LatticeConstantEOS",
    page_icon="⚛️",
    layout="centered",
)

st.title("Lattice Constant Calculator")
st.caption("Equation-of-state fitting from BEEF-vdW DFT data (VASP) · Birch–Murnaghan EOS")

st.divider()

# ── sidebar controls ──────────────────────────────────────────────────────────
with st.sidebar:
    st.header("Settings")

    structure = st.selectbox("Crystal structure", ["BCC", "FCC", "HCP"])

    available_metals = sorted(STRUCTURES[structure].keys())
    metal = st.selectbox("Element", available_metals)

    run = st.button("Compute", type="primary", use_container_width=True)

    st.divider()
    st.markdown(
        "**Contributors**  \nShyama Charan Mandal  \nFrank Abild-Pedersen"
    )
    st.markdown(
        "[GitHub](https://github.com/shyamamandal/LatticeConstantEOS)",
        unsafe_allow_html=True,
    )

# ── main panel ────────────────────────────────────────────────────────────────
if run:
    with st.spinner(f"Fitting EOS for {metal} ({structure})…"):
        try:
            if structure == "BCC":
                v0, e0, B, a, eos = fit_bcc(metal)
                annotations = [
                    f"a = {a:.4f} Å",
                    f"V₀ = {v0:.3f} Å³",
                    f"E₀ = {e0:.5f} eV",
                    f"B = {B * 160.2176:.1f} GPa",
                ]
                result_cols = [
                    ("Lattice constant a", f"{a:.4f} Å"),
                    ("Equilibrium volume V₀", f"{v0:.3f} Å³"),
                    ("Ground-state energy E₀", f"{e0:.5f} eV"),
                    ("Bulk modulus B", f"{B * 160.2176:.1f} GPa"),
                ]

            elif structure == "FCC":
                v0, e0, B, a, eos = fit_fcc(metal)
                annotations = [
                    f"a = {a:.4f} Å",
                    f"V₀ = {v0:.3f} Å³",
                    f"E₀ = {e0:.5f} eV",
                    f"B = {B * 160.2176:.1f} GPa",
                ]
                result_cols = [
                    ("Lattice constant a", f"{a:.4f} Å"),
                    ("Equilibrium volume V₀", f"{v0:.3f} Å³"),
                    ("Ground-state energy E₀", f"{e0:.5f} eV"),
                    ("Bulk modulus B", f"{B * 160.2176:.1f} GPa"),
                ]

            else:  # HCP
                v0, e0, B, a, c, eos = fit_hcp(metal)
                annotations = [
                    f"a = {a:.4f} Å",
                    f"c = {c:.4f} Å",
                    f"c/a = {c/a:.4f}",
                    f"V₀ = {v0:.3f} Å³",
                    f"B = {B * 160.2176:.1f} GPa",
                ]
                result_cols = [
                    ("Lattice constant a", f"{a:.4f} Å"),
                    ("Lattice constant c", f"{c:.4f} Å"),
                    ("c/a ratio", f"{c/a:.4f}"),
                    ("Equilibrium volume V₀", f"{v0:.3f} Å³"),
                    ("Ground-state energy E₀", f"{e0:.5f} eV"),
                    ("Bulk modulus B", f"{B * 160.2176:.1f} GPa"),
                ]

        except Exception as exc:
            st.error(f"Fitting failed: {exc}")
            st.stop()

    # ── results ──────────────────────────────────────────────────────────────
    st.subheader(f"{metal} · {structure}")

    cols = st.columns(min(len(result_cols), 4))
    for i, (label, value) in enumerate(result_cols):
        with cols[i % 4]:
            st.metric(label, value)

    st.pyplot(plot_eos(eos, metal, structure, annotations), use_container_width=True)

else:
    st.info("Choose a crystal structure and element in the sidebar, then click **Compute**.")
