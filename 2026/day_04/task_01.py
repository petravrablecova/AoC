# https://adventofcode.com/2026/day/4

with open("input.txt") as f:
    barcodes = f.read().splitlines()

min_no_of_instructions = []

for b in barcodes:
    for i in range(1, len(b) + 1):
        if all(
            len(set(b[j::i]) - {'?'}) <= 1
            for j in range(i)
        ):
            min_no_of_instructions.append(i)
            break

print(sum(min_no_of_instructions))