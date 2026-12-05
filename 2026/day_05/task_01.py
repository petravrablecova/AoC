# https://adventofcode.com/2026/day/5

from collections import deque

# A, *A, /A, A->B, oct, bskp
def no(input, a):
    return a if input == 0 else int(f'{input}{a}')

def mul_a(input, a):
    return input * a

def div_a(input, a):
    return input // a

def arrow_a(input, a, b):
    return int(f'{input}'.replace(f'{a}', f'{b}'))

def oct_b(input):
    return int(oct(input)[2:])

def bksp(input):
    return 0 if len(str(input)) == 1 else int(str(input)[:-1])

with open("input.txt") as f:
    buttons = f.read().splitlines()[0].split()
buttons = list(set(buttons))

functions = {}

for button in buttons:
    if button[1:-1].startswith('*'):
        functions[button] = lambda input, a=int(button[2:-1]): mul_a(input, a)
    elif button[1:-1].startswith('/'):
        functions[button] = lambda input, a=int(button[2:-1]): div_a(input, a)
    elif '->' in button:
        a, b = button[1:-1].split('->')
        functions[button] = lambda input, a=int(a), b=int(b): arrow_a(input, a, b)
    elif button[1:-1] == 'oct':
        functions[button] = oct_b
    elif button[1:-1] == 'bksp':
        functions[button] = bksp
    else:
        functions[button] = lambda input, a=int(button[1:-1]): no(input, a)

seen = {0}
queue = deque([(0, 0)])  # (display value, presses)

while queue:
    current, presses = queue.popleft()

    if presses == 3:
        continue

    for button in buttons:
        result = functions[button](current)

        if result >= 10000:
            continue

        if result not in seen:
            seen.add(result)
            queue.append((result, presses + 1))

print(sum(seen))