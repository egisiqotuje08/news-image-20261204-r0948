#!/usr/bin/env python3
"""Copy the rendered entry image to the output directory."""
import os, shutil

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")
if not os.path.exists(src):
    src = "entry.png"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile(src, os.path.join(out, "entry.png"))
