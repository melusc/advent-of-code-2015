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

nice1 = 0
nice2 = 0

re_three_vowels = re.compile(r"[aeiou].*[aeiou].*[aeiou]")
re_double_letter = re.compile(r"(.)\1")
re_ab_cd_pq_xy = re.compile(r"ab|cd|pq|xy")

re_repeated_pair = re.compile(r"(..).*\1")
re_one_pair = re.compile(r"(.).\1")

with input.open() as f:
    for line in f:
        if (
            re_three_vowels.search(line)
            and re_double_letter.search(line)
            and not re_ab_cd_pq_xy.search(line)
        ):
            nice1 += 1

        if re_repeated_pair.search(line) and re_one_pair.search(line):
            nice2 += 1

print("1:", nice1)
print("2:", nice2)
