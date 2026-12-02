### ADVENT OF CODE - DAY 2 ########################

# -- Libraries ------------------------

import os

# -- Load data ------------------------

with open(os.path.join("2026", "day_02", "input_day02.txt")) as f:
    input = f.read()

# -- Part 1 ------------------------

# Starting at a red waypoint, what distance would the program cause the robot to travel?

waypoints = "roygbv"
waypoints2 = waypoints + waypoints

distance = 0
for c in input:
    distance_in_path = distance % len(waypoints)
    index = waypoints2.find(c, distance_in_path + 1)
    distance += index - distance_in_path

print(distance)


# -- Part 2 ------------------------

# Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?

distance_rearranged = len(input) * 6 - 5

print(distance_rearranged)
