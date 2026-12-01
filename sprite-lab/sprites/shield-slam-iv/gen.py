#!/usr/bin/env python3
"""shield-slam-iv: drawn by sprite-lab/families/recast-fx.py. Chạy: gamekit art run shield-slam-iv
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "recast-fx.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
