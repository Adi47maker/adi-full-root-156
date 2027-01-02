# STVORI NADOGRADI v155 qp = 1
import hashlib, py_compile
qp = 1
s = open("adi_v153_okreni32.py", encoding="utf-8").read()
def zamijeni_sve(staro, novo, ime):
    global s
    n = s.count(staro); print("[PROVJERI]", ime, n); assert n >= 1, ime
    s = s.replace(staro, novo)
def zamijeni(staro, novo, ime):
    global s
    n = s.count(staro); print("[PROVJERI]", ime, n); assert n == 1, ime
    s = s.replace(staro, novo, 1)
zamijeni_sve("adi_v153_okreni32.json", "adi_v155_okreni10.json", "json")
zamijeni_sve("FULL_ROOT_156_OKRENI32", "FULL_ROOT_156_OKRENI10", "ime")
zamijeni("    kolo.measure_all()",
    "    if parnost == 1:\n        for _q in (32, 113, 42, 122, 153, 154, 65, 155, 115, 123): kolo.x(_q)  # OKRENI10 qp = 1\n    kolo.measure_all()", "fizicko")
stari = "{k[:123] + ('0' if k[123] == '1' else '1') + k[124:]: v for k, v in %s.items()}"
def novi(ime):
    return ("{''.join(('0' if c == '1' else '1') if (155 - i) in (32, 113, 42, 122, 153, 154, 65, 155, 115, 123) else c "
            "for i, c in enumerate(k)): v for k, v in " + ime + ".items()}")
zamijeni(stari % "brojke", novi("brojke"), "vrati brojke")
zamijeni(stari % "_pon0101", novi("_pon0101"), "vrati ponovljeno")
assert chr(81)+chr(80) not in s
open("adi_v155_okreni10.py", "w", encoding="utf-8").write(s)
py_compile.compile("adi_v155_okreni10.py", doraise=True)
print("[STVORI] adi_v155_okreni10.py sintaksa OK")
print("[IZVJESTI] SHA-256", hashlib.sha256(s.encode()).hexdigest()[:16], "qp =", qp)
