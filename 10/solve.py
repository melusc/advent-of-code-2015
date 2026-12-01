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
input = input.read_text().strip()

re_repeats = re.compile(r"(.)\1*")


def look_and_say(word: str):
    return "".join(f"{len(m[0])}{m[0][0]}" for m in re_repeats.finditer(word))


word = input
for i in range(40):
    word = look_and_say(word)

print("1:", len(word))

for i in range(10):
    word = look_and_say(word)

print("2:", len(word))
