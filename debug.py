"""Compatibility launcher for the Python prototype."""
from pathlib import Path
import runpy

runpy.run_path(
    str(Path(__file__).resolve().parent / "prototypes" / "debug.py"),
    run_name="__main__",
)
