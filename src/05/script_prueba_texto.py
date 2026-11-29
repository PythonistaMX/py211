#! /usr/bin/env python3
"""Aplica doctest.testfile al documento de prueba que acompaña a este script."""

import doctest
from pathlib import Path
import sys

DIRECTORIO = Path(__file__).resolve().parent
sys.path.insert(0, str(DIRECTORIO))
doctest.testfile(str(DIRECTORIO / "prueba.md"), module_relative=False, verbose=True)
