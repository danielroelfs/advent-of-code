import os

import polars as pl

input = pl.read_csv(
    os.path.join("2026", "day_01", "input_day01.txt"),
    has_header=False,
    new_columns=["id"],
)

print(input.group_by("id").len("n").sort("n").head(3).product().get_column("id")[0])
