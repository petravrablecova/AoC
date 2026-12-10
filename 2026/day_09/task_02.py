# https://adventofcode.com/2026/day/9#part2

from ortools.sat.python import cp_model

PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
CONNECTIONS = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
}
SHAPES = {frozenset(dirs): tile for tile, dirs in CONNECTIONS.items()}

with open("input.txt") as f:
    board = f.read().splitlines()

cells = [(r, c) for r, line in enumerate(board) for c, tile in enumerate(line) if tile != "#"]
index = {cell: i for i, cell in enumerate(cells)}

model = cp_model.CpModel()
# arc[a, d]: the loop goes from cell a to its neighbor in direction d
arc = {}
for (r, c) in cells:
    for d in (DOWN, RIGHT):
        other = (r + d[0], c + d[1])
        if other in index:
            arc[(r, c), d] = model.new_bool_var("")
            arc[other, (-d[0], -d[1])] = model.new_bool_var("")

# one closed loop through every trace
model.add_circuit([(index[a], index[(a[0] + d[0], a[1] + d[1])], lit) for (a, d), lit in arc.items()])

# traces that are not damaged keep their shape
for (r, c) in cells:
    tile = board[r][c]
    if tile not in CONNECTIONS:
        continue
    for d in (UP, DOWN, LEFT, RIGHT):
        back = ((r + d[0], c + d[1]), (-d[0], -d[1]))
        used = arc[(r, c), d] + arc[back] if back in arc else 0
        model.add(used == (1 if d in CONNECTIONS[tile] else 0))

solver = cp_model.CpSolver()
if solver.solve(model) not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    raise ValueError("No single loop fits this board")

print_time = 0
for (r, c) in cells:
    dirs = frozenset(
        d for d in (UP, DOWN, LEFT, RIGHT)
        if ((r, c), d) in arc
        and (solver.value(arc[(r, c), d]) or solver.value(arc[(r + d[0], c + d[1]), (-d[0], -d[1])]))
    )
    print_time += PRINT_TIMES[SHAPES[dirs]] * (1 + r + 1000 * c)

print(print_time)