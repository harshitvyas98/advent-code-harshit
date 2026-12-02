"""Day 2: Fulminating Farmland — both parts."""
from collections import Counter
from pathlib import Path
import sys

COLORS = "roygbv"


def distance(program: str) -> int:
    current = total = 0
    for color in program:
        target = COLORS.index(color)
        total += (target - current) % len(COLORS) or len(COLORS)
        current = target
    return total


def greedy_distance(program: str) -> int:
    remaining = Counter(program)
    current = total = 0
    for _ in program:
        # Choose the furthest reachable color that still has instructions.
        for step in range(len(COLORS), 0, -1):
            target = (current + step) % len(COLORS)
            color = COLORS[target]
            if remaining[color]:
                remaining[color] -= 1
                current = target
                total += step
                break
    return total


def solve(data: str) -> tuple[int, int]:
    program = "".join(data.split())
    return distance(program), greedy_distance(program)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("day02.txt")
    part1, part2 = solve(path.read_text())
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
