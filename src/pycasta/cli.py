"""Launchers for the legacy pycasta scripts.

The legacy modules import each other as top-level modules (for example
``from config import ...``), so the package directory must be on ``sys.path``
before they are loaded. Paths in config.py (``data/bounded``, ``results``) are
relative to the current working directory.
"""
import os
import shutil
import sys

PKG_DIR = os.path.dirname(os.path.abspath(__file__))


def _prepare():
    if PKG_DIR not in sys.path:
        sys.path.insert(0, PKG_DIR)


def main():
    """Run the analysis on ./data/bounded (and ./data/unbounded if present)."""
    _prepare()
    from run_analysis import main as run_main

    return run_main()


def demo():
    """Copy the example PDB files to ./data and run the analysis on them."""
    src = os.path.join(PKG_DIR, "data")
    if not os.path.isdir(src):
        sys.exit("Example data not found in the installed package.")
    dst = os.path.join(os.getcwd(), "data")
    shutil.copytree(src, dst, dirs_exist_ok=True)
    print(f"Example data copied to {dst}")
    return main()
