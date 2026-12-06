# https://adventofcode.com/2026/day/6#part2

import networkx as nx
from itertools import product

with open("input.txt") as f:
    lights = f.read().splitlines()

G = nx.Graph()
for light in lights:
    from_l, to_l = light.split("-")
    to_l = to_l.strip().split(",")
    G.add_edges_from([(from_l, l) for l in to_l])

anchors = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

corners = [node for node in G if G.degree[node] == 2]
a = corners[0]
da = nx.single_source_shortest_path_length(G, a)

b = min(corners[1:], key=da.get)  # adjacent corner
db = nx.single_source_shortest_path_length(G, b)
width = da[b]

def grid_position(node):
    x = (da[node] - db[node] + width) // 2
    y = da[node] - x
    return x, y

answers = set()

for swap, sx, sy in product((False, True), (1, -1), (1, -1)):
    def orient(node):
        x, y = grid_position(node)
        return (sx * y, sy * x) if swap else (sx * x, sy * y)

    x1, y1 = orient("1")
    offset = (anchors["1"][0] - x1, anchors["1"][1] - y1)

    def position(node):
        x, y = orient(node)
        return x + offset[0], y + offset[1]

    if all(position(node) == coords for node, coords in anchors.items()):
        answers.add(position("2026"))

print(answers.pop())