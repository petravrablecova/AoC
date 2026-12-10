# https://adventofcode.com/2026/day/9

PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)
CONNECTIONS = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
}
SHAPES = {frozenset(dirs): tile for tile, dirs in CONNECTIONS.items()}


def neighbor(cell, d):
    return cell[0] + d[0], cell[1] + d[1]


def link(cell, d):
    return frozenset({cell, neighbor(cell, d)})


with open("input.txt") as f:
    board = f.read().splitlines()

cells = {(r, c) for r, line in enumerate(board) for c, tile in enumerate(line) if tile != "#"}

# True = the two tiles are connected, False = they are not, missing = unknown
links = {}
for cell in cells:
    tile = board[cell[0]][cell[1]]
    for d in DIRECTIONS:
        if neighbor(cell, d) not in cells:
            links[link(cell, d)] = False
        elif tile in CONNECTIONS:
            links[link(cell, d)] = d in CONNECTIONS[tile]

# every trace connects in exactly two directions
queue = list(cells)
while queue:
    cell = queue.pop()
    own = [link(cell, d) for d in DIRECTIONS]
    unknown = [lnk for lnk in own if lnk not in links]
    connected = sum(links.get(lnk, False) for lnk in own)
    if connected == 2:
        value = False
    elif connected + len(unknown) == 2:
        value = True
    else:
        continue
    for lnk in unknown:
        links[lnk] = value
        queue.extend(c for c in lnk if c in cells)

print_time = 0
for cell in cells:
    dirs = frozenset(d for d in DIRECTIONS if links.get(link(cell, d)))
    if dirs in SHAPES:
        print_time += PRINT_TIMES[SHAPES[dirs]] * (1 + cell[0] + 1000 * cell[1])

print(print_time)