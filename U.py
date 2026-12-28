# STVORI NADOGRADI v159 qp = 1
import hashlib, json, os, py_compile
qp = 1
VERZIJA = "v159"; OZNAKA = "HERON2"
IZVOR = "adi_v155_okreni10.py"
CILJ = f"adi_{VERZIJA}_heron.py"
JSON_IME = f"adi_{VERZIJA}_heron.json"
EKSPERIMENT = f"FULL_ROOT_156_{OZNAKA}"

def zamijeni(tekst, staro, novo, ime, tacno_jedna=False):
    n = tekst.count(staro)
    print("[PROVJERI]", ime, n)
    assert (n == 1 if tacno_jedna else n >= 1), ime
    return tekst.replace(staro, novo), n

assert os.path.exists(IZVOR), IZVOR
with open(IZVOR, encoding="utf-8") as f:
    s = f.read()
sha_izvor = hashlib.sha256(s.encode()).hexdigest()
s, _ = zamijeni(s, "adi_v155_okreni10.json", JSON_IME, "json")
s, _ = zamijeni(s, "FULL_ROOT_156_OKRENI10", EKSPERIMENT, "ime")
s, _ = zamijeni(s, "backend = QiskitRuntimeService().backend(CIP)",
    "backend = QiskitRuntimeService().backend(CIP)\n"
    "    print(f\"[PROMATRAJ] HERON cip {backend.name} kubita {backend.num_qubits} korak {backend.target.dt} qp = 1\")",
    "heron", True)
linije = s.splitlines(True); izlaz = []; ubaceno = False
for linija in linije:
    izlaz.append(linija)
    if "[ZAMRZNI] stablo v148" in linija and "print" in linija and not ubaceno:
        uv = linija[:len(linija) - len(linija.lstrip())]
        blok = [
            "try:",
            "    _cz = backend.target['cz']; _trajanje = 0.0; _nedostupno = 0",
            "    for a, b in grane:",
            "        _kljuc = (a, b) if (a, b) in _cz else ((b, a) if (b, a) in _cz else None)",
            "        _d = _cz[_kljuc].duration if _kljuc else None",
            "        if _d: _trajanje += _d",
            "        else: _nedostupno += 1",
            "    print(f\"[IZMJERI] cz trajanje zbir {_trajanje:.3e} s grana {len(grane)} nedostupno {_nedostupno} korak {backend.target.dt} qp = 1\")",
            "except Exception as _e:",
            "    print(\"[IZMJERI] cz trajanje nedostupno\", _e)",
        ]
        izlaz.extend(uv + b + "\n" for b in blok)
        ubaceno = True
print("[PROVJERI] trajanje", ubaceno); assert ubaceno
s = "".join(izlaz)
assert chr(81) + chr(80) not in s
s, _ = zamijeni(s, "v155", VERZIJA, "sve v155") if "v155" in s else (s, 0)
s, _ = zamijeni(s, "OKRENI10", OZNAKA, "sve okreni10") if "OKRENI10" in s else (s, 0)
assert "v155" not in s and "OKRENI10" not in s, "zaostala stara referenca"
with open(CILJ, "w", encoding="utf-8") as f:
    f.write(s)
py_compile.compile(CILJ, doraise=True)
sha_cilj = hashlib.sha256(s.encode()).hexdigest()
manifest = {"verzija": VERZIJA, "oznaka": OZNAKA, "qp": qp, "izvor": IZVOR,
            "sha256_izvor": sha_izvor, "cilj": CILJ, "sha256_cilj": sha_cilj,
            "velicina": len(s.encode()), "json": JSON_IME, "eksperiment": EKSPERIMENT}
with open(f"adi_{VERZIJA}_manifest.json", "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
print("[STVORI]", CILJ, "sintaksa OK")
print("[ZAKLJUCAJ] izvor SHA-256", sha_izvor[:16], "cilj SHA-256", sha_cilj[:16], "qp =", qp)
