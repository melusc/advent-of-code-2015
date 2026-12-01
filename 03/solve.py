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
input = input.read_text().strip()

visited1 = {0 + 0j}
visited2 = {0 + 0j}


pos = 0 + 0j

pos_s = 0 + 0j
pos_r = 0 + 0j

for i, c in enumerate(input):
    delta = 0 + 0j

    match c:
        case "^":
            delta = 1j
        case "v":
            delta = -1j
        case "<":
            delta = -1
        case ">":
            delta = 1

    pos += delta
    visited1.add(pos)

    if i % 2 == 0:
        pos_s += delta
        visited2.add(pos_s)
    else:
        pos_r += delta
        visited2.add(pos_r)


print("1:", len(visited1))
print("2:", len(visited2))
