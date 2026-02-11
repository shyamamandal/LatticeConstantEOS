#!/usr/bin/env python3
import sys
from importlib import import_module

def main():
    if len(sys.argv) != 3:
        print("Usage: lc <metal_name> <lattice_type>")
        print("Example: lc Pt fcc")
        sys.exit(1)

    metal_name = sys.argv[1]
    lattice_type = sys.argv[2].lower()

    # dynamically import the proper module
    try:
        module = import_module(f"LatticeConstantEOS.all_{lattice_type}_lattice_constant")
    except ModuleNotFoundError:
        print(f"Unknown lattice type '{lattice_type}'. Use bcc, fcc, or hcp.")
        sys.exit(1)

    if metal_name not in module.metal_data:
        print(f"{metal_name} not found in {lattice_type} database")
        sys.exit(1)

    # Call the proper function depending on lattice
    if lattice_type in ["bcc", "fcc"]:
        v0, e0, B, a = module.plot_eos_with_lattice_constant(*module.metal_data[metal_name], metal_name)
        print(f"{metal_name} {lattice_type.upper()}: a = {a:.3f} Å, v0 = {v0:.2f} Å³, B = {B:.2f} GPa")

    elif lattice_type == "hcp":
        # HCP returns extra c/a ratio
        v0, e0, B, a, c_over_a = module.plot_eos_with_lattice_constant_hcp(*module.metal_data[metal_name], metal_name)
        print(f"{metal_name} HCP: a = {a:.3f} Å, c/a = {c_over_a:.3f}, v0 = {v0:.2f} Å³, B = {B:.2f} GPa")

if __name__ == "__main__":
    main()
