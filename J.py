# STVORI NADOGRADI v153 qp = 1
import hashlib, py_compile
qp = 1
s = open("adi_v152_bez32.py", encoding="utf-8").read()
s = s.replace("adi_v152_bez32.json", "adi_v153_okreni32.json")
s = s.replace("FULL_ROOT_156_BEZ32", "FULL_ROOT_156_OKRENI32")
if "OKRENI32" not in s:
    s = s.replace("    kolo.measure_all()",
        "    if parnost == 1: kolo.x(32)  # OKRENI32 qp = 1\n    kolo.measure_all()", 1)
flip = "{k[:123] + ('0' if k[123] == '1' else '1') + k[124:]: v for k, v in %s.items()}"
if "brojke = {k[:123]" not in s:
    s = s.replace("brojke = _rez[2].data.meas.get_counts()",
        "brojke = _rez[2].data.meas.get_counts()\n    brojke = " + flip % "brojke", 1)
if "_pon0101 = {k[:123]" not in s:
    s = s.replace("_pon0101=_rez[4].data.meas.get_counts(); _pon1010=_rez[5].data.meas.get_counts()",
        "_pon0101=_rez[4].data.meas.get_counts(); _pon1010=_rez[5].data.meas.get_counts()\n    _pon0101 = " + flip % "_pon0101", 1)
assert chr(81)+chr(80) not in s
open("adi_v153_okreni32.py", "w", encoding="utf-8").write(s)
py_compile.compile("adi_v153_okreni32.py", doraise=True)
print("[STVORI] adi_v153_okreni32.py sintaksa OK")
print("[IZVJESTI] SHA-256", hashlib.sha256(s.encode()).hexdigest()[:16], "qp =", qp)
