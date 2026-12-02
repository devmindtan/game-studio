#!/usr/bin/env python3
"""shuriken-rain-iv: drawn by sprite-lab/families/shuriken-rain.py. Chạy: gamekit art run shuriken-rain-iv
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "shuriken-rain.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
