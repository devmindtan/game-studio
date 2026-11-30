#!/usr/bin/env python3
"""knife-a-iii: drawn by sprite-lab/families/tier-tint.py. Chạy: gamekit art run knife-a-iii
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "tier-tint.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
