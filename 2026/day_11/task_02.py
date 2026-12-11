# https://adventofcode.com/2026/day/11#part2

with open("input.txt") as f:
    software = f.read().splitlines()

# Values that can produce the target after all instructions.
ranges = [(2026, 2026)]

for line in reversed(software):
    instruction, _, condition = line.partition(" if ")
    parts = instruction.split()

    if condition:
        _, operator, threshold = condition.split()
        threshold = int(threshold)

    previous = []

    for lo, hi in ranges:
        # Reverse the arithmetic, assuming the instruction ran.
        if parts[2] == "acc":  # acc = acc + X
            x = int(parts[4])
            a, b = lo - x, hi - x
        else:                  # acc = X - acc
            x = int(parts[2])
            a, b = x - hi, x - lo

        if not condition:
            previous.append((a, b))
            continue

        # Restrict the reversed interval to values where it ran,
        # and the unchanged interval to values where it did not.
        if operator == "<":
            b = min(b, threshold - 1)
            lo = max(lo, threshold)
        else:
            a = max(a, threshold + 1)
            hi = min(hi, threshold)

        if a <= b:
            previous.append((a, b))
        if lo <= hi:
            previous.append((lo, hi))

    # Merge intervals to avoid counting the same value twice.
    previous.sort()
    ranges = []
    for lo, hi in previous:
        if ranges and lo <= ranges[-1][1] + 1:
            ranges[-1] = (ranges[-1][0], max(ranges[-1][1], hi))
        else:
            ranges.append((lo, hi))

print(sum(hi - lo + 1 for lo, hi in ranges))
