#! /usr/bin/env python3
"""Ejecuta las pruebas de doctest del módulo pruebas_doctest."""

import doctest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pruebas_doctest

if __name__ == "__main__":
    doctest.testmod(pruebas_doctest, verbose=True)
