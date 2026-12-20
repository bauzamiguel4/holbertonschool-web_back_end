#!/usr/bin/env python3
"""Module containing a coroutine using async comprehension."""

from typing import List

async_generator = __import__('0-async_generator').async_generator


async def async_comprehension() -> List[float]:
    """Collect 10 random floats from async_generator and return them."""
    return [value async for value in async_generator()]
