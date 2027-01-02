# ZDRAVLJE SVIH 156 qp = 1
# B i C depth 60 odvojeno od F depth 1. Nista prekrito.
# Lokalno, bez JOB, bez RU. Samo cita.
import json

qp = 1
print("qp =", qp)

fajlovi = (
    "adi_v85_20261228_131313.json",
    "full_root_156_v84_zakopcana_20261228_133815.json",
)

zbir = {"B": [0.0] * 156, "C": [0.0] * 156, "F": [0.0] * 156}
broj = {"B": 0, "C": 0, "F": 0}

for fajl in fajlovi:
    d = json.load(open(fajl, encoding="utf-8"))
    print(fajl, d["backend"], "shots", d["shots"],
          "mean_readout", d["mean_readout"])
    for red in d["rows"]:
        ime = red["name"]
        print(" ", ime, "depth", red["depth"],
              "hamming", red["hamming"], "job", red["job_id"])
        for i, v in enumerate(red["perbit_error"]):
            zbir[ime][i] += v
        broj[ime] += 1

prosjek = {}
for ime in ("B", "C", "F"):
    prosjek[ime] = [zbir[ime][i] / broj[ime] for i in range(156)]
    print(ime, "mjerenja", broj[ime],
          "zbir prosjeka", round(sum(prosjek[ime]), 5))

# zdravlje = B i C zajedno, F stoji odvojeno pored
zdravlje = [(prosjek["B"][i] + prosjek["C"][i]) / 2 for i in range(156)]
razlika_bc = [abs(prosjek["B"][i] - prosjek["C"][i]) for i in range(156)]

redoslijed = sorted(range(156), key=lambda i: zdravlje[i])
print()
print("NAJZDRAVIJIH 20, kubit B C prosjek F razlika_BC")
for i in redoslijed[:20]:
    print(i, round(prosjek["B"][i], 5), round(prosjek["C"][i], 5),
          round(zdravlje[i], 5), round(prosjek["F"][i], 5),
          round(razlika_bc[i], 5))

print()
print("NAJSLABIJIH 20, kubit B C prosjek F razlika_BC")
for i in redoslijed[-20:][::-1]:
    print(i, round(prosjek["B"][i], 5), round(prosjek["C"][i], 5),
          round(zdravlje[i], 5), round(prosjek["F"][i], 5),
          round(razlika_bc[i], 5))

print()
print("CENTAR 77 i 78")
for i in (77, 78):
    print(i, "B", round(prosjek["B"][i], 5),
          "C", round(prosjek["C"][i], 5),
          "prosjek", round(zdravlje[i], 5),
          "F", round(prosjek["F"][i], 5),
          "rang od 156:", redoslijed.index(i) + 1)

print()
print("VAGA 78|0|78")
lijevo = sum(zdravlje[:78])
desno = sum(zdravlje[78:])
print("lijevo 0-77 zbir greske", round(lijevo, 5))
print("desno 78-155 zbir greske", round(desno, 5))
print("razlika lijevo minus desno", round(lijevo - desno, 5))
print("ukupno", round(lijevo + desno, 5))

print()
print("PRAGOVI, koliko kubita")
for prag in (0.01, 0.02, 0.03, 0.05, 0.10):
    print("greska <", prag, ":", sum(1 for v in zdravlje if v < prag))
print("greska >= 0.10 :", sum(1 for v in zdravlje if v >= 0.10))
print("F greska >= 0.40 :", sum(1 for v in prosjek["F"] if v >= 0.40),
      [i for i in range(156) if prosjek["F"][i] >= 0.40])

print()
print("SVIH 156, kubit prosjek_BC")
for start in range(0, 156, 13):
    print(" ".join(f"{i}:{zdravlje[i]:.4f}" for i in range(start, min(start + 13, 156))))

print("qp = 1")