#!/usr/bin/env python
import sys
from LatticeConstantEOS import bcc, fcc, hcp

def main():
    if len(sys.argv) != 3:
        print("Usage: LatticeConstantEOS <Metal> <PackingType>")
        sys.exit(1)

    metal = sys.argv[1]
    packing = sys.argv[2].lower()

    if packing == "bcc":
        bcc.run_bcc(metal)
    elif packing == "fcc":
        fcc.run_fcc(metal)
    elif packing == "hcp":
        hcp.run_hcp(metal)
    else:
        print("Packing type must be one of: bcc, fcc, hcp")
        sys.exit(1)

if __name__ == "__main__":
    main()
