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
from itertools import permutations
from pathlib import Path

input = Path(__file__).parent / "input"

re_parse_line = re.compile(r"^(\S+)\s+to\s+(\S+)\s+=\s+(\d+)$")

graph: dict[tuple[str, str], int] = {}
places: set[str] = set()

with input.open() as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        m = re_parse_line.match(line)
        assert m, f"Invalid line {line}"

        u, v, d = str(m.group(1)), str(m.group(2)), int(m.group(3))
        u, v = (u, v) if u <= v else (v, u)

        graph[u, v] = d

        places.add(u)
        places.add(v)

m = 1_000_000
M = -1

for p in permutations(places):
    dist = 0

    for i in range(len(p) - 1):
        u, v = p[i], p[i + 1]

        d = graph[u, v] if (u, v) in graph else graph[v, u]
        dist += d

    m = min(m, dist)
    M = max(M, dist)

print("1:", m)
print("2:", M)
