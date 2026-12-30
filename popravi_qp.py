import pathlib
import re

fajlovi = [
    "full_root_156.py",
    "full_root_156_v2.py",
    "full_root_156_v3.py",
    "full_root_v4_svi_cipovi.py",
    "full_root_v5_kingston.py",
    "full_root_v6_kingston.py",
    "full_root_v7_kingston.py",
    "full_root_v8_kingston.py",
    "Pokretanje-adi.py-skripte.py",
]

for ime in fajlovi:
    p = pathlib.Path(ime)
    tekst = p.read_text(encoding="utf-8")
    novi, broj = re.subn(r"\bQP\b", "qp", tekst)
    p.write_text(novi, encoding="utf-8")
    print(ime, "zamjena:", broj)
print("qp = 1")