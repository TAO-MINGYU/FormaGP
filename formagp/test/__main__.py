"""CLI for running FormaGP's test suite."""

import argparse

from . import *

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "test",
        nargs="*",
        help="DEPRECATED. Use `python -m formagp test [tests...]` instead.",
    )
