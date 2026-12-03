# https://adventofcode.com/2026/day/3

with open("input.txt") as f:
    tree_map = f.read().splitlines()

max_square_size = max(len(tree_map[0]), len(tree_map))

no_of_squres = 0
for s in range(1, max_square_size):
    for row in range(len(tree_map) - s):
        for col in range(len(tree_map[0]) - s):
            if tree_map[row][col] == tree_map[row][col + s] == tree_map[row + s][col] == tree_map[row + s][col + s] == "#":
                no_of_squres += 1

print(no_of_squres)