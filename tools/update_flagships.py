#!/usr/bin/env python3
"""Replace the flagship table in profile/README.md.

The table is rendered in the site repository from planning/flagships.json:

    python3 planning/build_flagships.py --markdown > /tmp/flagships.md   # in EncapsulatorP.github.io
    python3 tools/update_flagships.py /tmp/flagships.md                  # here

Edit flagships.json, never the table between the markers.
"""
import sys
from pathlib import Path

START = "<!-- flagships:start · generated, see tools/update_flagships.py -->"
END = "<!-- flagships:end -->"
readme = Path(__file__).resolve().parents[1] / "profile/README.md"
table = Path(sys.argv[1]).read_text().strip()
if not table.startswith("| Flagship |"):
    raise SystemExit("Expected the table printed by planning/build_flagships.py --markdown")
text = readme.read_text()
if text.count(START) != 1 or text.count(END) != 1:
    raise SystemExit("profile/README.md needs exactly one flagships block")
head, rest = text.split(START)
readme.write_text(head + START + "\n" + table + "\n" + END + rest.split(END, 1)[1])
print("Flagship table updated.")
