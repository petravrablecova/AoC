# https://adventofcode.com/2026/day/4
# brute force solution, but works for the given input

from itertools import product
from math import ceil
from re import compile

with open("input0.txt") as f:
    barcodes = f.read().splitlines()

min_no_of_instructions = []

for b in barcodes:
    unique_letters = set(b) - {'?'}
    if unique_letters == set():
        min_no_of_instructions.append(1)
        continue

    pattern = compile(b.replace("?", "."))

    for i in range(len(unique_letters), len(b)+1):
        min_found=False
        options = product(unique_letters, repeat=i)
        subpattern = compile(b[:i].replace("?", "."))
        options = [o for o in options if subpattern.match("".join(o))]
        options = [o for o in options if len(set(o)) == len(unique_letters)]
        options = list(map(lambda o: o * ceil(len(b)/i), options))

        for option in options:
           if pattern.match("".join(option)):
                min_no_of_instructions.append(i)
                min_found=True
                break
        if min_found:
            break

print(sum(min_no_of_instructions))