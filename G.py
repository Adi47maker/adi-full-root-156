# STVORI NADOGRADI qp = 1
# Gradi adi_v152_bez32.py iz adi_v151_potvrda.py, bazu ne dira.
import re, hashlib, py_compile

qp = 1
izvor = "adi_v151_potvrda.py"
cilj = "adi_v152_bez32.py"

s = open(izvor, encoding="utf-8").read()
prije = hashlib.sha256(s.encode()).hexdigest()[:16]

s = s.replace("SHOTOVI = 200000", "SHOTOVI = 50000")
s = s.replace("adi_v151_potvrda.json", "adi_v152_bez32.json")
s = s.replace("FULL_ROOT_156_POTVRDA2", "FULL_ROOT_156_BEZ32")

marker = "[ZAMRZNI] stablo v148"
if "[IZOLUJ] kubit 32" not in s:
    linije = s.splitlines(True)
    izlaz = []
    ubaceno = False
    for linija in linije:
        izlaz.append(linija)
        if marker in linija and "print" in linija and not ubaceno:
            uv = linija[:len(linija) - len(linija.lstrip())]
            izlaz.append(uv + "_prije_32 = len(grane)\n")
            izlaz.append(uv + "grane = [g for g in grane if 32 not in g]\n")
            izlaz.append(uv + "print(f\"[IZOLUJ] kubit 32 iz grana: {_prije_32} -> {len(grane)} qp = 1\")\n")
            ubaceno = True
    s = "".join(izlaz)
    print("[STVORI] izoluj ubacen", ubaceno)
else:
    print("[STVORI] izoluj vec postoji")

assert chr(81)+chr(80) not in s, "veliko qp nadjeno, stani"
open(cilj, "w", encoding="utf-8").write(s)
py_compile.compile(cilj, doraise=True)
print("[NADOGRADI]", cilj, "sintaksa OK")
print("[ZAKLJUCAJ] baza SHA-256", prije, "nedirnuta")
print("[IZVJESTI] nova SHA-256", hashlib.sha256(s.encode()).hexdigest()[:16], "qp =", qp)
