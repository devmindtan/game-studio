#!/usr/bin/env python3
"""smoke-cloud-iv: drawn by sprite-lab/families/smoke-cloud.py. Chạy: gamekit art run smoke-cloud-iv
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "families" / "smoke-cloud.py"), init_globals={"TIER_FILE": __file__},
               run_name="__main__")
