#!/usr/bin/env python3
"""hunt-pulse: drawn by sprite-lab/families/buffs-fx.py. Chạy: gamekit art run hunt-pulse
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "buffs-fx.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
