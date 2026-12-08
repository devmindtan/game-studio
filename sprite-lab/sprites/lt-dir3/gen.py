#!/usr/bin/env python3
"""lt-dir3: drawn by sprite-lab/families/thunder-arrow-dirs.py. Chạy: gamekit art run lt-dir3
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "thunder-arrow-dirs.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
