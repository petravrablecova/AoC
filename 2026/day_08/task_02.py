# https://adventofcode.com/2026/day/8

from math import isqrt

with open("input.txt") as f:
    inputs = f.read().splitlines()
seed = inputs[0].split(": ")[-1]
password_start, password_length = [int(x.split(": ")[-1]) for x in inputs[1:]]
offset = 100000000000000
password_start = password_start + offset

def letter(seed, p):  # p is 0-based
    L = len(seed)
    while p >= L:
        j = p - L
        n = (isqrt(8 * j + 1) - 1) // 2   # number of steps that end before position p
        k = j - n * (n + 1) // 2          # index inside the block added by step n+1
        p = 2 * n - k                     # position this letter was copied from
    return seed[p]

print("".join(letter(seed, password_start - 1 + t) for t in range(password_length)))