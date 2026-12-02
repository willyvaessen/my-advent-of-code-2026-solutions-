"""Helpers om Advent of Code input-bestanden in te lezen.

Gebruik in je dag-script:

    from aoc_utils import read_text, read_lines, read_ints

    lines = read_ints(1)        # dag 1: lijst van ints, een per regel
    raw   = read_text(1)        # dag 1: hele bestand als string
    lines = read_lines("pad/naar/bestand.txt")   # expliciet pad

Bij een dag-nummer (int) wordt het input-bestand gezocht op:
    ./input/dayXX-input.txt, ./inputs/dayXX-input.txt, ./dayXX-input.txt
    ./input/dayXX.txt,       ./inputs/dayXX.txt,       ./dayXX.txt
    <repo-root>/dayXX/dayXX-input.txt, <repo-root>/dayXX/dayXX.txt, ...

<repo-root> is de map boven aoc_utils/ zelf, dus `read_ints(1)` vindt
`day01/day01-input.txt`ongeacht vanuit welke map je het script draait.
"""

from __future__ import annotations

from pathlib import Path
from typing import List, Union

InputSource = Union[int, str, Path]

_REPO_ROOT = Path(__file__).resolve().parent.parent

_CANDIDATE_DIRS = (Path("input"), Path("inputs"), Path("."))
_FILENAME_TEMPLATES = ("{day}-input.txt", "{day}.txt")


def _candidates(year: int, day: int) -> List[Path]:
    """Alle mogelijke locaties voor het input-bestand van year/day, op zoekvolgorde."""
    day_name = f"day{day:02d}"
    names = [template.format(day=day_name) for template in _FILENAME_TEMPLATES]
    day_dir = _REPO_ROOT / day_name
    bases = [
        *_CANDIDATE_DIRS,
        day_dir,
        day_dir / "input",
        day_dir / "inputs",
        _REPO_ROOT / "input",
        _REPO_ROOT / "inputs",
        _REPO_ROOT,
    ]
    return [base / name for base in bases for name in names]


def _resolve(year: int, day: int) -> Path:
    """Zoek het input-bestand voor year/day in de gebruikelijke mappen."""
    for candidate in _candidates(year, day):
        if candidate.is_file():
            return candidate
    day_name = f"day{day:02d}"
    raise FileNotFoundError(
        f"Geen input-bestand gevonden voor dag {day_name}. Gezocht naar o.a. "
        f"'day{day:02d}/{day_name}-input.txt' en 'input/{day_name}.txt' "
        "(relatief t.o.v. de huidige map en de repo-root). "
        "Plaats het bestand daar of geef een expliciet pad op."
    )


def _path_for(source: InputSource, year: int) -> Path:
    if isinstance(source, (str, Path)):
        return Path(source)
    return _resolve(year, source)


def read_text(source: InputSource, year: int = 2026) -> str:
    """Lees een input-bestand in als één string (inclusief newlines)."""
    return _path_for(source, year).read_text(encoding="utf-8")


def read_lines(source: InputSource, year: int = 2026) -> List[str]:
    """Lees een input-bestand in als lijst strings (zonder newline, zonder lege regels)."""
    text = read_text(source, year)
    return [line for line in text.splitlines() if line.strip() != ""]


def read_ints(source: InputSource, year: int = 2026) -> List[int]:
    """Lees een input-bestand met per regel een getal in als lijst ints."""
    return [int(line) for line in read_lines(source, year)]


# Handige alias voor dag 1-stijl input
read_input = read_ints
