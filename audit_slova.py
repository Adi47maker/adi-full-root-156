import pathlib
import re

rijeci = ["DUŠA", "DUSA", "duša", "dusa", "Karić", "Karic", "KARIĆ", "KARIC", "SRCE", "TIJELO", "TIJEL0"]
brojaci = {r: 0 for r in rijeci}
fajlovi = {r: [] for r in rijeci}
slovo_c_kvacica = 0
slovo_c_crtica = 0
slovo_dj = 0
slovo_z = 0
slovo_sh = 0

for p in sorted(pathlib.Path(".").glob("*.py")):
    if p.name.startswith("audit_") or p.name.startswith("popravi_"):
        continue
    tekst = p.read_text(encoding="utf-8", errors="ignore")
    for r in rijeci:
        a = len(re.findall(re.escape(r), tekst))
        if a:
            brojaci[r] += a
            fajlovi[r].append((p.name, a))
    slovo_c_kvacica += tekst.count("Ć") + tekst.count("ć")
    slovo_c_crtica += tekst.count("Č") + tekst.count("č")
    slovo_dj += tekst.count("Đ") + tekst.count("đ")
    slovo_z += tekst.count("Ž") + tekst.count("ž")
    slovo_sh += tekst.count("Š") + tekst.count("š")

print("qp = 1")
for r in rijeci:
    print(r, brojaci[r], "u fajlova:", len(fajlovi[r]))
print("slovo Ć ukupno:", slovo_c_kvacica)
print("slovo Č ukupno:", slovo_c_crtica)
print("slovo Đ ukupno:", slovo_dj)
print("slovo Ž ukupno:", slovo_z)
print("slovo Š ukupno:", slovo_sh)
print("fajlovi sa DUSA bez kvacice:")
for ime, broj in fajlovi["DUSA"]:
    print("DUSA", ime, broj)
print("fajlovi sa KARIC bez kvacice:")
for ime, broj in fajlovi["KARIC"]:
    print("KARIC", ime, broj)