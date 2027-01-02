# PROMATRAJ qp = 1
qp = 1
for i, linija in enumerate(open("adi_v153_okreni32.py", encoding="utf-8"), 1):
    if "OKRENI" in linija or "kolo.x(32)" in linija or "brojke = {k" in linija or "_pon0101 = {k" in linija:
        print(i, repr(linija.rstrip()))
print("[IZVJESTI] gotovo qp =", qp)
