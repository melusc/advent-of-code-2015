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
from pathlib import Path

input = Path(__file__).parent / "input"

lights1 = [[False for _ in range(1000)] for _ in range(1000)]
lights2 = [[0 for _ in range(1000)] for _ in range(1000)]

re_coords = re.compile(r"\d+")

with input.open() as f:
    for line in f:
        line = line.strip()

        x1, y1, x2, y2 = [int(c[0]) for c in re_coords.finditer(line)]

        x1, x2 = min(x1, x2), max(x1, x2)
        y1, y2 = min(y1, y2), max(y1, y2)

        act = (
            "turn_off"
            if line.startswith("turn off")
            else "turn_on"
            if line.startswith("turn on")
            else "toggle"
        )

        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                if act == "turn_off":
                    lights1[y][x] = False
                    lights2[y][x] = max(0, lights2[y][x] - 1)
                elif act == "turn_on":
                    lights1[y][x] = True
                    lights2[y][x] += 1
                else:
                    lights1[y][x] = not lights1[y][x]
                    lights2[y][x] += 2


sum1 = sum(sum(row) for row in lights1)
sum2 = sum(sum(row) for row in lights2)

print("1:", sum1)
print("2:", sum2)
