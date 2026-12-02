# https://adventofcode.com/2026/day/2#part2

waypoints = "roygbv"

with open("input0.txt") as f:
    program = f.read().splitlines()[0]

chars = {w: 0 for w in waypoints}
for c in program:
    chars[c] += 1

distance = 0
curr_pos = 1

for c in program:
    next_dists = [0] * len(waypoints)
    for i in range(len(waypoints)):
        next_pos = i + 1
        next_dists[i] = next_pos + (6 if next_pos <= curr_pos else 0) - curr_pos

    for w in waypoints:
        i_of_max_dist = next_dists.index(max(next_dists))
        if chars[waypoints[i_of_max_dist]] == 0:
            next_dists[i_of_max_dist] = -1
        else:
            break

    chars[waypoints[i_of_max_dist]] -= 1
    distance += next_dists[i_of_max_dist]
    curr_pos = i_of_max_dist + 1

print(distance)