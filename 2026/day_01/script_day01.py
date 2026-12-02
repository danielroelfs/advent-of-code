### ADVENT OF CODE - DAY 1 ########################

# -- Libraries ------------------------

import os

import polars as pl

# -- Load data ------------------------

input = pl.read_csv(
    os.path.join("2026", "day_01", "input_day01.txt"),
    has_header=False,
    new_columns=["id"],
)

# -- Part 1 ------------------------

# What do you get if you multiply together the three IDs which appear most often?

print(input.group_by("id").len("n").sort("n").tail(3).product().get_column("id")[0])

# -- Part 2 ------------------------

# What do you get if you multiply together the three IDs which appear least often?

print(input.group_by("id").len("n").sort("n").head(3).product().get_column("id")[0])
