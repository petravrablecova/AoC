# https://adventofcode.com/2026/day/1

from math import prod

with open("input.txt") as f:
    ids = f.read().splitlines()

ids = list(map(int, ids))
occurence = {id: 0 for id in ids}

for id in ids:
    occurence[id] += 1

sorted_occurence = sorted(occurence, key=lambda x: occurence[x], reverse=True)
print(prod(sorted_occurence[:3]))