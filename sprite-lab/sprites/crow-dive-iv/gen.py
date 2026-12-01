#!/usr/bin/env python3
"""crow-dive-iv: drawn by sprite-lab/families/recast-fx.py. Chạy: gamekit art run crow-dive-iv
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "recast-fx.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
