#!/usr/bin/env python3
"""prey-shroud: drawn by sprite-lab/families/buffs-fx.py. Chạy: gamekit art run prey-shroud
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "buffs-fx.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
