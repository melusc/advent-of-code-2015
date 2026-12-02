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

re_sue_no = re.compile(r"sue (\d+)", re.IGNORECASE)

metadata = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

sort_gt = ("cats", "trees")
sort_lt = ("pomeranians", "goldfish")

sues: dict[int, dict[str, int]] = {}


with input.open() as f:
    for line in f:
        line = line.strip()

        sue, meta = line.split(":", 1)
        sue = sue.strip()
        meta = meta.strip()

        m = re_sue_no.match(sue)
        assert m
        sue_no = int(m.group(1))
        metas = meta.split(",")
        sue_meta: dict[str, int] = {}
        for m in metas:
            key, val = m.strip().split(":")
            key = key.strip()
            val = int(val.strip())
            sue_meta[key] = val

        sues[sue_no] = sue_meta


def part1() -> int:
    sue_candidates: list[int] = []

    for sue_no, sue_meta in sues.items():
        is_match = True
        for key, val in metadata.items():
            if key in sue_meta and sue_meta[key] != val:
                is_match = False
                break

        if is_match:
            sue_candidates.append(sue_no)

    assert len(sue_candidates) == 1
    return sue_candidates[0]


def part2():
    sue_candidates: list[int] = []

    for sue_no, sue_meta in sues.items():
        is_match = True
        for key, val in metadata.items():
            if key not in sue_meta:
                continue

            if key in sort_gt:
                if sue_meta[key] <= val:
                    is_match = False
                    break
            elif key in sort_lt:
                if sue_meta[key] >= val:
                    is_match = False
                    break
            elif sue_meta[key] != val:
                is_match = False
                break

        if is_match:
            sue_candidates.append(sue_no)

    assert len(sue_candidates) == 1
    return sue_candidates[0]


print("1:", part1())
print("2:", part2())
