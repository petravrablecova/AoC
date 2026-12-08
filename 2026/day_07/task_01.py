# https://adventofcode.com/2026/day/7

from re import match
from collections import deque

with open("input.txt") as f:
    instructions = f.read().splitlines()

def parse_instruction(instruction):
    what = instruction.split()[0]

    if m := match(r'.* is at (\d+),\s*(\d+)', instruction):
        return what, {"at": [int(m.group(1)), int(m.group(2))]}
    elif m := match(r'.* is ([+-]\d+),\s*([+-]\d+) from (\w+)', instruction):
        return what, {"from": {'what': m.group(3), 'offset': [int(m.group(1)), int(m.group(2))]}}
    elif m := match(r'.* is between (\w+) and (\w+)', instruction):
        return what, {"between": [m.group(1), m.group(2)]}
    else:
        raise ValueError(f"Invalid instruction: {instruction}")

instructions = dict(map(parse_instruction, instructions))
coordinates = dict()

q = deque(["SHOVEL"])
seen = set()
while q:
    what = q.popleft()
    if "at" in instructions[what]:
        coordinates[what] = instructions[what]["at"]
        seen.add(what)
        continue
    elif "from" in instructions[what]:
        from_what = instructions[what]["from"]["what"]
        if from_what not in seen:
            q.append(from_what)
            q.append(what)
        else:
            offset = instructions[what]["from"]["offset"]
            coordinates[what] = [coordinates[from_what][0] + offset[0], coordinates[from_what][1] + offset[1]]
            seen.add(what)
        continue
    elif "between" in instructions[what]:
        a, b = instructions[what]["between"]
        if a not in seen or b not in seen:
            if a not in seen:
                q.append(a)
            if b not in seen:
                q.append(b)
            q.append(what)
        else:
            coordinates[what] = [(coordinates[a][0] + coordinates[b][0]) // 2, (coordinates[a][1] + coordinates[b][1]) // 2]
            seen.add(what)
        continue

print(coordinates['SHOVEL'])