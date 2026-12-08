# https://adventofcode.com/2026/day/7#part2

from re import match
from fractions import Fraction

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

def equation(*terms):
    row = dict()
    for what, coefficient in terms:
        row[what] = row.get(what, 0) + Fraction(coefficient)
    return row

def to_equation(what, rule, axis):
    # Each instruction is a linear equation: sum(coefficient * coordinate) = constant
    if "at" in rule:
        return equation((what, 1)), Fraction(rule["at"][axis])
    elif "from" in rule:
        return equation((what, 1), (rule["from"]["what"], -1)), Fraction(rule["from"]["offset"][axis])
    elif "between" in rule:
        a, b = rule["between"]
        return equation((what, 2), (a, -1), (b, -1)), Fraction(0)

def solve(rules, axis, target):
    # Gauss-Jordan elimination; every pivot row contains its pivot and only non-pivot unknowns
    pivots = dict()
    for what, rule in rules:
        row, constant = to_equation(what, rule, axis)

        for name in [name for name in row if name in pivots]:
            factor = row.pop(name)
            pivot_row, pivot_constant = pivots[name]
            for other, coefficient in pivot_row.items():
                if other != name:
                    row[other] = row.get(other, 0) - factor * coefficient
            constant -= factor * pivot_constant

        row = {name: coefficient for name, coefficient in row.items() if coefficient}
        if not row:
            if constant:
                raise ValueError("Inconsistent instructions")
            continue

        pivot, pivot_coefficient = next(iter(row.items()))
        row = {name: coefficient / pivot_coefficient for name, coefficient in row.items()}
        constant /= pivot_coefficient

        for name, (other_row, other_constant) in pivots.items():
            if pivot in other_row:
                factor = other_row.pop(pivot)
                for other, coefficient in row.items():
                    if other != pivot:
                        other_row[other] = other_row.get(other, 0) - factor * coefficient
                other_row = {n: c for n, c in other_row.items() if c}
                pivots[name] = (other_row, other_constant - factor * constant)

        pivots[pivot] = (row, constant)

    row, constant = pivots.get(target, (None, None))
    if row != {target: 1}:
        raise ValueError(f"{target} is not uniquely determined")
    return constant


rules = list(map(parse_instruction, instructions))
x, y = (solve(rules, axis, "X") for axis in range(2))
print(f"{x},{y}")