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

containers_ = input.read_text().strip().splitlines()
containers = [int(c) for c in containers_]


amounts: dict[int, int] = {}


def compute(cap: int, l: int, a: int):
    if cap == 0:
        amounts.setdefault(a, 0)
        amounts[a] += 1

        return 1
    if cap < 0:
        return 0

    total = 0
    for i in range(l + 1, len(containers)):
        c = containers[i]

        total += compute(cap - c, i, a + 1)

    return total


print("1:", compute(150, -1, 0))

amounts_min = sorted(amounts.items(), key=lambda x: x[0])
amounts_min = amounts_min[0][1]
print("2:", amounts_min)
