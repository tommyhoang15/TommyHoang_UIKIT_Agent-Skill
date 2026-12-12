"""view.py first last -> /tmp/v/v-<first>.png ... 4 pages per sheet at 72 dpi"""
import glob, os, subprocess, sys
from PIL import Image
pdf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build", "UI-Refactor-Playbook-2026.pdf")
a, b = int(sys.argv[1]), int(sys.argv[2])
os.makedirs("/tmp/v", exist_ok=True)
for f in glob.glob("/tmp/v/*"):
    os.remove(f)
subprocess.run(["pdftoppm", "-r", "72", "-png", "-f", str(a), "-l", str(b), pdf, "/tmp/v/p"], check=True)
fs = sorted(glob.glob("/tmp/v/p-*.png"))
ims = [Image.open(f) for f in fs]
w, h = ims[0].size
for k in range(0, len(ims), 4):
    ch = ims[k:k + 4]
    sh = Image.new("RGB", (2 * w + 24, 2 * h + 24), (110, 110, 110))
    for i, im in enumerate(ch):
        sh.paste(im, (8 + (i % 2) * (w + 8), 8 + (i // 2) * (h + 8)))
    sh.save(f"/tmp/v/v-{a + k:03d}.png")
    print(f"/tmp/v/v-{a + k:03d}.png")
