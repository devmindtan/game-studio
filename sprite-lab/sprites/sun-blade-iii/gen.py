#!/usr/bin/env python3
"""sun-blade-iii: drawn by sprite-lab/families/sun-blade.py. Chạy: gamekit art run sun-blade-iii
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "sun-blade.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
