"""Search and translate engineering terms. Run from the repo root:

    python examples/search_terms.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from glossary import search, translate

for entry in search("concrete"):
    print(entry)

print(translate("seawater intrusion"))
