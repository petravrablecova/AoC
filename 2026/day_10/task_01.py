# https://adventofcode.com/2026/day/10

from math import prod

import networkx as nx

with open("input.txt") as f:
    regions = [block.splitlines() for block in f.read().strip().split("\n\n")]

results = []
for grid in regions:
    cells = {(r, c): tile for r, line in enumerate(grid) for c, tile in enumerate(line) if tile != "#"}
    G = nx.Graph()
    G.add_nodes_from(cells)
    G.add_edges_from(((r, c), n) for r, c in cells for n in ((r + 1, c), (r, c + 1)) if n in cells)

    B = nx.Graph()
    for robot in (cell for cell, tile in cells.items() if tile == "@"):
        for cell, d in nx.single_source_shortest_path_length(G, robot).items():
            if cells[cell] == "S":
                B.add_edge(("@", robot), ("S", cell), weight=-d)
    matching = nx.max_weight_matching(B, maxcardinality=True)
    results.append(-sum(B.edges[edge]["weight"] for edge in matching))

print(prod(results))