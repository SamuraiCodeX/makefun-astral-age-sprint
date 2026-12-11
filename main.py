"""Entrypoint for the Astral Age Sprint entry (make.fun).

Copies the sheet of stills (keyframes.jpg) to /output/entry.png
and prints that path. Standard library only.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
shutil.copyfile(os.path.join(HERE, "keyframes.jpg"), OUT)
print(OUT)
