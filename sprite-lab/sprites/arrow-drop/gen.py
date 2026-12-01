#!/usr/bin/env python3
"""arrow-drop: drawn by sprite-lab/families/specials-fx.py. Chạy: gamekit art run arrow-drop
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "specials-fx.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
