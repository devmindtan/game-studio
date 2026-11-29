#!/usr/bin/env python3
"""spear-thrust-iii: drawn by sprite-lab/families/knight-kit2.py. Chạy: gamekit art run spear-thrust-iii
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "knight-kit2.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
