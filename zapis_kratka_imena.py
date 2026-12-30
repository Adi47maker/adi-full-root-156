import pathlib

linije = []
linije.append("# KRATKA IMENA")
linije.append("")
linije.append("qp = 1")
linije.append("")
linije.append("Slova kao imena fajlova, provjereno 2026-12-30 iz prve linije komentara.")
linije.append("Imena se ne mijenjaju. Ovo je mapa sta svako slovo radi.")
linije.append("")
for p in sorted(pathlib.Path(".").glob("*.py")):
    if len(p.stem) > 2:
        continue
    prva = ""
    for linija in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        if linija.strip().startswith("#"):
            prva = linija.strip().lstrip("#").strip()
            break
    linije.append("- " + p.name + " (" + str(p.stat().st_size) + " B): " + prva)

pathlib.Path("KRATKA_IMENA.md").write_text("\n".join(linije) + "\n", encoding="utf-8")
print("qp = 1")
print("linija u fajlu:", len(linije))