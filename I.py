# PROMATRAJ 2 qp = 1
qp = 1
s = open("adi_v152_bez32.py", encoding="utf-8").read().splitlines()
for i, linija in enumerate(s, 1):
    t = linija.lower()
    if any(k in t for k in ("get_counts", "bitarray", "counts", "_pon", "rezultat", "sampler.run", "job.result")):
        print(i, linija.rstrip()[:190])
print("[IZVJESTI] gotovo qp =", qp)
