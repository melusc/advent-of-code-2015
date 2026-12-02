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

from pathlib import Path

input = Path(__file__).parent / "input"

Lights = list[list[bool]]

lights: Lights = []
N = 100

with input.open() as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        row = [c == "#" for c in line if c in ("#", ".")]
        assert len(row) == N
        lights.append(row)

    assert len(lights) == N


def count_neighbours(x: int, y: int, lights: Lights):
    res = 0

    for xd in (x - 1, x, x + 1):
        for yd in (y - 1, y, y + 1):
            if xd == x and y == yd:
                continue

            if 0 <= yd < N and 0 <= xd < N and lights[yd][xd]:
                res += 1

    return res


def step(lights: Lights):
    next_lights: Lights = []

    for y in range(N):
        row: list[bool] = []
        for x in range(N):
            n = count_neighbours(x, y, lights)
            if lights[y][x]:
                row.append(n == 2 or n == 3)
            else:
                row.append(n == 3)

        next_lights.append(row)

    return next_lights


def part1(lights: Lights):
    for _ in range(100):
        lights = step(lights)

    return lights


def part2(lights: Lights):
    lights[0][0] = True
    lights[-1][0] = True
    lights[0][-1] = True
    lights[-1][-1] = True

    for _ in range(100):
        lights = step(lights)
        lights[0][0] = True
        lights[-1][0] = True
        lights[0][-1] = True
        lights[-1][-1] = True

    return lights


def count_lights(lights: Lights):
    return sum(sum(1 if l else 0 for l in row) for row in lights)


print("1:", count_lights(part1(lights)))
print("2:", count_lights(part2(lights)))
