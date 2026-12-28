# STVORI NADOGRADI v157 qp = 1
import hashlib, py_compile
qp = 1
s = open("adi_v155_okreni10.py", encoding="utf-8").read()
def zamijeni_sve(staro, novo, ime):
    global s
    n = s.count(staro); print("[PROVJERI]", ime, n); assert n >= 1, ime
    s = s.replace(staro, novo)
zamijeni_sve("(32, 113, 42, 122, 153, 154, 65, 155, 115, 123)",
    "(32, 113, 42, 122, 153, 154, 65, 155, 115, 123, 88, 93, 95, 94)", "lista")
zamijeni_sve("adi_v155_okreni10.json", "adi_v157_okreni14.json", "json")
zamijeni_sve("FULL_ROOT_156_OKRENI10", "FULL_ROOT_156_OKRENI14", "ime")
assert chr(81)+chr(80) not in s
open("adi_v157_okreni14.py", "w", encoding="utf-8").write(s)
py_compile.compile("adi_v157_okreni14.py", doraise=True)
print("[STVORI] adi_v157_okreni14.py sintaksa OK")
print("[IZVJESTI] SHA-256", hashlib.sha256(s.encode()).hexdigest()[:16], "qp =", qp)
