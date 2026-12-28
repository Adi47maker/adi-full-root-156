# PROMATRAJ qp = 1
qp = 1
s = open("adi_v152_bez32.py", encoding="utf-8").read().splitlines()
for i, linija in enumerate(s, 1):
    t = linija.lower()
    if "measure" in t or "napravi_kolo" in t or "parnost" in t:
        print(i, linija.rstrip())
print("[IZVJESTI] gotovo qp =", qp)
