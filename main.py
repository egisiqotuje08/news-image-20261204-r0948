#!/usr/bin/env python3
"""Copy the rendered entry image to the output directory."""
import os, shutil

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile("entry.png", os.path.join(out, "entry.png"))
