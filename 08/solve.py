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

delta1 = 0
delta2 = 0

with input.open() as f:
    for line in f:
        line = line.strip()
        it = iter(line[1:-1])

        encd = 0
        for c in it:
            if c == "\\" and next(it) == "x":
                next(it)
                next(it)

            encd += 1

        delta1 += len(line) - encd

        encl = 2
        for c in line:
            if c == '"' or c == "\\":
                encl += 2
            else:
                encl += 1

        delta2 += encl - len(line)


print(delta1)
print(delta2)
