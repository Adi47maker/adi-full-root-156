# PULS CELIJE qp = 1
# Dendrit prima 0, celija okida 1, akson salje 1.
# 156 celija, centar 77 i 78, akson 1 -> kubit 115.
# Lokalno, bez JOB, bez RU.
import json
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")

qp = 1
print("qp =", qp)
print("PULS ĆELIJE 0101/1010")

N = 156
d = json.load(open("adi_v85_20261228_131313.json", encoding="utf-8"))
centri = d["centers_B"]
no_h = set(d["no_h"])
red_b = [r for r in d["rows"] if r["name"] == "B"][0]
red_c = [r for r in d["rows"] if r["name"] == "C"][0]
greska = [(red_b["perbit_error"][q] + red_c["perbit_error"][q]) / 2
          for q in range(N)]

print("ćelija ukupno", N, "centara mozga", len(centri),
      "bez H", len(no_h))
print("81 ćelija = 9 x 9, square of nine, adi_v188")
print("akson 1 -> kubit 115, greška kubita 115",
      round(greska[115], 5), "centar", 115 in centri)

for otkucaj in range(11):
    if otkucaj % 2 == 0:
        stanje = [q % 2 for q in range(N)]
        ime = "0101"
    else:
        stanje = [1 - (q % 2) for q in range(N)]
        ime = "1010"
    okida = [q for q in range(N) if stanje[q] == 1]
    prima = [q for q in range(N) if stanje[q] == 0]
    snaga = sum(stanje[q] * (1 - greska[q]) for q in range(N))
    print(f"otkucaj {otkucaj} {ime} dendrit prima 0: {len(prima)} "
          f"ćelija okida 1: {len(okida)} "
          f"vaga {len(prima)}|0|{len(okida)} snaga {snaga:.4f} "
          f"ćelija 115 stanje {stanje[115]} "
          f"centar 77/78 {stanje[77]}/{stanje[78]}")
    time.sleep(0.2)

print()
print("GDJE ĆELIJA OKIDA NAJJAČE, najmanja greška")
for q in sorted(range(N), key=lambda x: greska[x])[:10]:
    print(q, "greška", round(greska[q], 5),
          "centar", q in centri, "no_h", q in no_h)
print()
print("GDJE ĆELIJA OKIDA POLA, najveća greška")
for q in sorted(range(N), key=lambda x: -greska[x])[:10]:
    print(q, "greška", round(greska[q], 5),
          "centar", q in centri, "no_h", q in no_h)

print()
print("dendrit 0, ćelija 1, akson 1, srce 0101/1010, qp = 1")