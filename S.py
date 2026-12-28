# STVORI NADOGRADI v158 qp = 1
import hashlib, py_compile
qp = 1
s = open("adi_v155_okreni10.py", encoding="utf-8").read()
def zamijeni_sve(staro, novo, ime):
    global s
    n = s.count(staro); print("[PROVJERI]", ime, n); assert n >= 1, ime
    s = s.replace(staro, novo)
def zamijeni(staro, novo, ime):
    global s
    n = s.count(staro); print("[PROVJERI]", ime, n); assert n == 1, ime
    s = s.replace(staro, novo, 1)
zamijeni_sve("adi_v155_okreni10.json", "adi_v158_heron.json", "json")
zamijeni_sve("FULL_ROOT_156_OKRENI10", "FULL_ROOT_156_HERON", "ime")
zamijeni("backend = QiskitRuntimeService().backend(CIP)",
    "backend = QiskitRuntimeService().backend(CIP)\n    print(f\"[PROMATRAJ] HERON cip {backend.name} kubita {backend.num_qubits} korak {backend.target.dt} qp = 1\")", "heron")
# zbir trajanja cz grana poslije zamrznutog stabla
linije = s.splitlines(True); izlaz = []; ubaceno = False
for linija in linije:
    izlaz.append(linija)
    if "[ZAMRZNI] stablo v148" in linija and "print" in linija and not ubaceno:
        uv = linija[:len(linija) - len(linija.lstrip())]
        izlaz.append(uv + "try:\n")
        izlaz.append(uv + "    _cz = backend.target['cz']\n")
        izlaz.append(uv + "    _trajanje = sum(((_cz[(a, b)] if (a, b) in _cz else _cz[(b, a)]).duration or 0) for a, b in grane)\n")
        izlaz.append(uv + "    print(f\"[IZMJERI] cz trajanje zbir {_trajanje:.3e} s grana {len(grane)} qp = 1\")\n")
        izlaz.append(uv + "except Exception as _e:\n")
        izlaz.append(uv + "    print(\"[IZMJERI] cz trajanje nedostupno\", _e)\n")
        ubaceno = True
print("[PROVJERI] trajanje", ubaceno); assert ubaceno
s = "".join(izlaz)
assert chr(81)+chr(80) not in s
open("adi_v158_heron.py", "w", encoding="utf-8").write(s)
py_compile.compile("adi_v158_heron.py", doraise=True)
print("[STVORI] adi_v158_heron.py sintaksa OK")
print("[IZVJESTI] SHA-256", hashlib.sha256(s.encode()).hexdigest()[:16], "qp =", qp)
