#!/usr/bin/env python3
"""great-sword-iv: drawn by sprite-lab/families/knight-melee.py. Chạy: gamekit art run great-sword-iv
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "knight-melee.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
