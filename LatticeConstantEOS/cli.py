import argparse
from .all_fcc_lattice_constant import calculate_fcc_lattice_constant
from .all_bcc_lattice_constant import calculate_bcc_lattice_constant
from .all_hcp_lattice_constant import calculate_hcp_lattice_constant


def main():
    parser = argparse.ArgumentParser(
        description="Calculate lattice constants using EOS fitting"
    )
    parser.add_argument(
        "--structure",
        choices=["fcc", "bcc", "hcp"],
        required=True,
        help="Crystal structure"
    )
    parser.add_argument(
        "--data",
        required=True,
        help="Energy–volume data file"
    )

    args = parser.parse_args()

    if args.structure == "fcc":
        calculate_fcc_lattice_constant(args.data)
    elif args.structure == "bcc":
        calculate_bcc_lattice_constant(args.data)
    elif args.structure == "hcp":
        calculate_hcp_lattice_constant(args.data)


if __name__ == "__main__":
    main()
