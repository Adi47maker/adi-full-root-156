# NADOGRADI BAZE JSON qp = 1
# provjeri_baze.py: JSON na 4 toka, bez 2 GB u sadrzaj.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("provjeri_baze.py", encoding="utf-8").read()
if "ProcessPoolExecutor" in s:
    print("provjeri_baze vec ima 4 toka, ne diram")
    print("qp = 1")
    raise SystemExit

# 1. importi za tokove i modul
assert "import time\n" in s, "nema import time"
s = s.replace(
    "import time\n",
    "import time\n"
    "from concurrent.futures import ProcessPoolExecutor\n"
    "from provjeri_json_jedan import provjeri_jedan\n",
    1)
print("importi dodani: ProcessPoolExecutor, provjeri_jedan")

# 2. JSON izlazi iz sadrzaj, nastavci su bez tacke
staro = '("py", "md", "txt", "json", "csv", "html")'
novo = '("py", "md", "txt", "csv", "html")'
assert staro in s, "lista nastavaka nije nadjena"
s = s.replace(staro, novo, 1)
print("json izasao iz sadrzaj liste")

# 3. JSON blok: od js liste do CSV liste
pocetak_js = s.index("js = [f for f in u_gitu")
pocetak_bloka = s.rindex("pocetak = time.time()", 0, pocetak_js)
pocetak_cs = s.index("cs = [f for f in u_gitu")
pocetak_csv_bloka = s.rindex(
    "pocetak = time.time()", 0, pocetak_cs)
novi_blok = (
    "pocetak = time.time()\n"
    "js = [f for f in u_gitu if f.endswith(\".json\")]\n"
    "with ProcessPoolExecutor(max_workers=4) as ex:\n"
    "    lose_js = [x for x in ex.map(\n"
    "        provjeri_jedan, js, chunksize=4) if x]\n"
    "print(\"JSON ukupno:\", len(js),\n"
    "      \"ne ucitava se:\", len(lose_js),\n"
    "      \"trajanje:\", round(time.time() - pocetak, 2), \"s\")\n"
    "for f, e in lose_js[:20]:\n"
    "    print(\" JSON\", f, e)\n"
    "\n"
)
s = s[:pocetak_bloka] + novi_blok + s[pocetak_csv_bloka:]
print("JSON blok nadogradjen na 4 toka")

open("provjeri_baze.py", "w", encoding="utf-8").write(s)
print("provjeri_baze.py sacuvana")
print("qp = 1")