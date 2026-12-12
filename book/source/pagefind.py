import subprocess, sys
pdf = "build/UI-Refactor-Playbook-2026.pdf"
n = int(subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0])
keys = sys.argv[1:]
for i in range(1, n + 1):
    t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout[:500]
    for k in keys:
        if k in t:
            print(i, k)
