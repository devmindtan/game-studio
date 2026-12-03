#!/usr/bin/env python3
"""arrow-a-iii: drawn by sprite-lab/families/quick-arrow.py. Chạy: gamekit art run arrow-a-iii
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "quick-arrow.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
