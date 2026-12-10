from pathlib import Path

INPUT = Path(__file__).with_name("input.txt").read_text()


def solve(text: str) -> int:
    return 0

if __name__ == "__main__":
    print(f"Part 1: {solve(INPUT)}")
