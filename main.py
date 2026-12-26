#!/usr/bin/env python3
"""Octopus chef serving ramen."""
import os
import shutil
# The finished picture is written into /output.
out_dir = "/output"
# Make sure the place this picture writes to exists.
os.makedirs(out_dir, exist_ok=True)
# The source is the hand-drawn octopus chef.
# Source image this program copies: octopus.png.
src = os.path.join(os.path.dirname(__file__), "octopus.png")
# Output file name is entry.png.
dst = os.path.join(out_dir, "entry.png")
# The picture is copied to the entry.
shutil.copyfile(src, dst)
print(dst)
