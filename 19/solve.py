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
from queue import PriorityQueue

input = Path(__file__).parent / "input"

initial: str
mappings: dict[str, list[str]] = {}

with input.open() as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        if "=>" in line:
            left, right = line.split("=>")
            left = left.strip()
            right = right.strip()

            mappings.setdefault(left, [])
            mappings[left].append(right)
        else:
            initial = line


found: set[str] = set()

for i in range(len(initial)):
    for key, replacements in mappings.items():
        if initial.startswith(key, i):
            for replacement in replacements:
                found.add(initial[0:i] + replacement + initial[i + len(key) :])

print("1:", len(found))


@dataclass(order=True, kw_only=True, frozen=True)
class QueueItem:
    len: int
    s: str
    depth: int


def rev(s: str):
    # Priorise words that get shorter
    # Basically BFS search
    queue: PriorityQueue[QueueItem] = PriorityQueue()
    queue.put(QueueItem(len=len(s), s=s, depth=0))
    handled: set[str] = {s}

    while not queue.empty():
        next_item = queue.get()
        s = next_item.s
        depth = next_item.depth

        for key, replacements in mappings.items():
            for replacement in replacements:
                if replacement not in s:
                    continue

                for i in range(len(s)):
                    if s.startswith(replacement, i):
                        next_s = s[0:i] + key + s[i + len(replacement) :]
                        if next_s == "e":
                            return depth + 1

                        if next_s in handled:
                            continue

                        handled.add(next_s)

                        queue.put(QueueItem(len=len(next_s), s=next_s, depth=depth + 1))

    return -1


print("2:", rev(initial))
