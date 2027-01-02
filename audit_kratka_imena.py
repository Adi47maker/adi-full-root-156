import pathlib

print("qp = 1")
for p in sorted(pathlib.Path(".").glob("*.py")):
    if len(p.stem) > 2:
        continue
    linije = p.read_text(encoding="utf-8", errors="ignore").splitlines()
    prva = ""
    for linija in linije:
        if linija.strip().startswith("#"):
            prva = linija.strip()
            break
    if not prva and linije:
        prva = linije[0].strip()
    print(p.name, p.stat().st_size, prva[:90])