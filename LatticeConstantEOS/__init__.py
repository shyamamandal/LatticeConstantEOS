# LatticeConstantEOS/__init__.py

"""
LatticeConstantEOS Package
=========================
Functions to fit Equation of State (EOS) for FCC, BCC, and HCP lattices
and calculate lattice constants from energy vs. volume data.
"""

from .fcc import plot_eos_fcc
from .bcc import plot_eos_bcc
from .hcp import plot_eos_hcp

__all__ = [
    "plot_eos_fcc",
    "plot_eos_bcc",
    "plot_eos_hcp"
]
