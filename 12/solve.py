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

import json
from pathlib import Path

input = Path(__file__).parent / "input"

with input.open() as f:
    j = json.load(f)


def sum_rec(j, ignore_red: bool):
    if isinstance(j, list):
        return sum(sum_rec(i, ignore_red) for i in j)
    if isinstance(j, dict):
        if ("red" in j or "red" in j.values()) and ignore_red:
            return 0

        return sum(sum_rec(i, ignore_red) for i in j.values())
    if isinstance(j, (int, float)):
        return j

    return 0


print("1:", sum_rec(j, False))
print("2:", sum_rec(j, True))
