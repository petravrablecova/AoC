# https://adventofcode.com/2026/day/6

import networkx as nx

with open("input.txt") as f:
    lights = f.read().splitlines()

G = nx.Graph()
for light in lights:
    from_l, to_l = light.split("-")
    to_l = to_l.strip().split(",")
    G.add_edges_from([(from_l, l) for l in to_l])

centers = nx.center(G)
print(centers)
