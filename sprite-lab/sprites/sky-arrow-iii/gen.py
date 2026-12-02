#!/usr/bin/env python3
"""sky-arrow-iii: drawn by sprite-lab/families/sky-arrow.py. Chạy: gamekit art run sky-arrow-iii
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "sky-arrow.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
