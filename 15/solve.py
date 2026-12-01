# This file is part of advent-of-code-2015. It contains solutions
# to adventofcode.com's 2015 problems.
# Copyright (C) 2026, Luca Schnellmann <oss@lusc.ch>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import re
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

input = Path(__file__).parent / "input"


@dataclass(kw_only=True, frozen=True)
class Ingredient:
    name: str
    capacity: int
    durability: int
    flavour: int
    texture: int
    calories: int


re_prop_split = re.compile(r"[,\s]+")

ingredients: list[Ingredient] = []

with input.open() as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        name, properties = line.split(":")
        name = name.strip()
        properties = re_prop_split.split(properties.strip())
        capacity = int(properties[1])
        durability = int(properties[3])
        flavour = int(properties[5])
        texture = int(properties[7])
        calories = int(properties[9])

        ingredients.append(
            Ingredient(
                name=name,
                capacity=capacity,
                durability=durability,
                flavour=flavour,
                texture=texture,
                calories=calories,
            )
        )


def sum_combinations(k: int, n: int) -> Iterable[tuple[int, ...]]:
    if k == 1:
        yield (n,)
        return

    for i in range(n + 1):
        for sub in sum_combinations(k - 1, n - i):
            yield (i,) + sub


M1 = -1
M2 = -1

for p in sum_combinations(len(ingredients), 100):
    ca = 0
    du = 0
    fl = 0
    te = 0
    cl = 0

    for ing, mul in zip(ingredients, p):
        ca += ing.capacity * mul
        du += ing.durability * mul
        fl += ing.flavour * mul
        te += ing.texture * mul
        cl += ing.calories * mul

    ca = max(0, ca)
    du = max(0, du)
    fl = max(0, fl)
    te = max(0, te)

    tot = ca * du * fl * te
    M1 = max(tot, M1)

    if cl == 500:
        M2 = max(tot, M2)

print("1:", M1)
print("2:", M2)
