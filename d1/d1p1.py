from pathlib import Path

INPUT = Path(__file__).with_name("input1.txt").read_text()


def solve(text: str) -> int:
    lines = text.splitlines()
    freq = {}
    for line in lines:
        val = int(line)
        if val in freq:
            freq[val] += 1
        else:
            freq[val] = 0

    sorted_freq = sorted(freq.items(), key=lambda item: item[1])
    print(sorted_freq[0])
    return sorted_freq[0][0] * sorted_freq[1][0] * sorted_freq[2][0]


if __name__ == "__main__":
    print(f"Part 1: {solve(INPUT)}")
