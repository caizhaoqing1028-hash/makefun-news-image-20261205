"""News image entry: copy the bundled entry.png to the output directory."""
import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
print("wrote", os.path.join(out_dir, "entry.png"))

# Entry: 5 December 2026 world news in one image (1024x1024 PNG, 6 stories).
