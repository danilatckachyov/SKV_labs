"""Summarize whitespace-separated numbers."""
import math


def parse(text):
    values = [float(item) for item in text.split()]
    if not values:
        raise ValueError("empty input")
    if not all(map(math.isfinite, values)):
        raise ValueError("use finite numbers")
    return values


def summarize(values, bounds=False):
    total = math.fsum(values)
    result = dict(count=len(values), total=total, mean=total / len(values))
    if bounds:
        result.update(low=min(values), high=max(values))
    return result


def main():
    import argparse
    import json
    import os
    from pathlib import Path
    import sys

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="UTF-8 path or - for stdin")
    path = parser.parse_args().file
    try:
        data = sys.stdin.buffer.read() if path == "-" else Path(path).read_bytes()
        numbers = parse(data.decode("utf-8-sig"))
        print(json.dumps(summarize(numbers, os.getenv("SHOW_BOUNDS") == "1"), allow_nan=False))
    except (ValueError, OSError, OverflowError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
