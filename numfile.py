"""Summarize whitespace-separated numbers."""
import math


def parse(text):
    values = [float(item) for item in text.split()]
    if not values:
        raise ValueError("empty input")
    return values


def summarize(values, bounds=False):
    total = math.fsum(values)
    result = dict(count=len(values), total=total, mean=total / len(values))
    if bounds:
        result.update(low=min(values), high=max(values))
    return result
