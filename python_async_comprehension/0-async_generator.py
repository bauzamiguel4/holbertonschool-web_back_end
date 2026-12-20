#!/usr/bin/env python3
"""Module defining an async generator that yields random floats."""

import asyncio
import random
from typing import AsyncGenerator


async def async_generator() -> AsyncGenerator[float, None]:
    """Wait 1 second 10 times and yield a random float from 0 to 10."""
    for _ in range(10):
        await asyncio.sleep(1)
        yield random.uniform(0, 10)
