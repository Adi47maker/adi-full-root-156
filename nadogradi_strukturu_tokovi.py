# NADOGRADI STRUKTURU TOKOVI qp = 1
# provjeri_strukturu.py: fajlovi na 4 toka, tijelo u main().
# Ispis nepromijenjen. Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("provjeri_strukturu.py", encoding="utf-8").read()
if "ProcessPoolExecutor" in s:
    print("provjeri_strukturu vec ima 4 toka, ne diram")
    print("qp = 1")
    raise SystemExit

# 1. importi za tokove i modul
assert "import time\n" in s, "nema import time"
s = s.replace(
    "import time\n",
    "import time\n"
    "from concurrent.futures import ProcessPoolExecutor\n"
    "from provjeri_strukturu_jedan import jedan_fajl\n",
    1)
print("importi dodani: ProcessPoolExecutor, jedan_fajl")

# 2. petlja fajlova na 4 toka, spajanje istim redoslijedom
pocetak = s.index("pojava = {")
kraj = s.index("\nfor pojam in pojmovi:")
novi_blok = (
    "pojava = {p: 0 for p in pojmovi}\n"
    "fajlova = {p: 0 for p in pojmovi}\n"
    "samo_razmaci = []\n"
    "with ProcessPoolExecutor(max_workers=4) as ex:\n"
    "    rezultati = ex.map(jedan_fajl, tekst_fajlovi,\n"
    "                        chunksize=4)\n"
    "    for pj, fj, sr in rezultati:\n"
    "        for p in pojmovi:\n"
    "            pojava[p] += pj[p]\n"
    "            fajlova[p] += fj[p]\n"
    "        samo_razmaci.extend(sr)\n"
    "pojava[\"trajnost\"] += pojava[\"istrajnost\"]\n"
)
s = s[:pocetak] + novi_blok + s[kraj:]
print("petlja fajlova nadogradjena na 4 toka")

# 3. tijelo u main(), zastita na dnu
redovi = s.splitlines()
pocetak_tijela = None
for i, r in enumerate(redovi):
    if r.strip() == "qp = 1":
        pocetak_tijela = i
        break
assert pocetak_tijela is not None, "qp = 1 nije nadjen"
vrh = redovi[:pocetak_tijela]
tijelo = redovi[pocetak_tijela:]
print("vrh redova:", len(vrh), "tijelo redova:", len(tijelo))

novi = []
novi.extend(vrh)
novi.append("def main():")
for r in tijelo:
    novi.append("    " + r if r.strip() else r)
novi.append("")
novi.append("")
novi.append('if __name__ == "__main__":')
novi.append("    main()")
novi.append("")

open("provjeri_strukturu.py", "w", encoding="utf-8").write(
    "\n".join(novi))
print("provjeri_strukturu.py sacuvana: 4 toka, main(), zastita")
print("qp = 1")