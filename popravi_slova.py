import pathlib

for p in sorted(pathlib.Path(".").glob("*.py")):
    if "backup" in p.name.lower():
        continue
    if p.name.startswith("audit_") or p.name.startswith("popravi_"):
        continue
    tekst = p.read_text(encoding="utf-8", errors="ignore")
    novi = tekst.replace("ADI KARIC", "ADI KARIĆ")
    if novi != tekst:
        broj = tekst.count("ADI KARIC")
        p.write_text(novi, encoding="utf-8")
        print(p.name, "zamjena:", broj)
print("qp = 1")