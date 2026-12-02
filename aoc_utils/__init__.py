"""Gedeelde Advent of Code helper-modules.

Plaats nieuwe helper-modules in deze map (aoc_utils/) en exporteer de
publieke functies in deze __init__.py, zodat ze vanuit elke dag-map te
importen zijn:

    from aoc_utils import read_lines, read_ints

of direct uit een submodule:

    from aoc_utils.input import read_lines

Input-bestanden worden automatisch gevonden in dayXX/ (bijv.
day01/day01-input.txt),ongeacht vanuit welke map je het dag-script draait.
"""

from .input import InputSource, read_input, read_ints, read_lines, read_text

__all__ = [
    "InputSource",
    "read_input",
    "read_ints",
    "read_lines",
    "read_text",
]
