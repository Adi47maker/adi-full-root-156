import pathlib
import re

for p in sorted(pathlib.Path(".").glob("full_root_v*.py")):
    if "backup" in p.name.lower():
        continue
    tekst = p.read_text(encoding="utf-8")
    novi, broj = re.subn(r"\bQP\b", "qp", tekst)
    if broj:
        p.write_text(novi, encoding="utf-8")
        print(p.name, "varijabla zamjena:", broj)

for p in sorted(pathlib.Path(".").glob("V433_FULL_FIX*.py")):
    tekst = p.read_text(encoding="utf-8")
    novi, broj = re.subn(r"QP=\{", "qp={", tekst)
    if broj:
        p.write_text(novi, encoding="utf-8")
        print(p.name, "tekst zamjena:", broj)

print("qp = 1")