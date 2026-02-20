#!/usr/bin/env python3
"""
summarize_numbers.py

Summarize a comma-separated list of numbers.

Examples:
  python summarize_numbers.py "1,2,3,4"
  python summarize_numbers.py " 10, 5, 7.5 "
"""

from __future__ import annotations

import sys
import statistics
from typing import List


def parse_numbers(text: str) -> List[float]:
    """Turn '1, 2,3.5' into [1.0, 2.0, 3.5]."""
    parts = [p.strip() for p in text.split(",")]
    nums: List[float] = []
    for p in parts:
        if p:  # skip empty parts
            nums.append(float(p))
    return nums


def summarize(nums: List[float]) -> str:
    """Return a readable summary of the numbers."""
    if not nums:
        raise ValueError("No numbers provided.")

    count = len(nums)
    minimum = min(nums)
    maximum = max(nums)
    mean = sum(nums) / count
    median = statistics.median(nums)

    return (
        f"count:  {count}\n"
        f"min:    {minimum}\n"
        f"max:    {maximum}\n"
        f"mean:   {mean}\n"
        f"median: {median}\n"
    )


def main() -> int:
    if len(sys.argv) != 2:
        print('Usage: python summarize_numbers.py "1,2,3,4"')
        return 2

    nums = parse_numbers(sys.argv[1])
    print(summarize(nums))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
