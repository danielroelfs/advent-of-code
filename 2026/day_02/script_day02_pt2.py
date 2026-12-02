import os

with open(os.path.join("2026", "day_02", "input_day02.txt")) as f:
    input = f.read()

distance_rearranged = len(input) * 6 - 5

print(distance_rearranged)
