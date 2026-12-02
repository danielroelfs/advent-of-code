import os

with open(os.path.join("2026", "day_02", "input_day02.txt")) as f:
    input = f.read()

waypoints = "roygbv"
waypoints2 = waypoints + waypoints

distance = 0
for c in input:
    distance_in_path = distance % len(waypoints)
    index = waypoints2.find(c, distance_in_path + 1)
    distance += index - distance_in_path

print(distance)
