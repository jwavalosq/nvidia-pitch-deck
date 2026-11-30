"""Rebuild everything from a clean state.

Run from the project root:
    python3 scripts/rebuild_all.py

Steps: build data, build charts, build notebooks, execute notebooks,
build the deck and the story site.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENV_PY = Path.home() / "workspace" / ".venv-nb" / "bin" / "python"
PY = str(VENV_PY) if VENV_PY.exists() else sys.executable

STEPS = [
    ["scripts/build_data.py"],
    ["scripts/make_charts.py"],
    ["scripts/build_notebooks.py"],
    ["scripts/run_notebooks.py"],
    ["scripts/build_deck.py"],
]

for step in STEPS:
    print("running", " ".join(step))
    result = subprocess.run([PY] + step, cwd=ROOT, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr[-4000:])
        sys.exit(1)
print("rebuild complete")
