# https://adventofcode.com/2026/day/2

waypoints = "roygbv"

with open("input.txt") as f:
    program = f.read().splitlines()[0]

distance = 0
curr_pos = 1

for c in program:
    next_pos = waypoints.index(c) + 1
    next_dist = next_pos + (6 if next_pos <= curr_pos else 0) - curr_pos
    distance += next_dist
    curr_pos = next_pos

print(distance)