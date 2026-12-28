# STVORI NADOGRADI v156 qp = 1
import hashlib, py_compile
qp = 1
s = open("adi_v155_okreni10.py", encoding="utf-8").read()
def zamijeni_sve(staro, novo, ime):
    global s
    n = s.count(staro); print("[PROVJERI]", ime, n); assert n >= 1, ime
    s = s.replace(staro, novo)
zamijeni_sve("SHOTOVI = 50000", "SHOTOVI = 200000", "shots")
zamijeni_sve("adi_v155_okreni10.json", "adi_v156_potvrda.json", "json")
zamijeni_sve("FULL_ROOT_156_OKRENI10", "FULL_ROOT_156_POTVRDA3", "ime")
assert chr(81)+chr(80) not in s
open("adi_v156_potvrda.py", "w", encoding="utf-8").write(s)
py_compile.compile("adi_v156_potvrda.py", doraise=True)
print("[STVORI] adi_v156_potvrda.py sintaksa OK")
print("[IZVJESTI] SHA-256", hashlib.sha256(s.encode()).hexdigest()[:16], "qp =", qp)
