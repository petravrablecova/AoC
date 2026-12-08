# https://adventofcode.com/2026/day/8

with open("input.txt") as f:
    inputs = f.read().splitlines()
seed = inputs[0].split(": ")[-1]
password_start, password_length = [int(x.split(": ")[-1]) for x in inputs[1:]]

i = 0
while password_start+password_length > len(seed):
    seed += (seed[i:i+i+1][::-1])
    i += 1

print(seed[password_start-1:password_start-1+password_length])