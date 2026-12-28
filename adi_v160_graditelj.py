# STVORI NADOGRADI v160 qp = 1
import hashlib, json, os, py_compile
qp = 1
VERZIJA = "v160"; OZNAKA = "DIJKSTRA_T"
IZVOR = "adi_v159_heron.py"
CILJ = "adi_v160_dijkstra_trajanje.py"
JSON_IME = "adi_v160_dijkstra_trajanje.json"
EKSPERIMENT = "FULL_ROOT_156_DIJKSTRA_T"
def zamijeni(tekst, staro, novo, ime):
    n = tekst.count(staro); print("[PROVJERI]", ime, n)
    assert n >= 1, ime
    return tekst.replace(staro, novo)
assert os.path.exists(IZVOR), IZVOR
with open(IZVOR, encoding="utf-8") as f: s = f.read()
sha_izvor = hashlib.sha256(s.encode()).hexdigest()
s = zamijeni(s, "adi_v159_heron.json", JSON_IME, "json")
s = zamijeni(s, "FULL_ROOT_156_HERON2", EKSPERIMENT, "ime")
if "v159" in s: s = zamijeni(s, "v159", VERZIJA, "sve v159")
if "HERON2" in s: s = zamijeni(s, "HERON2", OZNAKA, "sve heron2")
pomocna = """
def _cz_tezina_heron(backend, a, b, greska, lam=0.15, t_max=None):
    try:
        _cz = backend.target['cz']
        _kljuc = (a, b) if (a, b) in _cz else (b, a)
        _t = _cz[_kljuc].duration or 0
        if not t_max:
            t_max = max((p.duration or 0) for p in _cz.values() if p) or 1.0
        return greska + lam * (_t / t_max)
    except Exception:
        return greska

"""
marker = "def napravi_kolo("
print("[PROVJERI] napravi_kolo", s.count(marker)); assert s.count(marker) == 1
s = s.replace(marker, pomocna + marker, 1)
linije = s.splitlines(True); izlaz = []; ubaceno = False
for linija in linije:
    izlaz.append(linija)
    if "[IZMJERI] cz trajanje zbir" in linija and "print" in linija and not ubaceno:
        uv = linija[:len(linija) - len(linija.lstrip())]
        blok = ["try:",
                "    _t_list = [((_cz[(a, b)] if (a, b) in _cz else _cz[(b, a)]).duration or 0) for a, b in grane]",
                "    print(f\"[PROUCI] cz duration min {min(_t_list):.3e} avg {sum(_t_list)/len(_t_list):.3e} max {max(_t_list):.3e} s qp = 1\")",
                "except Exception as _e2:",
                "    print(\"[PROUCI] cz duration sazetak nedostupan\", _e2)"]
        izlaz.extend(uv + b + "\n" for b in blok); ubaceno = True
print("[PROVJERI] duration_sazetak", ubaceno); assert ubaceno
s = "".join(izlaz)
assert chr(81) + chr(80) not in s
assert "v159" not in s and "HERON2" not in s
with open(CILJ, "w", encoding="utf-8") as f: f.write(s)
py_compile.compile(CILJ, doraise=True)
sha_cilj = hashlib.sha256(s.encode()).hexdigest()
manifest = {"verzija": VERZIJA, "oznaka": OZNAKA, "qp": qp, "izvor": IZVOR, "sha256_izvor": sha_izvor, "cilj": CILJ, "sha256_cilj": sha_cilj, "velicina": len(s.encode()), "json": JSON_IME, "eksperiment": EKSPERIMENT, "lam": 0.15, "stablo": "zamrznuto v148, tezina jos ne bira grane"}
with open("adi_v160_manifest.json", "w", encoding="utf-8") as f: json.dump(manifest, f, ensure_ascii=False, indent=2)
print("[STVORI]", CILJ, "sintaksa OK")
print("[ZAKLJUCAJ] izvor SHA-256", sha_izvor[:16], "cilj SHA-256", sha_cilj[:16], "qp =", qp)
