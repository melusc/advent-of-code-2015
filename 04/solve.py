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

from hashlib import md5
from pathlib import Path

input = Path(__file__).parent / "input"
input = input.read_bytes().strip()

f5 = -1
f6 = -1

i = 1
while f5 == -1 or f6 == -1:
    hashed = md5(input + str(i).encode()).hexdigest()
    if hashed.startswith("00000") and f5 == -1:
        f5 = i

    if hashed.startswith("000000"):
        f6 = i

    i += 1

print("1:", f5)
print("2:", f6)
