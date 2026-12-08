"""Command line entry: ``python -m cptnhk``."""

import argparse
import sys

from cptnhk import __version__


def main(argv: list[str] | None = None) -> int:
    """Parse the arguments and run; ``-V`` or ``--version`` prints the version number and exits."""
    parser = argparse.ArgumentParser(prog="cptnhk", description=__doc__)
    parser.add_argument("-V", "--version", action="version", version=__version__)
    parser.parse_args(argv)
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
