# https://adventofcode.com/2026/day/10#part2

from collections import deque
from heapq import heappop, heappush
from math import prod

import networkx as nx

with open("input.txt") as f:
    regions = [block.splitlines() for block in f.read().strip().split("\n\n")]

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
results = []

for grid in regions:
    cells = {(r, c): tile for r, line in enumerate(grid) for c, tile in enumerate(line) if tile != "#"}

    board = nx.Graph()
    board.add_nodes_from(cells)
    board.add_edges_from(((r, c), n) for r, c in cells for n in ((r + 1, c), (r, c + 1)) if n in cells)

    coords = list(cells)
    index = {pos: i for i, pos in enumerate(coords)}

    start_state = []
    shelters = set()
    for pos, tile in cells.items():
        if tile == "@":
            start_state.append(index[pos])
        elif tile == "S":
            shelters.add(index[pos])
    start_state = tuple(sorted(start_state))

    next_idx = [[0] * len(coords) for _ in directions]
    for i, (r, c) in enumerate(coords):
        for d, (dr, dc) in enumerate(directions):
            next_idx[d][i] = index.get((r + dr, c + dc), i)

    rank = [
        {
            i: order
            for order, i in enumerate(
                sorted(range(len(coords)), key=lambda i: coords[i][0] * dr + coords[i][1] * dc)
            )
        }
        for dr, dc in directions
    ]

    # Admissible lower bound: each robot needs at least its nearest-shelter distance.
    nearest = [10**9] * len(coords)
    queue = deque(shelters)
    for s in shelters:
        nearest[s] = 0
    while queue:
        u = queue.popleft()
        for v in board.neighbors(coords[u]):
            vi = index[v]
            if nearest[vi] == 10**9:
                nearest[vi] = nearest[u] + 1
                queue.append(vi)

    def heuristic(state):
        return max(nearest[i] for i in state)

    frontier = [(heuristic(start_state), 0, start_state)]
    best = {start_state: 0}
    answer = None

    while frontier:
        _, dist, state = heappop(frontier)
        if dist != best[state]:
            continue
        if all(i in shelters for i in state):
            answer = dist
            break

        for d in range(4):
            occupied = set(state)
            moved_away = set()
            next_positions = []

            for i in sorted(state, key=rank[d].__getitem__, reverse=True):
                to = next_idx[d][i]
                if to == i:
                    next_positions.append(i)
                    continue
                if to in occupied and to not in moved_away:
                    next_positions.append(i)
                    continue
                next_positions.append(to)
                moved_away.add(i)

            next_state = tuple(sorted(next_positions))
            new_dist = dist + 1
            if new_dist < best.get(next_state, 10**18):
                best[next_state] = new_dist
                heappush(frontier, (new_dist + heuristic(next_state), new_dist, next_state))

    results.append(answer)

print(prod(results))