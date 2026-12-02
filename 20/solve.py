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

import numpy as np

input = Path(__file__).parent / "input"
N = int(input.read_text().strip())


def part1():
    n = np.uint32(N // 10)
    sieve = np.zeros(n + 1, dtype=np.uint32)

    for i in range(1, n):
        sieve[i::i] += i

    for i, c in enumerate(sieve):
        if c >= n:
            return i

    return -1


def part2():
    n = N // 11
    sieve = np.zeros(n + 1, dtype=np.uint32)

    for i in range(1, n):
        sieve[i : 50 * i + 1 : i] += i

    for i, c in enumerate(sieve):
        if c >= n:
            return i

    return -1


print("1:", part1())
print("2:", part2())
