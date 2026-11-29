#!/usr/bin/env python3
"""arcane-orbs-iii: drawn by sprite-lab/families/mage-kit2.py. Chạy: gamekit art run arcane-orbs-iii
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "mage-kit2.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
