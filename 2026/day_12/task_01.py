# https://adventofcode.com/2026/day/12

import networkx as nx

with open("input.txt") as f:
    schematic = f.read().splitlines()

recursive_rooms = dict()
mundane_rooms = dict()
room_size = len(schematic[2])
for i in range(0,len(schematic),(5+2*room_size)):
    room = schematic[i:i+5+2*room_size]
    room_id = room[0].split('"')[1]
    recursive_rooms[room_id] = room[2:2+room_size]
    mundane_rooms[room_id] = room[3+room_size:3+2*room_size]

def expand_room(room_id, expansions=0):
    """Return the grid size and a function that calculates individual cells."""
    size = room_size ** (expansions + 2)
    block_sizes = tuple(room_size ** power for power in range(expansions + 1, 0, -1))

    def get_cell(row, col):
        if row < 0:
            row += size
        if col < 0:
            col += size

        room = room_id
        for block_size in block_sizes:
            room = recursive_rooms[room][row // block_size][col // block_size]
            row %= block_size
            col %= block_size
        return mundane_rooms[room][row][col]

    return size, get_cell

def room_distances():
    """Find exact distances between the four doors of each mundane room."""
    distances = {}
    doors = {}
    for room_id, grid in mundane_rooms.items():
        sides = [
            [(0, c) for c in range(room_size) if grid[0][c] == "."],
            [(r, room_size - 1) for r in range(room_size) if grid[r][-1] == "."],
            [(room_size - 1, c) for c in range(room_size) if grid[-1][c] == "."],
            [(r, 0) for r in range(room_size) if grid[r][0] == "."],
        ]
        if any(len(side) != 1 for side in sides):
            raise ValueError(f"Room {room_id!r} must have one door on each side")
        doors[room_id] = tuple(side[0] for side in sides)
        graph = nx.grid_2d_graph(room_size, room_size)
        graph.remove_nodes_from(
            (r, c) for r in range(room_size) for c in range(room_size) if grid[r][c] == "#"
        )
        distances[room_id] = side_distances(graph, [[door] for door in doors[room_id]])
    return doors, distances


def side_distances(graph, ports):
    matrix = []
    for sources in ports:
        distances = nx.multi_source_dijkstra_path_length(graph, sources, weight="weight")
        matrix.append(tuple(
            min(distances.get(port, float("inf")) for port in targets)
            for targets in ports
        ))
    return tuple(matrix)


def combine_room(layout, child_distances, doors, relaxed):
    """Summarize a room by distances between its four outer sides."""
    graph = nx.Graph()
    directions = ((-1, 0), (0, 1), (1, 0), (0, -1))
    for row in range(room_size):
        for col in range(room_size):
            matrix = child_distances[layout[row][col]]
            for side, (dr, dc) in enumerate(directions):
                node = (row, col, side)
                graph.add_node(node)
                for other in range(4):
                    if other != side and matrix[side][other] != float("inf"):
                        graph.add_edge(node, (row, col, other), weight=matrix[side][other])
                nr, nc = row + dr, col + dc
                if 0 <= nr < room_size and 0 <= nc < room_size:
                    graph.add_edge(node, (nr, nc, (side + 2) % 4), weight=1)

    if relaxed:
        ports = [
            [(0, col, 0) for col in range(room_size)],
            [(row, room_size - 1, 1) for row in range(room_size)],
            [(room_size - 1, col, 2) for col in range(room_size)],
            [(row, 0, 3) for row in range(room_size)],
        ]
    else:
        ports = [[(row, col, side)] for side, (row, col) in enumerate(doors)]

    return side_distances(graph, ports)


def shortest_path(room_id, expansions=0):
    """Return a certified shortest distance without constructing the full map."""
    doors, base = room_distances()
    common_doors = next(iter(doors.values()))

    # Relaxed side-to-side distances can teleport along a side, so are lower bounds.
    # Fixed doorway positions describe real routes, so are upper bounds.
    lower = upper = base
    for _ in range(expansions + 1):
        previous_upper = upper
        lower = {
            name: combine_room(layout, lower, common_doors, relaxed=True)
            for name, layout in recursive_rooms.items()
        }
        upper = {
            name: combine_room(layout, upper, common_doors, relaxed=False)
            for name, layout in recursive_rooms.items()
        }

    # The start and end may be anywhere on the outer sides.
    upper_bound = combine_room(
        recursive_rooms[room_id],
        previous_upper,
        common_doors,
        relaxed=True,
    )[3][1]
    return None if upper_bound == float("inf") else upper_bound

print(shortest_path("T", expansions=8))