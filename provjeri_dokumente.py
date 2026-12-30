import re, subprocess

u_gitu = set(subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines())

obrazac = re.compile(r"[A-Za-z0-9_.\-]+\.(?:py|md|txt|json|csv|html)")

for dok in ("INDEX.md", "CHANGELOG.md", "ALATI.md", "README.md"):
    s = open(dok, encoding="utf-8").read()
    imena = set(obrazac.findall(s))
    fali = sorted(i for i in imena if i not in u_gitu)
    print(dok, "imena:", len(imena), "nepostojeci:", len(fali))
    for f in fali:
        print("  FALI U", dok, f)
print("qp = 1")