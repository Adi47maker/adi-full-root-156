import pathlib
import re

for p in sorted(pathlib.Path(".").glob("*.py")):
    if p.name.startswith("audit_"):
        continue
    linije = p.read_text(encoding="utf-8", errors="ignore").splitlines()
    for i, linija in enumerate(linije, 1):
        if re.search(r"^\s*QP\s*=", linija):
            print(p.name, "linija", i, ":", linija.strip())
print("qp = 1")