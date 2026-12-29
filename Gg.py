# STVORI NADOGRADI v161 bez 145-146 qp = 1
import hashlib, json, os, py_compile
qp = 1
VERZIJA = "v161"; OZNAKA = "BEZ_145_146"
IZVOR = "adi_v160_dijkstra_trajanje.py"
CILJ = "adi_v161_bez_145_146.py"
JSON_IME = "adi_v161_bez_145_146.json"
EKSPERIMENT = "FULL_ROOT_156_BEZ_145_146"
def zamijeni(tekst, staro, novo, ime):
    n = tekst.count(staro); print("[PROVJERI]", ime, n)
    assert n >= 1, ime
    return tekst.replace(staro, novo)
assert os.path.exists(IZVOR), IZVOR
with open(IZVOR, encoding="utf-8") as f: s = f.read()
sha_izvor = hashlib.sha256(s.encode()).hexdigest()
s = zamijeni(s, "adi_v160_dijkstra_trajanje.json", JSON_IME, "json")
s = zamijeni(s, "FULL_ROOT_156_DIJKSTRA_T", EKSPERIMENT, "ime")
if "v160" in s: s = zamijeni(s, "v160", VERZIJA, "sve v160")
if "DIJKSTRA_T" in s: s = zamijeni(s, "DIJKSTRA_T", OZNAKA, "sve dijkstra_t")
linije = s.splitlines(True); izlaz = []; ubaceno = False
for linija in linije:
    if "[ZAMRZNI] stablo v148" in linija and "print" in linija and not ubaceno:
        uv = linija[:len(linija) - len(linija.lstrip())]
        blok = ["_prije = len(grane)",
                "grane = [g for g in grane if set(g) != {145, 146}]",
                "print(f\"[IZOLUJ] uklonjena grana 145-146 grane {_prije} -> {len(grane)} qp = 1\")",
                "assert len(grane) == _prije - 1"]
        izlaz.extend(uv + b + "\n" for b in blok); ubaceno = True
    izlaz.append(linija)
print("[PROVJERI] uklanjanje", ubaceno); assert ubaceno
s = "".join(izlaz)
assert chr(81) + chr(80) not in s
assert "v160" not in s and "DIJKSTRA_T" not in s
with open(CILJ, "w", encoding="utf-8") as f: f.write(s)
py_compile.compile(CILJ, doraise=True)
sha_cilj = hashlib.sha256(s.encode()).hexdigest()
manifest = {"verzija": VERZIJA, "oznaka": OZNAKA, "qp": qp, "izvor": IZVOR, "sha256_izvor": sha_izvor, "cilj": CILJ, "sha256_cilj": sha_cilj, "velicina": len(s.encode()), "json": JSON_IME, "eksperiment": EKSPERIMENT, "uklonjena_grana": [145, 146], "razlog": "cz greska 1.0 oba susjeda, citanje 146 0.4940, kalibracija 2026-12-29 09:08"}
with open("adi_v161_manifest.json", "w", encoding="utf-8") as f: json.dump(manifest, f, ensure_ascii=False, indent=2)
print("[STVORI]", CILJ, "sintaksa OK")
print("[ZAKLJUCAJ] izvor SHA-256", sha_izvor[:16], "cilj SHA-256", sha_cilj[:16], "qp =", qp)
