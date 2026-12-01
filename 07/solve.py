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
from enum import Enum
from pathlib import Path

import numpy as np

input = Path(__file__).parent / "input"

counts = {}

MASK = (1 << 17) - 1


class Op(Enum):
    LITERAL = 1
    AND = 2
    OR = 3
    NOT = 4
    LSHIFT = 5
    RSHIFT = 6


@dataclass(frozen=True, kw_only=True)
class LiteralWire:
    op = Op.LITERAL
    value: int | str


@dataclass(frozen=True, kw_only=True)
class UnaryWire:
    op: Op
    arg: str


@dataclass(frozen=True, kw_only=True)
class BinaryWire:
    op: Op
    left: str | int
    right: str | int


wires: dict[str, LiteralWire | UnaryWire | BinaryWire] = {}

with input.open("r") as f:
    for line in f:
        left, right = line.split("->", 1)
        left = left.strip()
        right = right.strip()

        if " " not in left:
            wires[right] = LiteralWire(value=left)
        elif "NOT" in left:
            _, v = left.split(" ")
            wires[right] = UnaryWire(op=Op.NOT, arg=v.strip())
        else:
            op: Op
            if "AND" in left:
                op = Op.AND
            elif "OR" in left:
                op = Op.OR
            elif "RSHIFT" in left:
                op = Op.RSHIFT
            elif "LSHIFT" in left:
                op = Op.LSHIFT
            elif left.strip():
                raise ValueError("Unexpected line " + line)

            l, _, r = left.split(" ")
            wires[right] = BinaryWire(op=op, left=l.strip(), right=r.strip())

cache: dict[str, np.uint16] = {}


def calculate(term: str | int) -> np.uint16:
    if isinstance(term, int):
        return np.uint16(term)
    if term.isnumeric():
        return np.uint16(term)

    if term in cache:
        return cache[term]

    wire = wires[term]

    if isinstance(wire, LiteralWire):
        cache[term] = calculate(wire.value)
        return cache[term]

    if isinstance(wire, UnaryWire):
        cache[term] = ~calculate(wire.arg)
        return cache[term]

    if isinstance(wire, BinaryWire):
        match wire.op:
            case Op.AND:
                cache[term] = calculate(wire.left) & calculate(wire.right)
                return cache[term]
            case Op.OR:
                cache[term] = calculate(wire.left) | calculate(wire.right)
                return cache[term]
            case Op.RSHIFT:
                cache[term] = calculate(wire.left) >> calculate(wire.right)
                return cache[term]
            case Op.LSHIFT:
                cache[term] = calculate(wire.left) << calculate(wire.right)
                return cache[term]

    raise ValueError("Unexpected wire" + str(wire))


aval1 = calculate("a")
print("1:", aval1)
cache = {}
wires["b"] = LiteralWire(value=int(aval1))
print("2:", calculate("a"))
