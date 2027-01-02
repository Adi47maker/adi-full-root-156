# PULS 0101 1010 qp = 1
# Srce kuca, mozak prima, vaga 78|0|78.
# Lokalno, bez JOB, bez RU.
import json
import time

qp = 1
print("qp =", qp)
print("PULS SRCE MOZAK 0101/1010")

N = 156
d = json.load(open("adi_v85_20261228_131313.json", encoding="utf-8"))
centri_b = d["centers_B"]
centri_c = d["centers_C"]
no_h = set(d["no_h"])
slabi = [112, 146, 113, 121, 130, 131, 85, 122]

# zdravlje iz B i C, istinita izmjerena vrijednost
red_b = [r for r in d["rows"] if r["name"] == "B"][0]
red_c = [r for r in d["rows"] if r["name"] == "C"][0]
greska = [(red_b["perbit_error"][q] + red_c["perbit_error"][q]) / 2
          for q in range(N)]

def puls_otkucaj(broj):
    # paran otkucaj 0101, neparan 1010, flip svaki put
    if broj % 2 == 0:
        stanje = [q % 2 for q in range(N)]
        ime = "0101"
    else:
        stanje = [1 - (q % 2) for q in range(N)]
        ime = "1010"
    nule = stanje.count(0)
    jedinice = stanje.count(1)
    # snaga pulsa: koliko signala stigne, 1 minus greska
    snaga = sum(stanje[q] * (1 - greska[q]) for q in range(N))
    srce = "POP" if broj % 2 == 0 else "BUT"
    print(f"otkucaj {broj} {ime} srce {srce} "
          f"nule {nule} jedinice {jedinice} "
          f"vaga {nule}|0|{jedinice} snaga {snaga:.4f}")
    return stanje

print()
print("SRCE KUCA, 11 otkucaja, 11 komandi")
stanja = []
for i in range(11):
    stanja.append(puls_otkucaj(i))
    time.sleep(0.2)

print()
print("PROVJERA PULSA")
print("flip flip isto:", stanja[0] == stanja[2] == stanja[4])
print("0101 suprotno 1010:",
      all(stanja[0][q] + stanja[1][q] == 1 for q in range(N)))
print("svaki otkucaj vaga 78|0|78:",
      all(s.count(0) == 78 and s.count(1) == 78 for s in stanja))
print("centar 77 i 78 uvijek suprotni:",
      all(s[77] + s[78] == 1 for s in stanja))

print()
print("MOZAK PRIMA PULS, centri")
for ime, centri in (("B", centri_b), ("C", centri_c)):
    jaki = [c for c in centri if greska[c] < 0.02]
    slabi_c = [c for c in centri if c in slabi]
    print(ime, "centara", len(centri),
          "jakih ispod 0.02:", len(jaki), jaki[:8])
    print(ime, "slabih centara:", slabi_c,
          [round(greska[c], 4) for c in slabi_c])
    print(ime, "centri bez H:", len([c for c in centri if c in no_h]),
          "od", len(centri))

print()
print("GDJE PULS KASNI, slabi 8")
for q in slabi:
    print(q, "greska", round(greska[q], 5),
          "centar", q in centri_b, "no_h", q in no_h,
          "parnost", q % 2)

print()
print("GDJE PULS JE NAJJACI, zdravi centri")
for q in (50, 30, 140, 20, 150, 108, 77, 78):
    print(q, "greska", round(greska[q], 5),
          "centar", q in centri_b, "no_h", q in no_h,
          "parnost", q % 2)

print()
print("Srce 0, mozak stablo, puls 0101 pa 1010, qp = 1")