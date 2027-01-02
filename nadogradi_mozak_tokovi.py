# NADOGRADI MOZAK TOKOVI qp = 1
# provjeri_mozak.py: fajlovi na 4 toka, tijelo u main().
# Ispis nepromijenjen. Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("provjeri_mozak.py", encoding="utf-8").read()
if "ProcessPoolExecutor" in s:
    print("provjeri_mozak vec ima 4 toka, ne diram")
    print("qp = 1")
    raise SystemExit

# 1. importi za tokove i modul
assert "import time\n" in s, "nema import time"
s = s.replace(
    "import time\n",
    "import time\n"
    "from concurrent.futures import ProcessPoolExecutor\n"
    "from provjeri_mozak_jedan import jedan_fajl, pojmovi\n",
    1)
print("importi dodani: ProcessPoolExecutor, jedan_fajl")

# 2. petlja fajlova na 4 toka, spajanje istim redoslijedom
pocetak = s.index("broj = {")
kraj = s.index("\nfor pojam in pojmovi:\n    print()")
novi_blok = (
    "broj = {p: 0 for p in pojmovi}\n"
    "primjeri = {p: [] for p in pojmovi}\n"
    "with ProcessPoolExecutor(max_workers=4) as ex:\n"
    "    rezultati = ex.map(jedan_fajl, u_gitu, chunksize=4)\n"
    "    for b, pr in rezultati:\n"
    "        for p in pojmovi:\n"
    "            broj[p] += b[p]\n"
    "            for x in pr[p]:\n"
    "                if len(primjeri[p]) < 15:\n"
    "                    primjeri[p].append(x)\n"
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

open("provjeri_mozak.py", "w", encoding="utf-8").write(
    "\n".join(novi))
print("provjeri_mozak.py sacuvana: 4 toka, main(), zastita")
print("qp = 1")