#!/usr/bin/env python3
"""event-altar: drawn by sprite-lab/families/events-kit.py. Chạy: gamekit art run event-altar
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "events-kit.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
