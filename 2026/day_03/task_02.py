# https://adventofcode.com/2026/day/3#part2

with open("input.txt") as f:
    tree_map = f.read().splitlines()

max_square_size = max(len(tree_map[0]), len(tree_map))

no_of_squares = 0
for s in range(1, max_square_size):
    for row in range(len(tree_map) - s):
        for col in range(len(tree_map[0]) - s):
            for i in range(1, s+1):
                j = s - i
                if tree_map[row][col + i] == tree_map[row + i][col + s] == tree_map[row + j][col] == tree_map[row + s][col + j] == "#":
                    no_of_squares += 1

print(no_of_squares)