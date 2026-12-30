# NADOGRADI BAZE GUARD qp = 1
# provjeri_baze.py tijelo u main(), zastita na dnu.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("provjeri_baze.py", encoding="utf-8").read()
if "def main():" in s:
    print("provjeri_baze vec ima main(), ne diram")
    print("qp = 1")
    raise SystemExit

redovi = s.splitlines()
# tijelo pocinje na prvom redu koji je tacno qp = 1
pocetak = None
for i, r in enumerate(redovi):
    if r.strip() == "qp = 1":
        pocetak = i
        break
assert pocetak is not None, "qp = 1 nije nadjen"
vrh = redovi[:pocetak]
tijelo = redovi[pocetak:]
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

open("provjeri_baze.py", "w", encoding="utf-8").write(
    "\n".join(novi))
print("provjeri_baze.py: tijelo u main(), zastita dodana")
print("qp = 1")