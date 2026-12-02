"""Day 1: Dusty Shed — both parts."""
from collections import Counter
from math import prod
from pathlib import Path
import sys


def solve(data: str) -> tuple[int, int]:
    counts = Counter(map(int, data.split()))
    ranked = counts.most_common()
    return (
        prod(item for item, _ in ranked[:3]),
        prod(item for item, _ in ranked[-3:]),
    )


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("day01.txt")
    part1, part2 = solve(path.read_text())
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
