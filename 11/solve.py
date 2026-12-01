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

from collections.abc import Iterable
from pathlib import Path

input = Path(__file__).parent / "input"
input = input.read_text().strip()
input = [ord(c) - ord("a") for c in input]


def to_base_26(n: Iterable[int]):
    res = "".join(chr(ord("a") + c) for c in n)
    return res


def inc(n: list[int], i=-1):
    n[i] += 1

    while i >= -len(n):
        if n[i] <= 25:
            break

        n[i] -= 26
        if i > -len(n):
            n[i - 1] += 1
        else:
            n.insert(0, 1)
            break

        i -= 1


password = input

BANNED = frozenset((ord("i") - ord("a"), ord("o") - ord("a"), ord("l") - ord("a")))


def has_increasing(password: list[int]):
    for i in range(-3, -len(password), -1):
        if password[i + 1] - 1 == password[i] == password[i + 2] - 2:
            return True

    return False


def check(password: list[int]):
    if not has_increasing(password):
        return False

    for p in password:
        if p in BANNED:
            return False

    p = -1

    i = 0
    while i < len(password) - 1:
        if password[i] == password[i + 1]:
            if p == -1:
                p = password[i]
            elif p != password[i]:
                return True

        i += 1

    return False


def skip_banned(password: list[int]):
    did_skip = True

    while did_skip:
        did_skip = False

        for i in range(len(password)):
            if password[i] in BANNED:
                for j in range(i + 1, len(password)):
                    password[j] = 0

                inc(password, i - len(password))

                did_skip = True


while not check(password):
    inc(password)
    skip_banned(password)
print("1:", to_base_26(password))

inc(password)
while not check(password):
    inc(password)
    skip_banned(password)

print("2:", to_base_26(password))
