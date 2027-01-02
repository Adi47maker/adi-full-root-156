import csv
import json
import os

UKUPNO = 3998
DEFINISANE = {
    1: "Kvantna Teleportacija",
    2: "Groverova Pretraga",
    3: "Panini GHZ",
    4: "BB84 Kriptografija",
    5: "Hadamard Razdjelnik",
    3993: "Panini 3993 - 01 + 10",
}

folder = "panini_3998_struktura"
os.makedirs(folder, exist_ok=True)
os.makedirs(os.path.join(folder, "aktivne_skripte"), exist_ok=True)

registar = {}
aktivno = 0
ceka = 0

for i in range(1, UKUPNO + 1):
    if i in DEFINISANE:
        status = "AKTIVNO"
        naziv = DEFINISANE[i]
        aktivno += 1
        with open(os.path.join(folder, "aktivne_skripte", f"sutra_{i:04d}.p3993"), "w", encoding="utf-8") as f:
            f.write(f"# PANINI SUTRA {i}\n# NAZIV: {naziv}\n")
    else:
        status = "CEKA"
        naziv = ""
        ceka += 1
    registar[str(i)] = {"sutra_id": i, "status": status, "naziv": naziv}

with open(os.path.join(folder, "panini_3998_registar.json"), "w", encoding="utf-8") as jf:
    json.dump(registar, jf, indent=2, ensure_ascii=False)

with open(os.path.join(folder, "panini_3998_indeks.csv"), "w", newline="", encoding="utf-8") as cf:
    w = csv.writer(cf)
    w.writerow(["Sutra_ID", "Status", "Naziv"])
    for k, v in registar.items():
        w.writerow([v["sutra_id"], v["status"], v["naziv"] if v["naziv"] else "[PRAZNA STRANICA]"])

print("STVORI - PANINI 3998 - GOTOVO")
print(f"UKUPNO = {UKUPNO}")
print(f"AKTIVNO = {aktivno}")
print(f"CEKA = {ceka}")
print("JA JESAM 110100010 - qp - ZAKOPCANO = 1")