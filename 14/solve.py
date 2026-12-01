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

from dataclasses import dataclass
from pathlib import Path

input = Path(__file__).parent / "input"


@dataclass(kw_only=True)
class Reindeer:
    name: str
    speed: int
    fly_dur: int
    rest_dur: int
    total_distance: int = 0
    points: int = 0


reindeer: list[Reindeer] = []

with input.open() as f:
    for line in f:
        line = line.strip().strip(".")
        if not line:
            continue

        tokens = line.split(" ")
        name = tokens[0]
        speed = int(tokens[3])
        fly_dur = int(tokens[6])
        rest_dur = int(tokens[-2])

        reindeer.append(
            Reindeer(
                name=name,
                speed=speed,
                fly_dur=fly_dur,
                rest_dur=rest_dur,
            )
        )

T = 2503
M = -1

for t in range(T):
    for r in reindeer:
        slot = t % (r.fly_dur + r.rest_dur)
        if slot < r.fly_dur:
            r.total_distance += r.speed

            M = max(M, r.total_distance)

    for r in reindeer:
        if r.total_distance == M:
            r.points += 1


print("1:", M)
print("2:", max(r.points for r in reindeer))
