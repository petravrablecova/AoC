# https://adventofcode.com/2026/day/4#part2

with open("input.txt") as f:
    barcodes = f.read().splitlines()

b = ''.join(barcodes)

for i in range(1, len(b) + 1):
    if all(
        len(set(b[j::i]) - {'?'}) <= 1
        for j in range(i)
    ):
        print(i)
        break