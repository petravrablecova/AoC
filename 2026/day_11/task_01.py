# https://adventofcode.com/2026/day/11

with open("input0.txt") as f:
    software = f.read().splitlines()

for i, line in enumerate(software):
    if 'if' in line:
        software[i] += ' else acc'

acc=2026

exec("\n".join(software))

print(acc)