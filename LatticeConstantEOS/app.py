import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from ase.eos import EquationOfState
import sys, os

# ── import package data ──────────────────────────────────────────────────────
sys.path.insert(0, os.path.dirname(__file__))
from data import bcc_data, fcc_data, hcp_data, metal_hcp_lattice

# ── page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LatticeConstantEOS",
    page_icon="⚛️",
    layout="wide",
)

# ── custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* dark background */
.stApp { background-color: #0a0f1e; color: #e2e8f0; }
section[data-testid="stSidebar"] { background-color: #0f172a; }

/* element buttons */
div.stButton > button {
    width: 100%; height: 52px; border-radius: 6px;
    font-family: monospace; font-size: 13px; font-weight: 700;
    transition: all 0.15s; border: 1px solid #334155;
    background: #111827; color: #94a3b8;
}
div.stButton > button:hover { transform: scale(1.06); border-color: #60a5fa; }

/* metric cards */
[data-testid="metric-container"] {
    background: #0f172a; border: 1px solid #1e293b;
    border-radius: 10px; padding: 12px 18px;
}
[data-testid="stMetricLabel"] { color: #64748b !important; font-family: monospace; font-size: 12px; }
[data-testid="stMetricValue"] { color: #60a5fa !important; font-size: 20px !important; font-family: monospace; }

h1, h2, h3 { color: #f1f5f9 !important; }
p, label { color: #94a3b8; }
hr { border-color: #1e293b; }
</style>
""", unsafe_allow_html=True)

# ── data helpers ─────────────────────────────────────────────────────────────
BCC_METALS = sorted(bcc_data.keys())
FCC_METALS = sorted(fcc_data.keys())
HCP_METALS = sorted(hcp_data.keys())
ALL_METALS = sorted(set(BCC_METALS + FCC_METALS + HCP_METALS))

STRUCT_COLORS = {"BCC": "#60a5fa", "FCC": "#34d399", "HCP": "#f472b6"}

def get_structures(metal):
    s = []
    if metal in bcc_data: s.append("BCC")
    if metal in fcc_data: s.append("FCC")
    if metal in hcp_data: s.append("HCP")
    return s

def fit_eos(volumes, energies):
    eos = EquationOfState(volumes, energies, eos='birchmurnaghan')
    v0, e0, B = eos.fit()
    return v0, e0, B, eos

def compute_bcc(metal):
    vols, ens = bcc_data[metal]
    v0, e0, B, eos = fit_eos(vols, ens)
    a = (v0 ** (1/3)) / 3
    B_GPa = B * 160.2176
    return dict(v0=v0, e0=e0, B=B_GPa, a=a, eos=eos, vols=vols, ens=ens)

def compute_fcc(metal):
    vols, ens = fcc_data[metal]
    v0, e0, B, eos = fit_eos(vols, ens)
    a = (v0 ** (1/3)) / 3
    B_GPa = B * 160.2176
    return dict(v0=v0, e0=e0, B=B_GPa, a=a, eos=eos, vols=vols, ens=ens)

def compute_hcp(metal):
    vols, ens = hcp_data[metal]
    a0, c0 = metal_hcp_lattice[metal]
    v0, e0, B, eos = fit_eos(vols, ens)
    B_GPa = B * 160.2176
    scale_step = 0.003
    results = []
    for n in range(21):
        for s in [1.0 - scale_step * n, 1.0 + scale_step * n]:
            a = a0 * s; c = c0 * s
            V = (np.sqrt(3) / 2.0) * a**2 * c * 27
            results.append((a, c, V))
    best = min(results, key=lambda r: abs(r[2] - v0))
    a, c, _ = best
    return dict(v0=v0, e0=e0, B=B_GPa, a=a, b=a, c=c, ca=c/a, eos=eos, vols=vols, ens=ens)

def make_eos_plot(result, metal, struct_type):
    color = STRUCT_COLORS[struct_type]
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.patch.set_facecolor("#070d1a")
    ax.set_facecolor("#070d1a")

    vols = np.array(result["vols"])
    ens  = np.array(result["ens"])

    # EOS curve
    v_range = np.linspace(vols.min() * 0.97, vols.max() * 1.03, 300)
    eos = result["eos"]
    v0, e0, B_eVA3 = eos.v0, eos.e0, eos.B
    Bp = 4.0  # ASE default B' for plotting

    def bm(V):
        eta = (v0 / V) ** (2/3)
        return e0 + (9 * v0 * B_eVA3) / 16 * (
            (eta - 1)**3 * Bp + (eta - 1)**2 * (6 - 4 * eta)
        )

    e_curve = [bm(v) for v in v_range]
    ax.plot(v_range, e_curve, color=color, lw=2.5, zorder=3)
    ax.scatter(vols, ens, color=color, s=55, zorder=4, edgecolors="#0a0f1e", linewidths=0.8)

    # annotation box
    if struct_type == "HCP":
        txt = (f"a = b = {result['a']:.4f} Å\n"
               f"c = {result['c']:.4f} Å\n"
               f"c/a = {result['ca']:.4f}\n"
               f"B = {result['B']:.2f} GPa")
    else:
        txt = (f"a = {result['a']:.4f} Å\n"
               f"V₀ = {result['v0']:.3f} Å³\n"
               f"E₀ = {result['e0']:.4f} eV\n"
               f"B = {result['B']:.2f} GPa")

    ax.text(0.03, 0.97, txt, transform=ax.transAxes,
            fontsize=10, verticalalignment="top", fontfamily="monospace",
            color="#e2e8f0",
            bbox=dict(facecolor="#0f172a", edgecolor=color, alpha=0.9,
                      boxstyle="round,pad=0.4"))

    ax.set_xlabel("Volume (Å³)", color="#64748b", fontsize=11)
    ax.set_ylabel("Energy (eV)", color="#64748b", fontsize=11)
    ax.tick_params(colors="#475569", labelsize=9)
    for spine in ax.spines.values():
        spine.set_edgecolor("#1e293b")
    ax.grid(color="#1e293b", linestyle="--", linewidth=0.6)

    title_color = color
    ax.set_title(f"{metal}  {struct_type}  ·  Birch-Murnaghan EOS  ·  BEEF-vdW/VASP",
                 color=title_color, fontsize=11, pad=10)
    fig.tight_layout()
    return fig

# ── periodic table layout ────────────────────────────────────────────────────
# (row, col, symbol, Z)
PT = [
    (1,1,"H",1),(1,18,"He",2),
    (2,1,"Li",3),(2,2,"Be",4),(2,13,"B",5),(2,14,"C",6),(2,15,"N",7),(2,16,"O",8),(2,17,"F",9),(2,18,"Ne",10),
    (3,1,"Na",11),(3,2,"Mg",12),(3,13,"Al",13),(3,14,"Si",14),(3,15,"P",15),(3,16,"S",16),(3,17,"Cl",17),(3,18,"Ar",18),
    (4,1,"K",19),(4,2,"Ca",20),(4,3,"Sc",21),(4,4,"Ti",22),(4,5,"V",23),(4,6,"Cr",24),(4,7,"Mn",25),(4,8,"Fe",26),
    (4,9,"Co",27),(4,10,"Ni",28),(4,11,"Cu",29),(4,12,"Zn",30),(4,13,"Ga",31),(4,14,"Ge",32),(4,15,"As",33),(4,16,"Se",34),(4,17,"Br",35),(4,18,"Kr",36),
    (5,1,"Rb",37),(5,2,"Sr",38),(5,3,"Y",39),(5,4,"Zr",40),(5,5,"Nb",41),(5,6,"Mo",42),(5,7,"Tc",43),(5,8,"Ru",44),
    (5,9,"Rh",45),(5,10,"Pd",46),(5,11,"Ag",47),(5,12,"Cd",48),(5,13,"In",49),(5,14,"Sn",50),(5,15,"Sb",51),(5,16,"Te",52),(5,17,"I",53),(5,18,"Xe",54),
    (6,1,"Cs",55),(6,2,"Ba",56),(6,4,"Hf",72),(6,5,"Ta",73),(6,6,"W",74),(6,7,"Re",75),(6,8,"Os",76),(6,9,"Ir",77),
    (6,10,"Pt",78),(6,11,"Au",79),(6,12,"Hg",80),(6,13,"Tl",81),(6,14,"Pb",82),(6,15,"Bi",83),(6,16,"Po",84),(6,17,"At",85),(6,18,"Rn",86),
    (7,1,"Fr",87),(7,2,"Ra",88),
]

# build row→col→symbol map
def build_pt_rows():
    rows = {}
    for r, c, sym, Z in PT:
        rows.setdefault(r, {})[c] = (sym, Z)
    return rows

PT_ROWS = build_pt_rows()

# ── session state ─────────────────────────────────────────────────────────────
if "selected_metal" not in st.session_state:
    st.session_state.selected_metal = None
if "selected_struct" not in st.session_state:
    st.session_state.selected_struct = None

# ── header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-bottom:6px">
  <span style="font-size:11px;letter-spacing:4px;color:#4b5563;font-family:monospace">BEEF-vdW · VASP · DFT</span>
</div>
<h1 style="margin:0 0 4px;font-size:28px">LatticeConstant<span style="color:#60a5fa">EOS</span></h1>
<p style="color:#64748b;margin:0 0 16px;font-size:14px">
  Click an element → pick a crystal structure → view the Birch-Murnaghan EOS
</p>
""", unsafe_allow_html=True)

# legend
leg_cols = st.columns(4)
for i, (s, c) in enumerate(STRUCT_COLORS.items()):
    leg_cols[i].markdown(
        f'<span style="display:inline-flex;align-items:center;gap:6px;font-size:12px;color:#94a3b8">'
        f'<span style="width:10px;height:10px;border-radius:50%;background:{c};display:inline-block"></span>{s}</span>',
        unsafe_allow_html=True)
leg_cols[3].markdown(
    '<span style="display:inline-flex;align-items:center;gap:6px;font-size:12px;color:#94a3b8">'
    '<span style="width:10px;height:10px;border-radius:50%;background:#a78bfa;display:inline-block"></span>Multiple</span>',
    unsafe_allow_html=True)

st.markdown("<hr style='margin:12px 0'>", unsafe_allow_html=True)

# ── periodic table ────────────────────────────────────────────────────────────
for row_num in range(1, 8):
    row_data = PT_ROWS.get(row_num, {})
    # fill 18 cols
    cols = st.columns(18)
    for col_idx in range(1, 19):
        with cols[col_idx - 1]:
            if col_idx in row_data:
                sym, Z = row_data[col_idx]
                structs = get_structures(sym)
                is_active = len(structs) > 0
                if len(structs) == 1:
                    dot_color = STRUCT_COLORS[structs[0]]
                elif len(structs) > 1:
                    dot_color = "#a78bfa"
                else:
                    dot_color = "#374151"

                dots_html = "".join(
                    f'<span style="width:5px;height:5px;border-radius:50%;background:{STRUCT_COLORS[s]};display:inline-block;margin:0 1px"></span>'
                    for s in structs
                ) if structs else ""

                selected = st.session_state.selected_metal == sym

                bg = f"{dot_color}30" if selected else (f"{dot_color}14" if is_active else "#111827")
                border = dot_color if (is_active or selected) else "#1f2937"
                sym_color = dot_color if is_active else "#4b5563"
                opacity = "1" if is_active else "0.3"

                btn_html = f"""
<div onclick="" style="
  background:{bg}; border:1.5px solid {border}; border-radius:5px;
  padding:3px 0; cursor:{'pointer' if is_active else 'default'};
  text-align:center; opacity:{opacity}; min-height:48px;
  display:flex; flex-direction:column; align-items:center; justify-content:center;
">
  <span style="font-size:9px;color:#6b7280;line-height:1">{Z}</span>
  <span style="font-size:13px;font-weight:700;color:{sym_color};font-family:monospace;line-height:1.1">{sym}</span>
  <div style="margin-top:2px">{dots_html}</div>
</div>"""

                if is_active:
                    if st.button(sym, key=f"el_{sym}", help=f"{sym}: {', '.join(structs)}"):
                        st.session_state.selected_metal = sym
                        st.session_state.selected_struct = None
                        st.rerun()
                else:
                    st.markdown(btn_html, unsafe_allow_html=True)
            else:
                # gap (e.g. lanthanides)
                if row_num == 6 and col_idx == 3:
                    st.markdown('<div style="text-align:center;font-size:9px;color:#374151;padding-top:18px">…</div>', unsafe_allow_html=True)

st.markdown("<hr style='margin:12px 0'>", unsafe_allow_html=True)

# ── interaction panel ─────────────────────────────────────────────────────────
metal = st.session_state.selected_metal

if metal is None:
    st.markdown('<p style="text-align:center;color:#374151;font-family:monospace;padding:30px 0">↑ Click a highlighted element to begin</p>', unsafe_allow_html=True)
else:
    structs = get_structures(metal)
    main_color = STRUCT_COLORS[structs[0]] if len(structs) == 1 else "#a78bfa"

    # Element header
    hcol1, hcol2 = st.columns([1, 6])
    with hcol1:
        st.markdown(f"""
        <div style="width:72px;height:72px;border-radius:10px;
             background:{main_color}22;border:2px solid {main_color};
             display:flex;flex-direction:column;align-items:center;justify-content:center">
          <span style="font-size:28px;font-weight:800;font-family:monospace;color:{main_color}">{metal}</span>
        </div>""", unsafe_allow_html=True)
    with hcol2:
        from data import bcc_data as _b  # just to check names
        full_names = {
            "Ti":"Titanium","V":"Vanadium","Cr":"Chromium","Mn":"Manganese","Fe":"Iron",
            "Co":"Cobalt","Ni":"Nickel","Cu":"Copper","Zr":"Zirconium","Nb":"Niobium",
            "Mo":"Molybdenum","Tc":"Technetium","Ru":"Ruthenium","Rh":"Rhodium","Pd":"Palladium",
            "Ag":"Silver","Hf":"Hafnium","Ta":"Tantalum","W":"Tungsten","Re":"Rhenium",
            "Os":"Osmium","Ir":"Iridium","Pt":"Platinum","Au":"Gold",
        }
        st.markdown(f"""
        <div style="padding:8px 0">
          <div style="font-size:22px;font-weight:700;color:#f1f5f9">{full_names.get(metal, metal)}</div>
          <div style="font-size:13px;color:#64748b;margin-top:4px">
            Available structures: <span style="color:#94a3b8">{', '.join(structs)}</span>
          </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("**Select crystal structure:**")
    struct_cols = st.columns(len(structs))
    for i, s in enumerate(structs):
        with struct_cols[i]:
            c = STRUCT_COLORS[s]
            selected = st.session_state.selected_struct == s
            if st.button(s, key=f"struct_{s}", help=f"Show {s} EOS for {metal}"):
                st.session_state.selected_struct = s
                st.rerun()

    # EOS plot
    struct = st.session_state.selected_struct
    if struct and struct in structs:
        with st.spinner(f"Fitting {struct} Birch-Murnaghan EOS for {metal}…"):
            if struct == "BCC":
                result = compute_bcc(metal)
            elif struct == "FCC":
                result = compute_fcc(metal)
            else:
                result = compute_hcp(metal)

        color = STRUCT_COLORS[struct]

        # Metric cards
        if struct == "HCP":
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("a = b", f"{result['a']:.4f} Å")
            m2.metric("c", f"{result['c']:.4f} Å")
            m3.metric("c/a", f"{result['ca']:.4f}")
            m4.metric("B", f"{result['B']:.2f} GPa")
        else:
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("a", f"{result['a']:.4f} Å")
            m2.metric("V₀", f"{result['v0']:.3f} Å³")
            m3.metric("E₀", f"{result['e0']:.4f} eV")
            m4.metric("B", f"{result['B']:.2f} GPa")

        fig = make_eos_plot(result, metal, struct)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

# ── footer ─────────────────────────────────────────────────────────────────────
st.markdown("""
<hr style='margin:24px 0 12px; border-color:#1e293b'>
<p style='text-align:center;font-size:11px;color:#374151;font-family:monospace'>
  Shyama Charan Mandal & Frank Abild-Pedersen · LatticeConstantEOS · BEEF-vdW functional
</p>""", unsafe_allow_html=True)
