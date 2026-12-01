# SPDX-License-Identifier: MIT
# Copyright (c) 2025 EnriquePH

"""
oeis_tools: read and manipulate data from OEIS.org.

This package provides an object-oriented interface to fetch, parse, and
work with integer sequences from the Online Encyclopedia of Integer
Sequences (OEIS). It follows PEP 8 style guidelines and emphasizes OOP
principles for extensibility.

Key components:
- Sequence: core class to represent and work with OEIS sequences.

Example usage:
    from oeis_tools import Sequence

    seq = Sequence("A000045")  # Fetch Fibonacci sequence
    print(seq.data[:12])  # Output first 12 terms

For more details, refer to the documentation in individual modules.
"""

from .__version__ import __version__
from .bfile import BFile
from .sequence import Sequence
from .utils import (
    OEIS_URL,
    check_id,
    oeis_bfile,
    oeis_keyword_description,
    oeis_url,
)

__all__ = [
    "__version__",
    "check_id",
    "oeis_bfile",
    "oeis_url",
    "oeis_keyword_description",
    "OEIS_URL",
    "BFile",
    "Sequence",
]
