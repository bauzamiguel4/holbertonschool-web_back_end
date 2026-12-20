#!/usr/bin/env python3
"""Module containing a duck-typed function to return element lengths."""

from typing import Iterable, List, Sequence, Tuple


def element_length(lst: Iterable[Sequence]) -> List[Tuple[Sequence, int]]:
    """Return a list of tuples pairing each sequence with its length."""
    return [(i, len(i)) for i in lst]
