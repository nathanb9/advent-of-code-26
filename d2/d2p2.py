from pathlib import Path

INPUT = Path(__file__).with_name("input.txt").read_text()

def solve(text: str) -> int:
    indx = 0

    srted_text = [c for c in text][0:-1]
    srted_text.sort(key=lambda x: dist('r', x, 6), reverse=True)

    text = "".join(srted_text)
    sum = dist('r', text[0],6)

    while indx < len(text) - 1:
        sum += dist(text[indx], text[indx + 1],6)
        indx += 1
    return sum


def dist(l1, l2, size):
    l_map = {'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}
    letters = ['r','o','y','g','b','v']

    if l_map[l2] - l_map[l1] > 0: # l1,l2
        return l_map[l2] - l_map[l1] #l2, l1
    if l_map[l2] - l_map[l1] < 0:
        to_end = (size - l_map[l1])
        return to_end + l_map[l2]
    return size

if __name__ == "__main__":
    print(f"Part 2: {solve(INPUT)}")
