#!/usr/bin/env python3
"""ui-shots <game> <names…>: list the screens of the same scene and the same phone/PC mode that were not reshot.

Lesson 2026-12-08: a phone port reshot 01i2-deck-phone but not 01i7/01i9, which kept the old layout as the
game's "current UI". This only warns (a run scene has dozens of variants); reshoot the listed ones if the change
touches them.
"""
import json
import sys


def siblings(screens, want):
    shot = [s for s in screens if any(s["name"].startswith(w) for w in want)]
    names = {s["name"] for s in shot}
    keys = {(s.get("scene", ""), "--mobile-ui" in s.get("args", [])) for s in shot}
    return [s["name"] for s in screens
            if s["name"] not in names and (s.get("scene", ""), "--mobile-ui" in s.get("args", [])) in keys]


def main():
    screens = json.load(open(sys.argv[1]))["screens"]
    left = siblings(screens, sys.argv[2:])
    if left:
        print("   ! same scene, not reshot (reshoot if the change shows there): " + " ".join(left))


if __name__ == "__main__":
    main()
