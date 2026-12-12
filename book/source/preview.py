"""Contact sheets of rendered pages: python3 preview.py [first] [last]"""
import glob, math, os, subprocess, sys
from PIL import Image
pdf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build", "UI-Refactor-Playbook-2026.pdf")
out = os.path.join(os.path.dirname(pdf), "pages")
os.makedirs(out, exist_ok=True)
for f in glob.glob(out + "/*"):
    os.remove(f)
args = ["pdftoppm", "-r", "50", "-png"]
if len(sys.argv) > 2:
    args += ["-f", sys.argv[1], "-l", sys.argv[2]]
subprocess.run(args + [pdf, out + "/p"], check=True)
fs = sorted(glob.glob(out + "/p-*.png"))
ims = [Image.open(f) for f in fs]
w, h = ims[0].size
cols = 6
for k in range(0, len(ims), 12):
    chunk = ims[k:k + 12]
    rows = math.ceil(len(chunk) / cols)
    sheet = Image.new("RGB", (cols * w + (cols + 1) * 8, rows * h + (rows + 1) * 8), (120, 120, 120))
    for i, im in enumerate(chunk):
        sheet.paste(im, (8 + (i % cols) * (w + 8), 8 + (i // cols) * (h + 8)))
    sheet.save(f"{out}/sheet{k // 12:02d}.png")
print(len(fs), "pages ->", out)
