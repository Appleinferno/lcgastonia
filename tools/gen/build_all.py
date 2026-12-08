"""Rebuild every generated page from the generator (the generator is the source of truth),
then run the sitewide sync. Usage:  python tools/gen/build_all.py  (then: python tools/qa.py)"""
import os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

BUILDERS = [
    "build_phase0",                  # homepage, legal pages, 404
    "build_pillar_land",
    "build_pillars_forestry_brush",
    "build_subs_land",
    "build_subs_forestry",
    "build_subs_brush",
    "build_towns_land",
    "build_towns_forestry",
    "build_towns_brush",
    # add new builders here (town pages, calculator, tips hub/articles) as they are created
]

if __name__ == "__main__":
    for name in BUILDERS:
        importlib.import_module(f"tools.gen.{name}").run()
    from tools.gen import sync
    sync.sync_all()
