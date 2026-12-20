#!/usr/bin/env python3
"""Module containing a type-annotated function to build a key-value tuple."""

from typing import Tuple, Union


def to_kv(k: str, v: Union[int, float]) -> Tuple[str, float]:
    """Return a tuple of a string and the square of an int or float as a float."""
    return (k, float(v ** 2))
