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

from itertools import permutations
from pathlib import Path

input = Path(__file__).parent / "input"

people: set[str] = set()
edges: dict[tuple[str, str], int] = {}
ME = "__me"

with input.open() as f:
    for line in f:
        line = line.strip().strip(".")
        if not line:
            continue

        tokens = line.split(" ")
        person1 = tokens[0]
        person2 = tokens[-1]
        sign = -1 if tokens[2] == "lose" else 1
        amount = sign * int(tokens[3])

        edges[person1, person2] = amount
        people.add(person1)
        people.add(person2)

        edges[person1, ME] = 0
        edges[ME, person1] = 0
        edges[person2, ME] = 0
        edges[ME, person2] = 0


def max_happiness(people: set[str], edges: dict[tuple[str, str], int]):
    M = -1
    for p in permutations(people):
        happiness = 0
        for i in range(-1, len(p) - 1, 1):
            happiness += edges[p[i], p[i + 1]]
            happiness += edges[p[i + 1], p[i]]

        M = max(M, happiness)

    return M


print("1:", max_happiness(people, edges))
print("2:", max_happiness({*people, ME}, edges))
